"""Avião + wingsuit no Rio. CLIPE=X|Y|Z blender -b -P voo.py -- <pasta> [quadros...]
X: em pé sobre o avião, pula. Y: abre o wingsuit, câmera na cara. Z: passa rente ao Pão de Açúcar, por baixo do bondinho. Voo em -y."""
import os, sys
from math import cos, pi, radians, sin
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *
M.update({n: mat(n, c) for n, c in dict(verm=(.65, .04, .04), preto2=(.04, .04, .05), tela=(.75, .06, .05), mar=(.03, .25, .36), areia=(.85, .75, .55), mata=(.10, .24, .09), rocha=(.33, .30, .27), predio=(.75, .73, .7), predio2=(.6, .56, .52),
     aviao=(.9, .9, .88), vidro=(.08, .12, .16), amarelo=(.95, .7, .05), cabo=(.05, .05, .05)).items()})
CL = os.environ['CLIPE']; VEL = 40
DUR = dict(X=3.6, Y=3.2, Z=3.4)[CL]


def roupa(o):
    return 2 if 'Foot' in o or 'Toe' in o else 0 if any(k in o for k in ('Head', 'Neck', 'Hand')) else 1


eu, base_m = criar('eu', dict(mats=['pele', 'verm', 'preto2'], f=roupa)); S.frame_set(1)


def zerar():
    for b in eu.pose.bones:
        b.rotation_mode = 'QUATERNION'; b.matrix_basis = Matrix()
    bpy.context.view_layer.update()


zerar()
na(eu, 'Head', (.19, .22, .2), 'preta', .5, (0, .03, .04), True); na(eu, 'Head', (.15, .15, .13), 'preta', .12, (0, -.035, -.005), True)


def dobra(osso, eixo, graus):
    """Gira o osso em torno de um eixo da armature (x lado, y cima, z frente), pela cabeça do osso."""
    b = eu.pose.bones[P + osso]; h = b.matrix.translation.copy(); b.matrix = Matrix.Translation(h) @ Matrix.Rotation(radians(graus), 4, eixo) @ Matrix.Translation(-h) @ b.matrix
    bpy.context.view_layer.update()


def forma(asa, t):
    """asa 0 = em pé contra o vento; 1 = voando de bruços."""
    zerar(); v = sin(t * 7) * 2.0; em = 1 - asa
    for k, s in (('Left', 1), ('Right', -1)):
        dobra(k + 'Arm', 'Z', -s * (38 * asa + 30 * em) + v * s * .6); dobra(k + 'UpLeg', 'Z', s * (14 * asa + 11 * em)); dobra(k + 'UpLeg', 'X', -18 * em); dobra(k + 'Leg', 'X', 26 * em + 8 * asa)
        dobra(k + 'ForeArm', 'Y', -s * 14 * em); dobra(k + 'Foot', 'X', 40 * asa)
    dobra('Spine1', 'X', 10 * em - 8 * asa); dobra('Neck', 'X', -26 * asa - 4 * em); dobra('Head', 'X', -34 * asa - 4 * em + v * .4)


def membrana():
    """Tecido do wingsuit: braço -> quadril -> tornozelo e entre as pernas, presos ao corpo na pose de voo."""
    forma(1, 0); eu.matrix_world = base_m; bpy.context.view_layer.update(); p = lambda o, c=False: mundo(eu, o, c)
    for k in ('Left', 'Right'):
        w, e, s, h, a = p(k + 'Hand'), p(k + 'ForeArm'), p(k + 'Arm'), p(k + 'UpLeg'), p(k + 'Foot'); n = 8; vs, fs = [], []
        braco = lambda u: s.lerp(e, u * 2) if u < .5 else e.lerp(w, u * 2 - 1)
        for i in range(n + 1):
            u = i / n; vs += [braco(u), s.lerp(h, .25 + .0 * u).lerp(h.lerp(a, .35), u) if False else h.lerp(s, .55 - .55 * u).lerp(h.lerp(a, .3), u * .6)]
        for i in range(n):
            fs.append((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2))
        faz('asa' + k, vs, fs)
    vs = [p('LeftUpLeg'), p('RightUpLeg'), p('RightFoot'), p('LeftFoot')]; faz('cauda', vs, [(0, 1, 2, 3)])


ASAS = []
def faz(n, vs, fs):
    d = bpy.data.meshes.new(n); d.from_pydata([tuple(v) for v in vs], [], fs); d.update(); o = bpy.data.objects.new(n, d); C.objects.link(o); d.materials.append(M['tela'])
    o.parent = eu; o.matrix_parent_inverse = base_m.inverted(); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .03; ASAS.append(o)


membrana()


def caixa(c, t, m, rot=(0, 0, 0), pai=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=c, rotation=rot); o = bpy.context.object; o.scale = t; o.data.materials.append(M[m]); o.parent = pai; return o


def bola(c, t, m, pai=None):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=c, segments=32, ring_count=18); o = bpy.context.object; o.scale = t; o.data.materials.append(M[m]); o.parent = pai
    for q in o.data.polygons: q.use_smooth = True
    return o


# ---------- Rio (o voo começa em y=0, z=ALT, e segue em -y) ----------
ALT = dict(X=330, Y=250, Z=120)[CL]
caixa((0, 0, -1), (9000, 9000, 2), 'mar'); random.seed(5)
if CL == 'Z':
    bola((70, -40, -20), (62, 95, 205), 'rocha'); bola((95, 40, -10), (90, 90, 60), 'mata'); bola((-120, 250, -10), (110, 130, 120), 'mata')
else:
    bola((190, 420, -20), (85, 100, 400), 'rocha'); bola((120, 560, -10), (130, 120, 160), 'mata')
for an, r, w, h in ((1.0, 1500, 420, 330), (1.35, 1900, 300, 520), (1.7, 1700, 380, 300), (2.05, 1500, 300, 430), (2.4, 1800, 500, 300), (.6, 1700, 400, 380)):
    bola((r * cos(an), r * sin(an), -20), (w, w * .7, h), 'mata')
caixa((-420, 900, 0), (700, 260, 4), 'areia', (0, 0, .25)); caixa((-420, 1080, 2), (900, 300, 6), 'mata', (0, 0, .25))
for k in range(160):
    x = random.uniform(-900, 500); y = random.uniform(980, 1300); h = random.uniform(25, 70); caixa((x, y - .25 * x * .6 - 60, h / 2), (random.uniform(14, 28), random.uniform(14, 28), h), random.choice(('predio', 'predio2')))

# avião
av = bpy.data.objects.new('av', None); C.objects.link(av)
if CL == 'X':
    bola((0, .6, -.75), (.62, 3.6, .68), 'aviao', av); caixa((0, 0, -.06), (10.5, 1.7, .12), 'verm', (0, 0, 0), av); caixa((0, 3.7, -.5), (3.4, .9, .08), 'verm', (0, 0, 0), av); caixa((0, 3.9, .1), (.08, 1.0, 1.2), 'verm', (0, 0, 0), av)
    bola((0, -.9, -.45), (.5, .8, .45), 'vidro', av); bola((0, -3.05, -.75), (.25, .35, .25), 'preto2', av); caixa((0, -3.2, -.75), (2.0, .04, .16), 'preto2', (0, .5, 0), av)
    for s in (-1, 1): caixa((s * 1.6, 0, -.75), (.06, .25, 1.5), 'aviao', (0, s * .9, 0), av)
if CL == 'Z':                                              # bondinho e cabo, cruzando por cima do caminho
    yb = -VEL * 1.9; zb = ALT + 5.2
    for dx in (-.4, .4): caixa((0, yb + dx, zb + 3.3), (900, .12, .12), 'cabo', (0, -.12, 0))
    caixa((.5, yb, zb + .2), (5.2, 2.8, 2.6), 'amarelo'); caixa((.5, yb, zb + .5), (5.3, 2.9, 1.1), 'vidro'); caixa((.5, yb, zb + 2.4), (.4, .4, 2.0), 'preto2')


def ease(u):
    u = max(0, min(1, u)); return u * u * (3 - 2 * u)


def corpo(t):
    """posição do quadril, inclinação (0 em pé, 90 de bruços), asa, rolagem"""
    y = -VEL * t
    if CL == 'X':
        u = ease((t - 1.5) / 1.1); pulo = 1.1 * sin(pi * min(1, max(0, (t - 1.45) / 1.1))) if t < 2.55 else 0
        return Vector((.15 * sin(t * 5), y, ALT + .88 + pulo + .15 * max(0, t - 1.5))), 82 * u, u, 4 * sin(t * 3) * u
    if CL == 'Y':
        return Vector((.25 * sin(t * 2.2), y, ALT - 6 * t)), 84 + 3 * sin(t * 3), 1, 14 * sin(t * 1.9)
    return Vector((1.2 * sin(t * 1.5), y, ALT - 3 * t)), 84 + 2 * sin(t * 4), 1, 18 * sin(t * 1.5 + .3)


cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); C.objects.link(cam); S.camera = cam; cam.rotation_mode = 'QUATERNION'; cam.data.clip_end = 6000; cam.data.clip_start = .05
# (t, dx, dy à frente do rosto, dz, lente, peso do rosto no alvo: 1 rosto, 0 quadril)
CAMS = dict(X=[(0, 1.1, -2.2, .75, 24, .25), (1.2, .9, -1.8, .5, 25, .5), (2.3, 1.0, -2.1, -.2, 26, .8), (3.6, .5, -1.7, -.25, 29, .95)],
            Y=[(0, -.5, -1.35, -.1, 29, 1), (1.2, .2, -1.6, -.2, 28, .95), (2.2, 1.1, -2.1, .35, 27, .8), (3.2, .4, -1.4, -.05, 29, 1)],
            Z=[(0, .2, -1.5, -.15, 29, .95), (1.4, -.8, -2.2, -.7, 25, .85), (2.2, -.9, -2.1, -.6, 25, .85), (3.4, .2, -1.25, -.05, 31, 1)])[CL]


def spl(t, k):
    xs = [c[0] for c in CAMS]; i = max(0, min(len(CAMS) - 2, bisect.bisect(xs, t) - 1)); a, b = CAMS[i], CAMS[i + 1]; return a[k] + (b[k] - a[k]) * ease((t - a[0]) / (b[0] - a[0]))


N = round(FPS * DUR); S.frame_start, S.frame_end, S.render.fps = 1, N, FPS
for f in range(1, N + 1):
    t = (f - 1) / FPS; pos, inc, asa, rol = corpo(t); forma(asa, t); eu.rotation_mode = 'QUATERNION'
    h0 = base_m @ eu.pose.bones[P + 'Hips'].head
    eu.matrix_world = Matrix.Translation(pos) @ Matrix.Rotation(radians(rol), 4, 'Y') @ Matrix.Rotation(radians(inc), 4, 'X') @ Matrix.Translation(-h0) @ base_m; bpy.context.view_layer.update()
    for dp in ('location', 'rotation_quaternion', 'scale'):
        eu.keyframe_insert(dp, frame=f)
    for pb in eu.pose.bones:
        pb.keyframe_insert('rotation_quaternion', frame=f); pb.keyframe_insert('location', frame=f)
    for o in ASAS:                                         # o tecido abre quando ele deita
        o.hide_render = False; o.scale = (1, 1, 1) if asa > .55 else (.001,) * 3; o.keyframe_insert('scale', frame=f)
    if CL == 'X':
        av.location = (.2 * sin(t * 4) * .3, -VEL * t - 5 * max(0, t - 1.6) ** 2 * 1.5, ALT - 2.6 * max(0, t - 1.55) ** 2); av.keyframe_insert('location', frame=f)
    rosto = mundo(eu, 'Head').lerp(mundo(eu, 'Head', True), .4); a = mundo(eu, 'Hips').lerp(rosto, spl(t, 5)); tr = Vector((.012 * sin(t * 41), 0, .012 * sin(t * 37)))
    cam.location = rosto + Vector((spl(t, 1), spl(t, 2), spl(t, 3))) + tr; cam.rotation_quaternion = (a - cam.location).to_track_quat('-Z', 'Y'); cam.data.lens = spl(t, 4)
    cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_quaternion', frame=f); cam.data.keyframe_insert('lens', frame=f)
R = S.render; R.engine = 'BLENDER_WORKBENCH'; R.resolution_x, R.resolution_y = 1280, 720
sh = S.display.shading; sh.light = 'STUDIO'; sh.color_type = 'MATERIAL'; sh.show_shadows = False; sh.show_cavity = True; S.display.render_aa = '8'
sh.background_type = 'VIEWPORT'; sh.background_color = (.35, .6, .85); S.view_settings.view_transform = 'Standard'; R.image_settings.file_format = 'JPEG'; os.makedirs(ARGS[0], exist_ok=True)
for f in ([int(x) for x in ARGS[1:]] or range(1, N + 1)):
    S.frame_set(f); R.filepath = f'{ARGS[0]}/q{f:04d}.jpg'; bpy.ops.render.render(write_still=True)
