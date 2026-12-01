"""Rascunho de movimento e câmera da abelha no Blender: o Claude monta a cena e o vídeo vira guia para o Google Flow.

Plano único de 15 s, 24 fps, 16:9: jardim com flores → gotas da mangueira em câmera lenta → porta → atravessa a fechadura →
mesa com a fileira de dominós → a abelha bate no primeiro e a fileira cai. Formas simples, cores lisas (Workbench), como no original.
Uso: blender -b -P cena.py -- <pasta-de-quadros> [--salvar cena.blend]
"""
import math
import random
import sys

import bpy
from mathutils import Vector

FPS, SEGUNDOS = 24, 15
QUADROS = FPS * SEGUNDOS
random.seed(7)
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
PASTA = args[0] if args else '/tmp/abelha-quadros'
SALVAR = args[args.index('--salvar') + 1] if '--salvar' in args else None

# Coordenadas: a abelha anda em +Y. Jardim em y < 0, parede com a porta em y = 0, sala em y > 0.
FECHADURA = Vector((0.0, 0.0, 1.0))
MESA_Z = 0.76
DOMINO_INI_Y, DOMINO_N, DOMINO_PASSO, DOMINO_INTERVALO = 1.3, 60, 0.06, 0.09
GOTAS_Y = -6.2
T_TOQUE = 7.6


def limpar() -> None:
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()
    for bloco in (bpy.data.meshes, bpy.data.materials, bpy.data.curves):
        for item in list(bloco):
            bloco.remove(item)


def cor(obj, rgba) -> None:
    obj.color = rgba


def caixa(nome, loc, tam, rgba):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    obj = bpy.context.object
    obj.name = nome
    obj.scale = (tam[0] / 2, tam[1] / 2, tam[2] / 2)
    cor(obj, rgba)
    return obj


def cilindro(nome, loc, raio, altura, rgba, vertices=16):
    bpy.ops.mesh.primitive_cylinder_add(location=loc, radius=raio, depth=altura, vertices=vertices)
    obj = bpy.context.object
    obj.name = nome
    cor(obj, rgba)
    return obj


def esfera(nome, loc, raio, rgba, seg=16):
    bpy.ops.mesh.primitive_uv_sphere_add(location=loc, radius=raio, segments=seg, ring_count=seg // 2)
    obj = bpy.context.object
    obj.name = nome
    cor(obj, rgba)
    return obj


def jardim() -> None:
    caixa('chao_jardim', (0, -7, -0.05), (14, 14, 0.1), (0.62, 0.78, 0.55, 1))
    caixa('caminho', (0, -6, 0.005), (1.1, 12, 0.01), (0.80, 0.74, 0.64, 1))
    cores = [(0.78, 0.48, 0.82, 1), (0.88, 0.45, 0.45, 1), (0.92, 0.66, 0.84, 1), (0.95, 0.95, 0.95, 1)]
    for _ in range(170):
        x = random.choice([-1, 1]) * random.uniform(0.6, 4.5)
        y = random.uniform(-12, -0.6)
        h = random.uniform(0.35, 1.25)
        cilindro('haste', (x, y, h / 2), 0.012, h, (0.36, 0.60, 0.29, 1), vertices=6)
        flor = cilindro('flor', (x, y, h), 0.09, 0.03, random.choice(cores), vertices=12)
        flor.rotation_euler = (random.uniform(-0.4, 0.4), random.uniform(-0.4, 0.4), 0)
    # mangueira atravessando o caminho e o arco de gotas paradas no ar (a câmera passa por dentro delas, em câmera lenta)
    cilindro('mangueira', (0.6, -6.3, 0.03), 0.025, 1.6, (0.25, 0.45, 0.25, 1)).rotation_euler = (0, math.pi / 2, 0.35)
    for i in range(160):
        k = random.random()
        x = 1.4 - 2.8 * k + random.uniform(-0.05, 0.05)
        z = 0.1 + 0.85 * math.sin(math.pi * k) + random.uniform(-0.08, 0.08)
        y = GOTAS_Y + random.uniform(-0.3, 0.3)
        perto = abs(x) < 0.35 and abs(z - 0.8) < 0.2   # as do meio, onde a câmera passa, são maiores
        esfera('gota', (x, y, z), random.uniform(0.02, 0.05) if perto else random.uniform(0.01, 0.025), (0.85, 0.92, 1.0, 1), seg=10)


def casa() -> None:
    parede = (0.86, 0.86, 0.84, 1)
    # parede da frente com o vão da porta
    caixa('parede_esq', (-2.6, 0, 1.5), (4.0, 0.2, 3.0), parede)
    caixa('parede_dir', (2.6, 0, 1.5), (4.0, 0.2, 3.0), parede)
    caixa('parede_cima', (0, 0, 2.6), (1.2, 0.2, 0.8), parede)
    caixa('telhado', (0, -0.35, 3.05), (9.5, 0.8, 0.15), (0.74, 0.74, 0.74, 1))
    # porta em quatro peças, deixando o buraco da fechadura vazado
    madeira = (0.62, 0.50, 0.40, 1)
    vao = 0.13
    caixa('porta_esq', (-0.6 + (0.6 - vao / 2) / 2 - 0.0, -0.02, 1.1), (0.6 - vao / 2, 0.08, 2.2), madeira).location.x = -0.6 + (0.6 - vao / 2) / 2
    caixa('porta_dir', (0.6 - (0.6 - vao / 2) / 2, -0.02, 1.1), (0.6 - vao / 2, 0.08, 2.2), madeira)
    caixa('porta_baixo', (0, -0.02, (FECHADURA.z - vao) / 2), (vao, 0.08, FECHADURA.z - vao), madeira)
    caixa('porta_cima', (0, -0.02, (FECHADURA.z + vao + 2.2) / 2), (vao, 0.08, 2.2 - FECHADURA.z - vao), madeira)
    espelho = cilindro('espelho_fechadura', (0, -0.07, FECHADURA.z), 0.2, 0.01, (0.80, 0.68, 0.32, 1), vertices=24)
    espelho.rotation_euler = (math.pi / 2, 0, 0)
    espelho.scale = (0.75, 1.4, 1)
    # recorta o espelho no centro para o buraco aparecer
    furo = cilindro('furo_tmp', (0, -0.07, FECHADURA.z), 0.075, 0.2, (0, 0, 0, 1), vertices=24)
    furo.rotation_euler = (math.pi / 2, 0, 0)
    mod = espelho.modifiers.new('furo', 'BOOLEAN')
    mod.object = furo
    mod.operation = 'DIFFERENCE'
    bpy.context.view_layer.objects.active = espelho
    bpy.ops.object.modifier_apply(modifier='furo')
    bpy.data.objects.remove(furo)


def sala() -> None:
    caixa('chao_sala', (0, 5, -0.02), (8, 10, 0.04), (0.80, 0.72, 0.62, 1))
    caixa('parede_fundo', (0, 9.8, 1.5), (8, 0.2, 3), (0.88, 0.88, 0.86, 1))
    caixa('teto', (0, 5, 3.0), (8, 10, 0.1), (0.93, 0.93, 0.92, 1))
    caixa('janela', (0, 9.68, 1.6), (2.4, 0.05, 1.4), (0.55, 0.75, 0.55, 1))
    caixa('parede_lado_e', (-3.8, 5, 1.5), (0.2, 10, 3), (0.90, 0.90, 0.88, 1))
    caixa('parede_lado_d', (3.8, 5, 1.5), (0.2, 10, 3), (0.90, 0.90, 0.88, 1))
    caixa('mesa', (0, 4.4, MESA_Z - 0.03), (1.4, 7.0, 0.06), (0.86, 0.80, 0.70, 1))
    for x in (-0.6, 0.6):
        for y in (1.1, 7.7):
            caixa('perna', (x, y, (MESA_Z - 0.06) / 2), (0.08, 0.08, MESA_Z - 0.06), (0.75, 0.68, 0.58, 1))
    for y in (2.2, 4.2, 6.2):
        for x in (-1.15, 1.15):
            caixa('cadeira', (x, y, 0.45), (0.45, 0.45, 0.9), (0.78, 0.72, 0.62, 1))


def dominos(t_toque: float) -> list:
    """Fileira reta no meio da mesa; cada dominó cai DOMINO_INTERVALO s depois do anterior (a queda dura ~5 s, como no original)."""
    pecas = []
    for i in range(DOMINO_N):
        y = DOMINO_INI_Y + i * DOMINO_PASSO
        d = caixa(f'domino_{i:02d}', (0, y, MESA_Z + 0.06), (0.05, 0.016, 0.12), (0.97, 0.97, 0.95, 1))
        bpy.context.scene.cursor.location = (0, y + 0.008, MESA_Z)   # pivô na aresta da frente, para tombar para +Y
        bpy.ops.object.origin_set(type='ORIGIN_CURSOR')
        q0 = int((t_toque + i * DOMINO_INTERVALO) * FPS)
        d.rotation_euler = (0, 0, 0)
        d.keyframe_insert('rotation_euler', frame=q0)
        d.rotation_euler = (-math.radians(76), 0, 0)
        d.keyframe_insert('rotation_euler', frame=q0 + 5)
        pecas.append(d)
    return pecas


def frente_da_queda(t: float) -> float:
    return DOMINO_INI_Y + max(0.0, (t - T_TOQUE) / DOMINO_INTERVALO) * DOMINO_PASSO


M = MESA_Z
# Coreografia copiada do original, segundo a segundo: (t, abelha xyz, câmera xyz, para onde a câmera olha ou None = a abelha)
# O ritmo vem do espaçamento: rápido no jardim, câmera lenta nas gotas, rápido até a porta, devagar na fechadura,
# abre a sala, desce até a mesa e passa colada na fileira, cruzando de um lado para o outro.
TOMADAS = [
    (0.0, (0.0, -11.0, 0.32), (0.06, -11.33, 0.20), None),        # jardim, rente ao chão, rápido
    (2.0, (0.0, -7.25, 0.62), (0.03, -7.55, 0.52), None),
    (3.0, (0.0, -6.45, 0.8), (0.02, -6.68, 0.78), None),          # entra nas gotas: câmera lenta
    (3.7, (0.0, -6.0, 0.84), (0.0, -6.2, 0.83), None),
    (5.0, (0.0, -0.8, 1.0), (0.0, -1.08, 1.0), None),             # dispara até a porta
    (5.6, (0.0, -0.14, 1.0), (0.0, -0.33, 1.0), None),            # colada na fechadura, devagar
    (6.2, (0.0, 0.45, 0.98), (0.0, 0.14, 1.0), None),             # atravessa
    (6.9, (0.0, 0.85, 0.9), (0.0, 0.55, 1.0), (0.0, 4.5, 0.78)),  # abre a sala, olhando a fileira no meio da mesa
    (7.6, (0.0, DOMINO_INI_Y - 0.035, M + 0.07), (0.12, 0.98, M + 0.06), None),   # desce até a mesa e encosta no primeiro
]
for t, xa, xc, za, zc in [(8.6, -0.06, 0.075, 0.09, 0.045), (9.6, -0.06, 0.065, 0.1, 0.04),     # colada à direita da fileira
                          (10.4, 0.0, -0.09, 0.11, 0.05),                                         # cruza para a esquerda
                          (11.4, 0.05, -0.075, 0.1, 0.04), (12.4, 0.03, -0.06, 0.11, 0.045)]:
    f = frente_da_queda(t)
    TOMADAS.append((t, (xa, f + 0.04, M + za), (xc, f - 0.22, M + zc), (xa * 0.5, f + 0.35, M + 0.06)))
TOMADAS += [
    (13.6, (0.0, frente_da_queda(12.9) + 0.25, M + 0.14), (-0.04, frente_da_queda(12.9) - 0.15, M + 0.05), None),
    (15.0, (0.0, frente_da_queda(12.9) + 0.9, M + 0.25), (0.0, frente_da_queda(12.9) + 0.2, M + 0.08), None),   # segue rumo à janela
]


def abelha():
    corpo = esfera('abelha', (0, 0, 0), 0.03, (0.95, 0.80, 0.20, 1))
    corpo.scale = (0.8, 1.4, 0.8)
    for k in (-0.4, 0.0, 0.4):
        faixa = cilindro('listra', (0, k * 0.03, 0), 0.031, 0.006, (0.08, 0.08, 0.08, 1), vertices=16)
        faixa.rotation_euler = (math.pi / 2, 0, 0)
        faixa.parent = corpo
    asas = []
    for lado in (-1, 1):
        asa = esfera('asa', (lado * 0.035, 0, 0.02), 0.025, (0.92, 0.96, 1.0, 1), seg=8)
        asa.scale = (1.2, 0.6, 0.15)
        asa.parent = corpo
        for q in range(0, QUADROS + 1, 2):   # bate a asa a cada 2 quadros
            asa.rotation_euler = (0, lado * (0.5 if (q // 2) % 2 else -0.4), 0)
            asa.keyframe_insert('rotation_euler', frame=q)
        asas.append(asa)
    for t, pos, _, _ in TOMADAS:
        corpo.location = pos
        corpo.keyframe_insert('location', frame=round(t * FPS) + 1)
    return corpo


def camera(abelha_obj):
    """Câmera com lente larga e colada na abelha; mira num alvo próprio, que segue a abelha ou olha a fileira."""
    bpy.ops.object.camera_add()
    cam = bpy.context.object
    cam.data.lens = 18
    cam.data.clip_start = 0.003
    bpy.ops.object.empty_add(location=(0, 0, 0))
    mira = bpy.context.object
    mira.name = 'mira'
    for t, pos, cam_pos, olhar in TOMADAS:
        q = round(t * FPS) + 1
        cam.location = cam_pos
        cam.keyframe_insert('location', frame=q)
        mira.location = olhar or pos
        mira.keyframe_insert('location', frame=q)
    rastro = cam.constraints.new('TRACK_TO')
    rastro.target = mira
    rastro.track_axis = 'TRACK_NEGATIVE_Z'
    rastro.up_axis = 'UP_Y'
    bpy.context.scene.camera = cam
    return cam


def cena_render() -> None:
    cena = bpy.context.scene
    cena.render.engine = 'BLENDER_WORKBENCH'
    cena.display.shading.light = 'FLAT'   # cores lisas e claras; sombra e cavidade dão o volume
    cena.display.shading.color_type = 'OBJECT'
    cena.display.shading.show_shadows = True
    cena.display.shading.show_cavity = True
    cena.render.resolution_x, cena.render.resolution_y = 1280, 720
    cena.render.fps = FPS
    cena.frame_start, cena.frame_end = 1, QUADROS
    cena.render.image_settings.file_format = 'PNG'
    cena.render.filepath = PASTA.rstrip('/') + '/q_'
    cena.world.color = (0.80, 0.84, 0.88)
    cena.view_settings.view_transform = 'Standard'   # cores claras e lisas, como o viewport do original


def main() -> None:
    limpar()
    jardim()
    casa()
    sala()
    dominos(T_TOQUE)
    corpo = abelha()
    camera(corpo)
    cena_render()
    if SALVAR:
        bpy.ops.wm.save_as_mainfile(filepath=SALVAR)
    bpy.ops.render.render(animation=True)


main()
