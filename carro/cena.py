"""Carro na estrada à beira-mar, câmera num plano só. Uso: blender -b -P cena.py -- <pasta> [quadros...]
Eixos: carro anda em +y, mar à direita (+x), morro à esquerda; motorista à esquerda (Brasil)."""
import random
import sys
from math import exp, pi, sin

import bpy
from mathutils import Vector, noise

ARGS = sys.argv[sys.argv.index('--') + 1:]
FPS, DUR, VEL, FAIXA = 24, 15, 16.0, 1.7
bpy.ops.wm.read_factory_settings(use_empty=True)
S, C = bpy.context.scene, bpy.context.collection
random.seed(4)


def mat(n, c):
    m = bpy.data.materials.new(n); m.diffuse_color = (*c, 1); return m


M = {n: mat(n, c) for n, c in dict(asfalto=(.05, .055, .07), faixa=(.85, .85, .8), amarela=(.85, .6, .08), acost=(.32, .29, .22), morro=(.16, .25, .09), rocha=(.30, .25, .2), mar=(.02, .22, .33),
                                   vermelho=(.62, .02, .02), preto=(.02, .02, .025), banco=(.16, .10, .06), pele=(.62, .42, .32), roupa=(.04, .045, .06), metal=(.5, .5, .52), farol=(.95, .95, .85),
                                   ilha=(.12, .2, .1), lanterna=(1, .1, .05)).items()}


def add(o, m, pai=None):
    o.data.materials.append(M[m]); o.parent = pai; return o


def caixa(c, t, m, pai=None, rot=(0, 0, 0), b=.02):
    bpy.ops.mesh.primitive_cube_add(size=1, location=c, rotation=rot); o = bpy.context.object; o.scale = t
    if b:
        d = o.modifiers.new('b', 'BEVEL'); d.width = b; d.segments = 2
    return add(o, m, pai)


def bola(c, t, m, pai=None):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=c, segments=24, ring_count=14); o = bpy.context.object; o.scale = t
    bpy.ops.object.shade_smooth(); return add(o, m, pai)


def tubo(a, b, r, m, pai=None):
    a, b = Vector(a), Vector(b)
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=(b - a).length, location=(a + b) / 2, vertices=16); o = bpy.context.object
    o.rotation_euler = (b - a).to_track_quat('Z', 'Y').to_euler(); return add(o, m, pai)


def malha(n, v, f, m, pai=None):
    d = bpy.data.meshes.new(n); d.from_pydata(v, [], f); d.update(); o = bpy.data.objects.new(n, d); C.objects.link(o); return add(o, m, pai)


# ---------- estrada (reta onde o carro anda, curva longe) ----------
def eixo(y):
    return -.0011 * max(0, y - 285) ** 2 - .0006 * max(0, -25 - y) ** 2


YS = [-160 + 4 * k for k in range(161)]


def fita(x0, x1, z, m, ys=YS, z1=None):
    v = [(eixo(y) + x, y, zz) for y in ys for x, zz in ((x0, z), (x1, z if z1 is None else z1))]
    return malha(m, v, [(2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2) for k in range(len(ys) - 1)], m)


fita(-3.8, 3.8, 0, 'asfalto'); fita(3.8, 5.0, -.01, 'acost'); fita(-5.2, -3.8, -.01, 'acost')
fita(3.45, 3.6, .012, 'faixa'); fita(-3.6, -3.45, .012, 'faixa')
for y in range(-160, 480, 8):
    fita(-.07, .07, .012, 'amarela', [y, y + 2, y + 4])
for y in range(-160, 480, 3):
    caixa((eixo(y) + 4.75, y, .35), (.12, .10, .8), 'metal', b=0)
malha('guard', [(eixo(y) + 4.66, y, z) for y in YS for z in (.50, .82)], [(2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2) for k in range(len(YS) - 1)], 'metal')
# encosta para o mar e morro
XS = [5.0, 6.5, 8, 10, 13, 17]
v = [(eixo(y) + x + 1.2 * noise.noise((x, y * .08, 1)), y, -.02 - 1.35 * (x - 5) + (1.2 * noise.noise((x * .4, y * .12, 5)) if x > 5 else 0)) for y in YS for x in XS]
malha('encosta', v, [(6 * k + i, 6 * k + i + 1, 6 * k + i + 7, 6 * k + i + 6) for k in range(160) for i in range(5)], 'rocha')
XM = [-5.2, -6.5, -9, -13, -18, -26, -38, -60]
v = [(eixo(y) + x, y, (0 if x == -5.2 else min(34, (-x - 5.2) * (1.25 + .45 * noise.noise((0, y * .02, 9)))) * (1 + .25 * noise.noise((x * .1, y * .06, 2))))) for y in YS for x in XM]
malha('morro', v, [(8 * k + i, 8 * k + i + 8, 8 * k + i + 9, 8 * k + i + 1) for k in range(160) for i in range(7)], 'morro')
caixa((1500, 200, -10.1), (3000, 6000, .2), 'mar', b=0)
for x, y, sx, sy, h in ((170, 620, 60, 26, 16), (270, 560, 34, 20, 22), (90, 760, 40, 24, 12), (330, 700, 70, 30, 10), (230, 260, 46, 26, 14)):
    bola((x, y, -10), (sx, sy, h), 'ilha')
# dois picos ao fundo, vistos quando a câmera olha para trás
for x, y, r, h in ((-70, -330, 62, 150), (-5, -370, 48, 100)):
    v, n = [], 28
    perfil = [(1, 0), (.86, .28), (.70, .55), (.50, .80), (.26, .96), (.0, 1.0)]
    for rr, hh in perfil:
        for k in range(n):
            a = 2 * pi * k / n; j = 1 + .12 * noise.noise((rr * 3, k * .5, x))
            v.append((x + r * rr * j * sin(a), y + r * rr * j * sin(a + pi / 2), hh * h - 10))
    malha('pico', v, [(n * i + k, n * i + (k + 1) % n, n * (i + 1) + (k + 1) % n, n * (i + 1) + k) for i in range(5) for k in range(n)], 'rocha' if h > 120 else 'ilha')

# ---------- carro ----------
CARRO = bpy.data.objects.new('carro', None); C.objects.link(CARRO)
# corpo em quatro partes (frente, traseira e duas portas): a cabine fica oca de verdade
rodas = []
for y in (-1.42, 1.42):
    bpy.ops.mesh.primitive_cylinder_add(radius=.39, depth=3, location=(0, y, .34), rotation=(0, pi / 2, 0), vertices=32)
    bpy.context.object.hide_render = True; bpy.context.object.parent = CARRO; rodas.append(bpy.context.object)


def parte(perfil, x0, x1):
    n = len(perfil)
    v = [(x, y, z) for x in (x0, x1) for y, z in perfil]
    o = malha('corpo', v, [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(k, n + k, n + (k + 1) % n, (k + 1) % n) for k in range(n)], 'vermelho', CARRO)
    bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active = o; o.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT')
    for r in rodas:
        m = o.modifiers.new('r', 'BOOLEAN'); m.object = r; m.operation = 'DIFFERENCE'
    bv = o.modifiers.new('bv', 'BEVEL'); bv.width = .05; bv.segments = 3; bv.limit_method = 'ANGLE'


parte([(.72, .955), (1.45, .88), (2.05, .72), (2.26, .50), (2.20, .26), (.72, .26)], -.91, .91)
parte([(-2.25, .40), (-2.27, .72), (-2.12, .90), (-1.5, .99), (-.80, .975), (-.80, .26), (-2.18, .26)], -.91, .91)
for sx in (-1, 1):
    parte([(-.86, .965), (.78, .945), (.78, .26), (-.86, .26)], sx * .80, sx * .91)
for sx in (-1, 1):
    for y in (-1.42, 1.42):
        tubo((sx * .62, y, .34), (sx * .915, y, .34), .34, 'preto', CARRO); tubo((sx * .90, y, .34), (sx * .93, y, .34), .22, 'metal', CARRO)
    tubo((sx * .74, .86, .95), (sx * .56, .22, 1.30), .035, 'vermelho', CARRO); tubo((sx * .56, .22, 1.30), (sx * .56, -.50, 1.31), .035, 'vermelho', CARRO)
    tubo((sx * .56, -.50, 1.31), (sx * .70, -1.55, 1.0), .05, 'vermelho', CARRO); tubo((sx * .59, -.52, 1.28), (sx * .80, -.62, .97), .04, 'vermelho', CARRO)
    bola((sx * .62, 2.02, .70), (.16, .16, .13), 'farol', CARRO); bola((sx * 1.0, .70, 1.0), (.11, .06, .07), 'vermelho', CARRO)
caixa((0, -.14, 1.325), (1.12, .74, .04), 'vermelho', CARRO); caixa((0, -2.27, .74), (1.55, .03, .06), 'lanterna', CARRO)
caixa((0, -.05, .43), (1.5, 1.6, .05), 'preto', CARRO); caixa((0, .66, .86), (1.5, .32, .20), 'preto', CARRO); caixa((0, -.1, .58), (.22, 1.1, .26), 'preto', CARRO)
for x in (-.38, .38):
    caixa((x, -.28, .60), (.50, .52, .16), 'banco', CARRO, b=.05); caixa((x, -.56, .86), (.48, .14, .58), 'banco', CARRO, (-.22, 0, 0), .05); caixa((x, -.66, 1.16), (.24, .09, .16), 'banco', CARRO, (-.15, 0, 0), .04)
# motorista (boneco): boné, olhar na estrada, mãos no volante
caixa((-.38, -.40, .86), (.40, .24, .46), 'roupa', CARRO, (-.16, 0, 0), .08); tubo((-.38, -.40, 1.02), (-.38, -.36, 1.12), .05, 'pele', CARRO)
bola((-.38, -.34, 1.15), (.078, .092, .105), 'pele', CARRO); bola((-.38, -.35, 1.19), (.088, .10, .06), 'preto', CARRO); caixa((-.38, -.235, 1.185), (.14, .12, .015), 'preto', CARRO, b=.005)
bola((-.38, -.245, 1.14), (.018, .02, .02), 'pele', CARRO)
bpy.ops.mesh.primitive_torus_add(major_radius=.165, minor_radius=.017, location=(-.38, .27, .93), rotation=(1.2, 0, 0)); add(bpy.context.object, 'preto', CARRO)
for sx in (-1, 1):
    tubo((-.38 + sx * .20, -.36, 1.0), (-.38 + sx * .24, -.10, .84), .05, 'roupa', CARRO); tubo((-.38 + sx * .24, -.10, .84), (-.38 + sx * .155, .22, .95), .04, 'roupa', CARRO)
    bola((-.38 + sx * .155, .25, .96), (.045, .05, .045), 'pele', CARRO)
CARRO.location = (FAIXA, 0, 0); CARRO.keyframe_insert('location', frame=0)
CARRO.location = (FAIXA, VEL * DUR, 0); CARRO.keyframe_insert('location', frame=DUR * FPS)

# ---------- câmera (tempos medidos no original) ----------
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); C.objects.link(co); S.camera = co; co.parent = CARRO
alvo = bpy.data.objects.new('a', None); C.objects.link(alvo); alvo.parent = CARRO
t = co.constraints.new('TRACK_TO'); t.target = alvo; t.track_axis = 'TRACK_NEGATIVE_Z'; t.up_axis = 'UP_Y'
cam.lens, cam.clip_start, cam.clip_end = 24, .02, 4000
K = [(0, (.7, -9.2, 2.0), (.5, 4, 1.0)), (1.0, (.8, -8.0, 1.85), (.3, 3, .95)), (2.0, (1.9, -5.2, 1.55), (.1, .6, .9)), (2.8, (3.0, -2.9, 1.35), (0, .2, .9)), (3.5, (2.75, -.75, 1.22), (0, .05, .95)),
     (4.1, (1.75, .12, 1.13), (-.25, -.1, 1.03)), (4.7, (.82, .26, 1.11), (-.38, -.28, 1.05)), (5.5, (.36, .36, 1.10), (-.36, -.30, 1.06)), (8.1, (.20, .50, 1.11), (-.36, -.30, 1.06)),
     (8.8, (.10, .74, 1.13), (-.30, -.25, 1.06)), (9.4, (.06, 1.45, 1.27), (-.15, 0, 1.05)), (10.2, (.02, 2.9, 1.25), (0, 0, .9)), (11.3, (-.1, 5.0, 1.15), (0, 0, .85)), (13.0, (-.7, 8.6, 1.5), (-.2, 0, .95)),
     (15.0, (-1.1, 11.5, 1.9), (-.4, 0, 1.1))]
for tt, p, a in K:
    co.location = p; co.keyframe_insert('location', frame=tt * FPS); alvo.location = a; alvo.keyframe_insert('location', frame=tt * FPS)
for o in (co, alvo, CARRO):
    ac = o.animation_data.action
    curvas = ac.fcurves if hasattr(ac, 'fcurves') else [f for l in ac.layers for s in l.strips for b in s.channelbags for f in b.fcurves]
    for f in curvas:
        for k in f.keyframe_points:
            k.interpolation = 'LINEAR' if o is CARRO else 'BEZIER'
            if o is not CARRO:
                k.handle_left_type = k.handle_right_type = 'AUTO_CLAMPED'

S.render.engine = 'BLENDER_WORKBENCH'; sh = S.display.shading
sh.light, sh.color_type, sh.show_cavity, sh.show_shadows, sh.background_type = 'STUDIO', 'MATERIAL', True, True, 'VIEWPORT'
sh.background_color = (.62, .78, .92); S.view_settings.view_transform = 'Standard'
S.world = bpy.data.worlds.new('w'); S.world.color = (.62, .78, .92); sh.background_type = 'WORLD'
S.render.fps, S.frame_start, S.frame_end = FPS, 0, DUR * FPS - 1
S.render.resolution_x, S.render.resolution_y = 1280, 720
S.render.image_settings.file_format = 'JPEG'; S.render.image_settings.quality = 95
bpy.ops.wm.save_as_mainfile(filepath=ARGS[0] + '/carro.blend')
if len(ARGS) > 1:
    for q in ARGS[1:]:
        S.frame_set(int(q)); S.render.filepath = f'{ARGS[0]}/t{q}.jpg'; bpy.ops.render.render(write_still=True)
else:
    S.render.filepath = ARGS[0] + '/q/q'; bpy.ops.render.render(animation=True)
