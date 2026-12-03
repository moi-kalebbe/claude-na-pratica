"""Luta: capoeirista x robô (Mixamo). Um plano por ação: CLIPE=A|B|C|D blender -b -P luta.py -- <pasta> [quadros...]; sem CLIPE, plano único.
Cada golpe começa e termina na base da ginga; a emenda alinha posição e giro do quadril do fim com o do começo do seguinte."""
import bisect, os, random, sys
from math import atan2, cos, pi, sin, radians
import bpy
from mathutils import Matrix, Quaternion, Vector

ARGS = sys.argv[sys.argv.index('--') + 1:]
AQUI = os.path.dirname(os.path.abspath(__file__)); MX = AQUI + '/mixamo/'
FPS, DUR, P = 24, 10, 'mixamorig1:'
bpy.ops.wm.read_factory_settings(use_empty=True)
S, C = bpy.context.scene, bpy.context.collection
random.seed(7)


def mat(n, c):
    m = bpy.data.materials.new(n); m.diffuse_color = (*c, 1); return m


M = {n: mat(n, c) for n, c in dict(pele=(.62, .40, .28), preta=(.03, .03, .035), branca=(.9, .9, .88), corda=(.95, .7, .05), aco=(.22, .34, .5), escuro=(.05, .06, .09), visor=(1, .25, .02),
     pedra=(.20, .185, .17), pedra2=(.26, .24, .21), povo=(.38, .38, .38), madeira=(.22, .12, .05), luz=(1, .8, .35), telha=(.42, .16, .08), porta=(.10, .16, .12),
     a=(.62, .22, .16), b=(.18, .40, .50), c=(.75, .58, .20), d=(.55, .55, .50), e=(.24, .45, .28)).items()}


def importar(f):
    antes = set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=MX + f)
    novos = [o for o in bpy.data.objects if o not in antes]
    return [o for o in novos if o.type == 'ARMATURE'][0], [o for o in novos if o.type == 'MESH']


class Clipe:
    """Quadros de um golpe: base local de cada osso + mundo do quadril."""
    def __init__(self, f):
        a, ms = importar(f); n = int(a.animation_data.action.frame_range[1]); self.q = []
        for k in range(1, n + 1):
            S.frame_set(k)
            self.q.append({b.name: (b.matrix_basis.to_quaternion(), b.matrix_basis.to_translation()) for b in a.pose.bones})
        self.n = n; self.ombro = []
        for k in range(1, n + 1):
            S.frame_set(k); w = a.matrix_world
            h = w @ a.pose.bones[P + 'Hips'].head; e = w @ a.pose.bones[P + 'LeftUpLeg'].head; d = w @ a.pose.bones[P + 'RightUpLeg'].head
            v = e - d; self.ombro.append((h.copy(), atan2(v.y, v.x)))
        for o in [a] + ms:
            bpy.data.objects.remove(o)

    def em(self, x):
        x = max(0, min(self.n - 1.001, x)); i = int(x); t = x - i; A, B = self.q[i], self.q[i + 1]
        return {k: (A[k][0].slerp(B[k][0], t), A[k][1].lerp(B[k][1], t)) for k in A}

    def pe(self, x):
        x = max(0, min(self.n - 1.001, x)); i = int(x); (h, a), (h2, a2) = self.ombro[i], self.ombro[i + 1]
        return h.lerp(h2, x - i), a


cache = {}
def clipe(n):
    if n not in cache:
        cache[n] = Clipe(n)
    return cache[n]


def giro(p0, a0, p1, a1):
    """Matriz (só giro em z e translação no chão) que leva (p1,a1) até (p0,a0)."""
    r = Matrix.Rotation(a0 - a1, 4, 'Z'); q = r @ Vector((p1.x, p1.y, 0))
    return Matrix.Translation((p0.x - q.x, p0.y - q.y, 0)) @ r


def misturar(A, B, t):
    return {k: (A[k][0].slerp(B[k][0], t), A[k][1].lerp(B[k][1], t)) for k in A}


# ---------- tempo da cena com câmera lenta nos impactos ----------
# (segundo no vídeo -> segundo de ação)
CURVA = [(0, 0), (10, 10)]


def acao(t):
    xs = [c[0] for c in CURVA]; i = max(0, min(len(CURVA) - 2, bisect.bisect(xs, t) - 1)); (a, b), (c, d) = CURVA[i], CURVA[i + 1]
    return b + (d - b) * (t - a) / (c - a)


# ---------- personagens ----------
def criar(nome, pinta):
    a, ms = importar('Ch36_nonPBR.fbx'); a.name = nome; a.animation_data_clear(); base = a.matrix_world.copy()
    for m in ms:
        m.data.materials.clear()
        for k in pinta['mats']:
            m.data.materials.append(M[k])
        g = {v.index: v.name.replace(P, '') for v in m.vertex_groups}
        for p in m.data.polygons:
            peso = {}
            for vi in p.vertices:
                for w in m.data.vertices[vi].groups:
                    peso[g[w.group]] = peso.get(g[w.group], 0) + w.weight
            p.material_index = pinta['f'](max(peso, key=peso.get)); p.use_smooth = True
    return a, base


def roupa(o):
    return 1 if o.startswith('Spine') or 'Shoulder' in o else 2 if 'Leg' in o or o == 'Hips' else 0


# CLIPE: duração, pares (segundo do vídeo, segundo de ação), câmera (t, ângulo, distância, altura, lente, altura do alvo, peso do capoeirista no centro)
CLIPES = dict(
    A=(4, [(0, .55), (.4, .65), (1.4, 1.35), (3.0, 2.15), (4, 2.6)], [(0, -64, 1.9, 1.35, 34, 1.2, 1.0), (1.4, -54, 2.1, 1.25, 34, 1.15, .9), (4, -36, 2.8, 1.0, 33, .85, .75)]),
    B=(4, [(0, 2.6), (1.2, 3.15), (1.7, 3.26), (4, 4.3)], [(0, -42, 3.0, 1.2, 33, 1.15, .7), (1.5, -30, 3.0, 1.0, 34, 1.2, .55), (4, -20, 3.6, 1.0, 33, 1.05, .55)]),
    C=(4, [(0, 4.2), (.4, 4.3), (4, 6.2)], [(0, -20, 3.3, 1.0, 33, .95, .95), (2, -6, 3.3, .8, 33, .9, .95), (4, 8, 3.2, .9, 33, .95, .9)]),
    D=(4.5, [(0, 6.35), (.4, 6.42), (1.6, 7.38), (3.0, 7.75), (4.5, 8.7)], [(0, -26, 3.9, 1.1, 33, 1.0, .5), (1.7, -14, 4.0, .9, 33, 1.0, .5), (3, -12, 4.5, .8, 32, 1.0, .45), (4.5, -16, 4.6, .9, 32, .95, .45)]))
CL = os.environ.get('CLIPE')
eu, base = criar('eu', dict(mats=['pele', 'preta', 'branca'], f=roupa))
robo, baser = criar('robo', dict(mats=['aco', 'escuro'], f=lambda o: 1 if any(k in o for k in ('Neck', 'Spine', 'Hand', 'Foot')) and 'Spine2' not in o else 0))


def na(arm, osso, tam, m, ao=0.5, desl=(0, 0, 0), bola=False):
    """Peça presa ao osso (mundo da pose T)."""
    b = arm.pose.bones[P + osso]; w = arm.matrix_world; c = (w @ b.head).lerp(w @ b.tail, ao) + Vector(desl)
    (bpy.ops.mesh.primitive_uv_sphere_add if bola else bpy.ops.mesh.primitive_cube_add)(location=c, **(dict(radius=.5) if bola else dict(size=1)))
    o = bpy.context.object; o.scale = tam; o.data.materials.append(M[m])
    if not bola:
        d = o.modifiers.new('b', 'BEVEL'); d.width = .03; d.segments = 2
    bpy.context.view_layer.update(); mw = o.matrix_world.copy(); o.parent = arm; o.parent_type = 'BONE'; o.parent_bone = P + osso; o.matrix_world = mw


for o in [c for c in eu.children if c.type == 'MESH']:     # calça larga de abadá
    g = o.vertex_groups.new(name='calca')
    nomes = {v.index: v.name for v in o.vertex_groups}
    for v in o.data.vertices:
        w = sum(k.weight for k in v.groups if 'UpLeg' in nomes[k.group] or nomes[k.group].endswith(('LeftLeg', 'RightLeg')))
        if w > .2:
            g.add([v.index], min(1, w), 'REPLACE')
    d = o.modifiers.new('larga', 'DISPLACE'); d.vertex_group = 'calca'; d.mid_level = 0; d.strength = .045 / max(1e-6, o.matrix_world.to_scale().x)
S.frame_set(1); bpy.context.view_layer.update()
for x in (eu, robo):
    for b in x.pose.bones:
        b.matrix_basis = Matrix()
bpy.context.view_layer.update()
na(eu, 'Hips', (.31, .21, .045), 'corda')
na(eu, 'Head', (.19, .22, .2), 'preta', .5, (0, .03, .04), True)      # cabelo
na(eu, 'Head', (.15, .15, .13), 'preta', .12, (0, -.035, -.005), True)     # barba
for k in ('Left', 'Right'):
    na(robo, k + 'Arm', (.17, .17, .17), 'aco', .05, bola=True); na(robo, k + 'ForeArm', (.24, .13, .13), 'aco', .6); na(robo, k + 'Leg', (.15, .17, .32), 'aco', .45); na(robo, k + 'UpLeg', (.2, .2, .26), 'escuro', .5)
na(robo, 'Spine2', (.42, .30, .28), 'aco', .5); na(robo, 'Head', (.24, .27, .27), 'aco', .4, (0, 0, .02)); na(robo, 'Head', (.2, .05, .06), 'visor', .4, (0, -.13, .03))

# ---------- roteiro do capoeirista: (clipe, de, até, velocidade) em quadros de 30 fps ----------
CAP = 'capoeira/'
SEQ = [('ginga variation 3', 34, 87, 1.25), ('esquiva 4', 0, 48, 1.35), ('martelo 2', 0, 39, .95), ('macaco side', 0, 99, 1.5), ('meia lua de compasso', 0, 50, 1.0), ('ginga variation 1', 0, 100, 1.1)]
partes, t0, T = [], 0, Matrix()
for i, (n, a, b, v) in enumerate(SEQ):
    c = clipe(CAP + n + '.fbx')
    if i:
        pn, pa, pb, pv, pT, pc, *_ = partes[-1]; p0, a0 = pc.pe(pb); p0 = pT @ p0; a0 += atan2(pT[1][0], pT[0][0])
        p1, a1 = c.pe(a); T = giro(p0, a0, p1, a1)
    d = (b - a) / 30 / v; partes.append((n, a, b, v, T, c, t0)); t0 += d
    print('PARTE', n, round(t0 - d, 2), round(t0, 2))


def pose_eu(t):
    for i, (n, a, b, v, T, c, ini) in enumerate(partes):
        fim = ini + (b - a) / 30 / v
        if t < fim or i == len(partes) - 1:
            q = c.em(a + (t - ini) * 30 * v)
            if i and t - ini < .3:        # emenda: mistura o fim do golpe anterior, quadril inclusive, no mundo
                pn, pa, pb, pv, pT, pc, pi_ = partes[i - 1]; w = (t - ini) / .3; w = w * w * (3 - 2 * w)
                qa = dict(pc.em(pb)); k = P + 'Hips'; L = base @ eu.data.bones[k].matrix_local
                m = (T @ L).inverted() @ pT @ L @ Matrix.Translation(qa[k][1]) @ qa[k][0].to_matrix().to_4x4()
                qa[k] = (m.to_quaternion(), m.to_translation()); q = misturar(qa, q, w)
            return T, q


def aplicar(arm, base, T, q):
    arm.matrix_world = T @ base
    for b in arm.pose.bones:
        r, l = q[b.name]; b.rotation_mode = 'QUATERNION'; b.rotation_quaternion = r; b.location = l


def mundo(arm, osso, cauda=False):
    b = arm.pose.bones[P + osso]; return arm.matrix_world @ (b.tail if cauda else b.head)


def eu_em(t):
    aplicar(eu, base, *pose_eu(t)); bpy.context.view_layer.update()


def impacto(i, f):
    n, a, b, v, T, c, ini = partes[i]; return ini + (f - a) / 30 / v


T_SOCO = partes[1][6] - .12
T_H1, T_H2 = impacto(2, 18), impacto(4, 39)
def pe_alto(t):
    eu_em(t); return max((mundo(eu, k + 'ToeBase') for k in ('Left', 'Right')), key=lambda v: v.z)


ALVO1, ALVO2 = pe_alto(T_H1).copy(), pe_alto(T_H2).copy()
def quadril(t):
    eu_em(t); return mundo(eu, 'Hips').copy()


Q1, Q2 = quadril(T_H1), quadril(T_H2)
_l = [(0, 0)]                                             # câmera lenta: começa 0,05 s antes de cada impacto
for th, dur, vel in ((T_H1, .5, .3), (T_H2, 1.15, .3)):
    v, a = _l[-1]; _l += [(v + th - .05 - a, th - .05), (v + th - .05 - a + dur, th - .05 + dur * vel)]
_l.append((_l[-1][0] + 5, _l[-1][1] + 5)); CURVA[:] = _l; print('CURVA', [(round(a, 2), round(b, 2)) for a, b in CURVA])
if CL:
    DUR = CLIPES[CL][0]; CURVA[:] = CLIPES[CL][1] + [(99, CLIPES[CL][1][-1][1] + 60)]
print('IMPACTOS', round(T_H1, 2), ALVO1[:], Q1[:], round(T_H2, 2), ALVO2[:], Q2[:])

# ---------- robô ----------
IDLE, SOCO, TONTO, VOA = [clipe(x + '.fbx') for x in ('Bouncing Fight Idle', 'Cross Punch', 'Hit On Side Of Head', 'Flying Back Death')]


def robo_no(c, x, alvo_xy, olha):
    """Posiciona o quadril do robô em alvo_xy, frente (−Y do clipe) virada para `olha`."""
    h, _ = c.pe(0); ang = atan2(olha.y - alvo_xy.y, olha.x - alvo_xy.x) + pi / 2
    r = Matrix.Rotation(ang, 4, 'Z'); q = r @ Vector((h.x, h.y, 0)); return Matrix.Translation((alvo_xy.x - q.x, alvo_xy.y - q.y, 0)) @ r


def dist(alvo, q):
    """Robô fica na linha quadril->pé; a cabeça encosta no pé."""
    v = Vector((alvo.x - q.x, alvo.y - q.y, 0)); return Vector((alvo.x, alvo.y, 0)) + v.normalized() * .2


R1, R2 = dist(ALVO1, Q1), dist(ALVO2, Q2)
OL1, OL2 = Vector((Q1.x, Q1.y, 0)), Vector((Q2.x, Q2.y, 0))
R0 = R1 + (R1 - OL1).normalized() * 1.0


def mix(a, b, t):
    t = max(0, min(1, t)); t = t * t * (3 - 2 * t); return a.lerp(b, t)


def pose_robo(t):
    if t < T_H1:
        pos = mix(R0, R1, (t - .1) / (T_SOCO - .1)); T = robo_no(IDLE, 0, pos, OL1)
        a = IDLE.em((t * 30) % (IDLE.n - 2)); ini = T_SOCO - .35
        if t < ini:
            return T, a
        b = SOCO.em((t - ini) * 30 * 1.1); w = min(1, (t - ini) / .12); w2 = min(1, max(0, (t - ini - (SOCO.n - 6) / 33) / .25))
        return T, misturar(misturar(a, b, w), a, w2)
    if t < T_H2:
        dt = t - T_H1; rec = R1 + (R1 - OL1).normalized() * 1.5
        pos = mix(R1, rec, dt / 1.0) if dt < 2 else mix(rec, R2, (dt - 2) / (T_H2 - T_H1 - 2.2)); T = robo_no(IDLE, 0, pos, mix(OL1, OL2, (dt - 1.2) / 1.2)); x = 4 + dt * 30 * 1.15
        a = IDLE.em((t * 30) % (IDLE.n - 2)); b = dict(TONTO.em(x)); k = P + 'Hips'; l0 = IDLE.q[0][k][1]
        b[k] = (b[k][0], Vector((l0.x, b[k][1].y, l0.z)))   # anula o deslocamento do clipe: quem move o robô é `pos`
        return T, misturar(b, a, (dt - 1.5) / .5 if dt > 1.5 else 0) if dt < 2 else a
    dt = t - T_H2; T = robo_no(VOA, 0, R2, OL2); b = VOA.em(3 + dt * 30 * 1.1)
    if dt < .06:
        b = misturar(IDLE.em((t * 30) % (IDLE.n - 2)), b, dt / .06)
    return T, b


# ---------- arena: largo colonial à noite, roda de gente ----------
def caixa(c, t, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=c, rotation=rot); o = bpy.context.object; o.scale = t; o.data.materials.append(M[m]); return o


CENTRO = (R1 + R2 + OL1 + OL2) / 4
bpy.ops.mesh.primitive_plane_add(size=120, location=(CENTRO.x, CENTRO.y, -.01)); bpy.context.object.data.materials.append(M['pedra'])
for rr in (9.2, 8.6):
    bpy.ops.mesh.primitive_cylinder_add(radius=rr, depth=.02, location=(CENTRO.x, CENTRO.y, .0 if rr > 9 else .004), vertices=64); bpy.context.object.data.materials.append(M['pedra2' if rr > 9 else 'pedra'])
for k in range(34):                                        # casario em volta
    an = 2 * pi * k / 34; r = 25; w = 4.2; h = random.uniform(6.5, 10); x, y = CENTRO.x + r * cos(an), CENTRO.y + r * sin(an); rz = an + pi / 2
    caixa((x, y, h / 2), (w * 1.12, 4, h), random.choice('abcde'), (0, 0, rz))
    caixa((x, y, h + .25), (w * 1.2, 4.8, .5), 'telha', (0, 0, rz))
    for j in (-1, 1):
        for z in (1.2, 4.2):
            px, py = x - 2.02 * cos(an) - j * 1.1 * sin(an), y - 2.02 * sin(an) + j * 1.1 * cos(an)
            caixa((px, py, z), (1.0, .12, 2.1 if z < 2 else 1.7), 'porta' if random.random() < .6 else 'luz', (0, 0, rz))
for k in range(40):                                        # roda
    an = 2 * pi * k / 40; r = 9.6 + random.uniform(-.25, .5); h = random.uniform(1.6, 1.85); x, y = CENTRO.x + r * cos(an), CENTRO.y + r * sin(an)
    bpy.ops.mesh.primitive_cylinder_add(radius=.23, depth=h - .25, location=(x, y, (h - .25) / 2), vertices=16); bpy.context.object.data.materials.append(M['povo'])
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.14, location=(x, y, h - .1), segments=14, ring_count=8); bpy.context.object.data.materials.append(M['povo'])
for k in range(8):                                         # varais de lâmpadas
    an = pi * k / 8 + .2
    for j in range(-13, 14):
        s = j / 13; bpy.ops.mesh.primitive_uv_sphere_add(radius=.1, location=(CENTRO.x + 20 * s * cos(an), CENTRO.y + 20 * s * sin(an), 5.6 + 1.6 * s * s), segments=8, ring_count=6); bpy.context.object.data.materials.append(M['luz'])

# ---------- câmera ----------
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); C.objects.link(cam); S.camera = cam; cam.data.lens = 32; cam.rotation_mode = 'QUATERNION'
eixo = (R1 - OL1).normalized(); lado = Vector((-eixo.y, eixo.x, 0)); ALFA = atan2(lado.y, lado.x)
eixo2 = (R2 - OL2).normalized(); GIRO2 = (atan2(eixo2.y, eixo2.x) - atan2(eixo.y, eixo.x) + pi) % (2 * pi) - pi; print('GIRO2', round(GIRO2 * 57.3))


def alfa(t):
    u = max(0, min(1, (t - 5.2) / 2.2)); return ALFA + GIRO2 * u * u * (3 - 2 * u)

# (t vídeo, ângulo em graus em volta, distância, altura, lente)
CAM = [(0, 52, 3.6, .75, 30), (1.2, 22, 4.6, 1.15, 32), (2.6, 0, 4.5, 1.05, 33), (3.5, -6, 3.7, .75, 34), (4.3, 22, 4.4, .9, 33), (6.0, 26, 4.6, .9, 32), (7.6, 12, 4.4, .8, 32), (8.1, 24, 3.8, .55, 33), (9.0, 40, 4.1, .5, 32), (10, 30, 5.0, .9, 31)]


if CL:
    CAM = CLIPES[CL][2]


def cspline(t, k):
    xs = [c[0] for c in CAM]; i = max(0, min(len(CAM) - 2, bisect.bisect(xs, t) - 1)); p = [CAM[max(0, min(len(CAM) - 1, i + j))] for j in (-1, 0, 1, 2)]
    h = p[2][0] - p[1][0]; u = (t - p[1][0]) / h; m1 = (p[2][k] - p[0][k]) / max(.01, p[2][0] - p[0][0]) * h; m2 = (p[3][k] - p[1][k]) / max(.01, p[3][0] - p[1][0]) * h
    return (2 * u**3 - 3 * u**2 + 1) * p[1][k] + (u**3 - 2 * u**2 + u) * m1 + (-2 * u**3 + 3 * u**2) * p[2][k] + (u**3 - u**2) * m2


N = round(FPS * DUR); S.frame_start, S.frame_end, S.render.fps = 1, N, FPS
meio, real = [], {}
for f in range(1, N + 1):
    t = (f - 1) / FPS; ta = acao(t)
    for arm, b, (T, q) in ((eu, base, pose_eu(ta)), (robo, baser, pose_robo(ta))):
        aplicar(arm, b, T, q); bpy.context.view_layer.update()
        baixo = min(mundo(arm, k + o).z for k in ('Left', 'Right') for o in ('ToeBase', 'Hand', 'Foot'))
        if baixo < .035:                                  # nada afunda no chão nas emendas
            arm.matrix_world = Matrix.Translation((0, 0, .035 - baixo)) @ arm.matrix_world
        arm.rotation_mode = 'QUATERNION'
        for dp in ('location', 'rotation_quaternion', 'scale'):
            arm.keyframe_insert(dp, frame=f)
        for pb in arm.pose.bones:
            pb.keyframe_insert('rotation_quaternion', frame=f)
            if pb.name == P + 'Hips':
                pb.keyframe_insert('location', frame=f)
    bpy.context.view_layer.update(); a, b = mundo(eu, 'Hips'), mundo(robo, 'Hips')
    w = cspline(t, 6) if CL else .5 if ta < T_H2 else max(.36, .5 - (ta - T_H2) * .3); v = a.lerp(b, 1 - w); meio.append((Vector((v.x, v.y, 0)), (a.xy - b.xy).length))
    if f % 12 == 1:
        print('Q', f, 'dist', round((a.xy - b.xy).length, 2))
suave = lambda i, k: sum((meio[max(0, min(N - 1, i + j))][0] for j in range(-k, k + 1)), Vector()) / (2 * k + 1)
for f in range(1, N + 1):
    t = (f - 1) / FPS; ta = acao(t); c = suave(f - 1, 9); an = alfa(ta if CL else t) + radians(cspline(t, 1)); d = cspline(t, 2)
    if not CL:
        d = max(d, sum(meio[max(0, min(N - 1, f - 1 + j))][1] for j in range(-9, 10)) / 19 * 1.45 + 1.2)
    tremor = sum((.05 * 2.7 ** (-(ta - th) * 14) * sin((ta - th) * 90) if ta >= th else 0) for th in (T_H1, T_H2))
    cam.location = c + Vector((d * cos(an), d * sin(an), cspline(t, 3) + tremor)); alvo = c + Vector((0, 0, (cspline(t, 5) if CL else 1.0) + tremor))
    cam.rotation_quaternion = (alvo - cam.location).to_track_quat('-Z', 'Y'); cam.data.lens = cspline(t, 4)
    cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_quaternion', frame=f); cam.data.keyframe_insert('lens', frame=f)

R = S.render; R.engine = 'BLENDER_WORKBENCH'; R.resolution_x, R.resolution_y = 1280, 720
sh = S.display.shading; sh.light = 'STUDIO'; sh.color_type = 'MATERIAL'; sh.show_shadows = True; sh.show_cavity = True; sh.shadow_intensity = .45; S.display.shadow_focus = .3; S.display.render_aa = '8'
sh.background_type = 'VIEWPORT'; sh.background_color = (.02, .03, .07)
S.view_settings.view_transform = 'Standard'
R.image_settings.file_format = 'JPEG'; os.makedirs(ARGS[0], exist_ok=True)
for f in ([int(x) for x in ARGS[1:]] or range(1, N + 1)):
    S.frame_set(f); R.filepath = f'{ARGS[0]}/q{f:04d}.jpg'; bpy.ops.render.render(write_still=True)
