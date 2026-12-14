# Cena pequena: uma mesa (feita no Sculta), um boneco de formas simples e a câmera chegando perto.
# Rodar sem abrir o Blender:
#   blender -b -P cena.py -- --previa   (1 quadro pequeno, pra conferir)
#   blender -b -P cena.py               (o vídeo inteiro, quadro a quadro, na pasta quadros/)
import math
import sys
import bpy

SEGUNDOS, FPS = 4, 30


def limpar_cena():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def material(nome, cor):
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*cor, 1)
    return m


def forma(tipo, nome, cor, **medidas):
    getattr(bpy.ops.mesh, f"primitive_{tipo}_add")(**medidas)
    objeto = bpy.context.object
    objeto.name = nome
    objeto.data.materials.append(material(nome, cor))
    bpy.ops.object.shade_smooth()
    return objeto


def montar_boneco():
    forma("cylinder", "corpo", (0.1, 0.4, 0.9), radius=0.25, depth=0.7, location=(1.2, 0, 0.35))
    forma("uv_sphere", "cabeca", (1.0, 0.8, 0.6), radius=0.22, location=(1.2, 0, 0.92))
    for lado in (-0.08, 0.08):
        forma("uv_sphere", "olho", (0.05, 0.05, 0.05), radius=0.035, location=(1.0, lado, 0.97))


def montar_cenario():
    forma("plane", "chao", (0.9, 0.85, 0.75), size=20)
    bpy.ops.import_scene.gltf(filepath="mesa.glb")   # a peça que o Sculta gerou
    sol = bpy.data.lights.new("sol", "SUN")
    sol.energy = 3
    luz = bpy.data.objects.new("sol", sol)
    luz.rotation_euler = (math.radians(50), 0, math.radians(30))
    bpy.context.collection.objects.link(luz)
    ceu = bpy.data.worlds.new("ceu")
    ceu.use_nodes = True
    ceu.node_tree.nodes["Background"].inputs["Color"].default_value = (0.55, 0.7, 0.9, 1)
    bpy.context.scene.world = ceu


def camera_chegando():
    camera = bpy.data.objects.new("camera", bpy.data.cameras.new("camera"))
    bpy.context.collection.objects.link(camera)
    bpy.context.scene.camera = camera
    alvo = bpy.data.objects.new("alvo", None)
    alvo.location = (0.6, 0, 0.6)
    bpy.context.collection.objects.link(alvo)
    mirar = camera.constraints.new("TRACK_TO")
    mirar.target = alvo
    for quadro, posicao in ((1, (-5, -4, 2.5)), (SEGUNDOS * FPS, (-2.2, -1.6, 1.4))):
        camera.location = posicao
        camera.keyframe_insert("location", frame=quadro)


def configurar_render():
    cena = bpy.context.scene
    motores = {item.identifier for item in cena.render.bl_rna.properties["engine"].enum_items}
    cena.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in motores else "BLENDER_EEVEE"
    cena.render.resolution_x, cena.render.resolution_y = 1080, 1920   # vertical, pra Reels e Shorts
    cena.render.fps = FPS
    cena.frame_end = SEGUNDOS * FPS
    cena.render.image_settings.file_format = "PNG"
    cena.render.filepath = "quadros/q_"


limpar_cena()
montar_cenario()
montar_boneco()
camera_chegando()
configurar_render()
if "--previa" in sys.argv:
    bpy.context.scene.render.resolution_percentage = 25
    bpy.context.scene.frame_set(SEGUNDOS * FPS // 2)
    bpy.context.scene.render.filepath = "previa.png"
    bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
