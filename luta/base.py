"""Base das cenas: importa Mixamo, emenda clipes, pinta o boneco.
Veio de luta.py. Um plano por ação: CLIPE=A|B|C|D blender -b -P luta.py -- <pasta> [quadros...]; sem CLIPE, plano único.
Cada golpe começa e termina na base da ginga; a emenda alinha posição e giro do quadril do fim com o do começo do seguinte."""
import bisect, os, random, sys
from math import atan2, cos, pi, sin, radians
import bpy
from mathutils import Matrix, Quaternion, Vector

ARGS = sys.argv[sys.argv.index('--') + 1:]
AQUI = os.path.dirname(os.path.abspath(__file__)); MX = AQUI + '/mixamo/'
FPS, P = 24, 'mixamorig1:'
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


def na(arm, osso, tam, m, ao=0.5, desl=(0, 0, 0), bola=False):
    """Peça presa ao osso (mundo da pose T)."""
    b = arm.pose.bones[P + osso]; w = arm.matrix_world; c = (w @ b.head).lerp(w @ b.tail, ao) + Vector(desl)
    (bpy.ops.mesh.primitive_uv_sphere_add if bola else bpy.ops.mesh.primitive_cube_add)(location=c, **(dict(radius=.5) if bola else dict(size=1)))
    o = bpy.context.object; o.scale = tam; o.data.materials.append(M[m])
    if not bola:
        d = o.modifiers.new('b', 'BEVEL'); d.width = .03; d.segments = 2
    bpy.context.view_layer.update(); mw = o.matrix_world.copy(); o.parent = arm; o.parent_type = 'BONE'; o.parent_bone = P + osso; o.matrix_world = mw


def aplicar(arm, base, T, q):
    arm.matrix_world = T @ base
    for b in arm.pose.bones:
        r, l = q[b.name]; b.rotation_mode = 'QUATERNION'; b.rotation_quaternion = r; b.location = l


def mundo(arm, osso, cauda=False):
    b = arm.pose.bones[P + osso]; return arm.matrix_world @ (b.tail if cauda else b.head)


