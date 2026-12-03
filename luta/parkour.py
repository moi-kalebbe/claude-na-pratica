"""Parkour na laje (Mixamo). CLIPE=P|Q|R blender -b -P parkour.py -- <pasta> [quadros...]
P: corre para a câmera e salta o vão. Q: cai na laje de baixo e rola. R: corre e dá mortal na parede. Todo mundo anda em -y."""
import os, sys
from math import cos, pi, radians, sin
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *
M.update({n: mat(n, c) for n, c in dict(camisa=(.75, .45, .05), calca=(.06, .065, .075), tenis=(.85, .85, .85), laje=(.36, .34, .31), borda=(.28, .27, .25), tijolo=(.50, .20, .10), tijolo2=(.58, .28, .14), reboco=(.55, .52, .47),
     azul=(.05, .20, .55), morro=(.10, .16, .09), janela=(.10, .09, .08), telha2=(.40, .38, .36), ceu=(.9, .55, .3)).items()})
CL = os.environ['CLIPE']


def roupa(o):
    return 3 if 'Foot' in o or 'Toe' in o else 1 if o.startswith('Spine') or 'Shoulder' in o else 2 if 'Leg' in o or o == 'Hips' else 0


eu, base_m = criar('eu', dict(mats=['pele', 'camisa', 'calca', 'tenis'], f=roupa))
S.frame_set(1)
for b in eu.pose.bones:
    b.matrix_basis = Matrix()
bpy.context.view_layer.update()
na(eu, 'Head', (.19, .22, .2), 'preta', .5, (0, .03, .04), True)
na(eu, 'Head', (.15, .15, .13), 'preta', .12, (0, -.035, -.005), True)

PK = 'parkour/'
SPR, JUMP, ROLL, FLIP = [clipe(PK + n + '.fbx') for n in ('Sprint', 'Running Jump', 'Falling To Roll', 'Run To Flip')]
# sequência: (clipe, de, até, curva [(seg de vídeo, quadro do clipe)], z extra por seg de vídeo, y extra)
DUR = dict(P=3.5, Q=3.4, R=3.5)[CL]


def lin(pts, t):
    for (a, x), (b, y) in zip(pts, pts[1:]):
        if t <= b:
            return x + (y - x) * max(0, t - a) / (b - a)
    return pts[-1][1]


def suave_(pts, t):
    for (a, x), (b, y) in zip(pts, pts[1:]):
        if t <= b:
            u = max(0, t - a) / (b - a); return x + (y - x) * u * u * (3 - 2 * u)
    return pts[-1][1]


# cada plano: lista de (clipe, quadro inicial, quadro final, duração no vídeo)
PLANOS = dict(
    P=[(SPR, 0, 16, .62), (SPR, 0, 16, .62), (JUMP, 0, 5, .25), (JUMP, 5, 18, 1.1), (JUMP, 18, 27, .4), (SPR, 0, 16, .6), (SPR, 0, 16, .6)],
    Q=[(ROLL, 0, 1, .75), (ROLL, 1, 8, .35), (ROLL, 8, 40, 1.7), (ROLL, 40, 53, 1.2)],
    R=[(SPR, 0, 16, .6), (FLIP, 0, 14, .65), (FLIP, 14, 42, 1.55), (FLIP, 42, 66, 1.2)])
tr, t0, Tm = [], 0, Matrix()
for i, (c, a, b, d) in enumerate(PLANOS[CL]):
    if i:
        pc, pa, pb, pd, pT, pt = tr[-1]; p0, a0 = pc.pe(pb); p1, a1 = c.pe(a); p0 = pT @ p0
        Tm = Matrix.Translation((p0.x - p1.x, p0.y - p1.y, 0))       # todos olham para -y: sem giro
    tr.append((c, a, b, d, Tm, t0)); t0 += d


def extra(t):
    """Deslocamento feito à mão: vão maior no salto (P) e queda (Q)."""
    if CL == 'P':
        return Vector((0, -1.7 * suave_([(1.4, 0), (2.7, 1)], t), .35 * sin(pi * min(1, max(0, (t - 1.45) / 1.15)))))
    if CL == 'Q':
        u = min(1, t / .75); return Vector((0, 1.6 * (1 - u), 2.6 * (1 - u * u)))
    return Vector()


def pose(t):
    for i, (c, a, b, d, T, ini) in enumerate(tr):
        if t < ini + d or i == len(tr) - 1:
            q = c.em(a + (b - a) * (t - ini) / d)
            if i and t - ini < .12 and tr[i - 1][0] is not c:
                pc, pa, pb, pd, pT, pt = tr[i - 1]; w = (t - ini) / .12; qa = dict(pc.em(pb)); k = P + 'Hips'; L = base_m @ eu.data.bones[k].matrix_local
                m = (T @ L).inverted() @ pT @ L @ Matrix.Translation(qa[k][1]) @ qa[k][0].to_matrix().to_4x4(); qa[k] = (m.to_quaternion(), m.to_translation()); q = misturar(qa, q, w * w * (3 - 2 * w))
            return Matrix.Translation(extra(t)) @ T, q


# ---------- cenário ----------
def caixa(c, t, m, rz=0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=c, rotation=(0, 0, rz)); o = bpy.context.object; o.scale = t; o.data.materials.append(M[m]); return o


def cil(c, r, h, m, v=24):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=c, vertices=v); bpy.context.object.data.materials.append(M[m])


def laje(x0, x1, y0, y1, z, m='laje', parede='tijolo'):
    caixa(((x0 + x1) / 2, (y0 + y1) / 2, z - 3.1), (x1 - x0, y1 - y0, 6), parede); caixa(((x0 + x1) / 2, (y0 + y1) / 2, z - .06), (x1 - x0 + .2, y1 - y0 + .2, .12), m)


def y_de(t):
    aplicar(eu, base_m, *pose(t)); bpy.context.view_layer.update(); return mundo(eu, 'Hips').y


if CL == 'P':
    y1, y2 = y_de(1.45), y_de(2.55); laje(-4, 4, y1 - .05, 12, 0); laje(-4.5, 4, y2 - 16, y2 + .35, 0, 'reboco', 'tijolo2')
    cil((-2.6, 2.5, .6), .65, 1.2, 'azul'); caixa((2.9, 4, .5), (1.2, 1.6, 1), 'reboco'); cil((-3.4, y2 - 2, .6), .65, 1.2, 'azul')
elif CL == 'Q':
    laje(-5, 5, -12, 1.0, 0, 'reboco', 'tijolo2'); laje(-4, 4, 1.3, 9, 2.7); cil((-3, -4, .6), .65, 1.2, 'azul'); caixa((3.2, -5, .5), (1.4, 1.2, 1), 'tijolo')
else:
    yp = y_de(1.25) - .62; laje(-6, 6, yp - 3, 9, 0); caixa((0, yp - .75, 1.6), (4.2, 1.5, 3.2), 'tijolo2'); cil((1.0, yp - .75, 3.8), .6, 1.2, 'azul'); cil((-3.6, 1, .6), .65, 1.2, 'azul')
random.seed(11)
for k in range(150):                                       # favela em volta, descendo e subindo o morro
    an = random.uniform(0, 2 * pi); r = random.uniform(11, 60); x, y = r * cos(an), r * sin(an) - 4
    if abs(x) < 7 and -24 < y < 14:
        continue
    z = -4 + .16 * max(0, r - 14) * (1.2 + cos(an - 2.2)) + random.uniform(-1, 1); w, d, h = random.uniform(3, 6), random.uniform(3, 6), random.uniform(6, 10); rz = random.uniform(0, 1.5)
    caixa((x, y, z - h / 2 + 3), (w, d, h), random.choice(('tijolo', 'tijolo2', 'reboco', 'tijolo', 'a', 'b')), rz); caixa((x, y, z + 3.05), (w + .3, d + .3, .15), 'laje', rz)
    for s in (-1, 1):
        caixa((x + s * (w / 2 + .02) * cos(rz), y + s * (w / 2 + .02) * sin(rz), z + 1.4), (.1, 1, 1.1), 'janela', rz); caixa((x - s * (d / 2 + .02) * sin(rz), y + s * (d / 2 + .02) * cos(rz), z + 1.4), (1, .1, 1.1), 'janela', rz)
    if random.random() < .5:
        cil((x, y, z + 3.7), .55, 1.1, 'azul', 16)
for an, r, h in ((.3, 190, 70), (1.0, 170, 95), (1.75, 200, 60), (2.5, 180, 85), (3.6, 190, 55), (5.3, 200, 70)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(r * cos(an), r * sin(an), -10), segments=24, ring_count=12); o = bpy.context.object; o.scale = (55, 55, h); o.data.materials.append(M['morro'])

# ---------- câmera: (t, dx, dy na frente (-), altura, lente, altura do alvo, recorte do alvo em y) ----------
CAMS = dict(
    P=[(0, 1.3, -3.4, 1.25, 30, 1.1), (1.2, 1.6, -3.4, 1.0, 30, 1.05), (1.9, 3.6, -2.2, .5, 28, 1.2), (2.6, 3.8, -2.0, .7, 29, 1.0), (4, 2.0, -3.4, 1.2, 30, 1.1)],
    Q=[(0, 3.0, -3.8, 1.9, 26, 2.2), (.8, 2.8, -3.4, 1.0, 28, .7), (2.3, 2.2, -3.2, .8, 30, .7), (4, 1.2, -2.9, 1.2, 32, 1.1)],
    R=[(0, 3.2, -.6, 1.2, 28, 1.1), (1.2, 3.8, .7, 1.0, 28, 1.4), (2.2, 4.0, 1.2, .8, 28, 1.4), (2.9, 3.4, 1.8, .9, 29, 1.0), (4, 2.6, -1.4, 1.2, 30, 1.1)])
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); C.objects.link(cam); S.camera = cam; cam.rotation_mode = 'QUATERNION'; cam.data.clip_end = 600
CAM = CAMS[CL]


def spl(t, k):
    xs = [c[0] for c in CAM]; i = max(0, min(len(CAM) - 2, bisect.bisect(xs, t) - 1)); p = [CAM[max(0, min(len(CAM) - 1, i + j))] for j in (-1, 0, 1, 2)]
    h = p[2][0] - p[1][0]; u = (t - p[1][0]) / h; m1 = (p[2][k] - p[0][k]) / max(.01, p[2][0] - p[0][0]) * h; m2 = (p[3][k] - p[1][k]) / max(.01, p[3][0] - p[1][0]) * h
    return (2 * u**3 - 3 * u**2 + 1) * p[1][k] + (u**3 - 2 * u**2 + u) * m1 + (-2 * u**3 + 3 * u**2) * p[2][k] + (u**3 - u**2) * m2


N = round(FPS * DUR); S.frame_start, S.frame_end, S.render.fps = 1, N, FPS; centro = []
for f in range(1, N + 1):
    aplicar(eu, base_m, *pose((f - 1) / FPS)); eu.rotation_mode = 'QUATERNION'
    for dp in ('location', 'rotation_quaternion', 'scale'):
        eu.keyframe_insert(dp, frame=f)
    for pb in eu.pose.bones:
        pb.keyframe_insert('rotation_quaternion', frame=f)
        if pb.name == P + 'Hips':
            pb.keyframe_insert('location', frame=f)
    bpy.context.view_layer.update(); centro.append(mundo(eu, 'Hips').copy())
for f in range(1, N + 1):
    t = (f - 1) / FPS; v = sum((centro[max(0, min(N - 1, f - 1 + j))] for j in range(-5, 6)), Vector()) / 11
    c = Vector((v.x, v.y, 0)); zq = max(0, v.z - 1.0) * .55
    cam.location = c + Vector((spl(t, 1), spl(t, 2), spl(t, 3) + zq * .4)); alvo = c + Vector((0, 0, spl(t, 5) + zq)); cam.rotation_quaternion = (alvo - cam.location).to_track_quat('-Z', 'Y'); cam.data.lens = spl(t, 4)
    cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_quaternion', frame=f); cam.data.keyframe_insert('lens', frame=f)
R = S.render; R.engine = 'BLENDER_WORKBENCH'; R.resolution_x, R.resolution_y = 1280, 720
sh = S.display.shading; sh.light = 'STUDIO'; sh.color_type = 'MATERIAL'; sh.show_shadows = True; sh.show_cavity = True; sh.shadow_intensity = .45; S.display.render_aa = '8'; S.display.light_direction = (.5, -.4, .6)
sh.background_type = 'VIEWPORT'; sh.background_color = (.8, .5, .3); S.view_settings.view_transform = 'Standard'; R.image_settings.file_format = 'JPEG'; os.makedirs(ARGS[0], exist_ok=True)
for f in ([int(x) for x in ARGS[1:]] or range(1, N + 1)):
    S.frame_set(f); R.filepath = f'{ARGS[0]}/q{f:04d}.jpg'; bpy.ops.render.render(write_still=True)
