# Headless Blender build of the dash bobblehead (helpers shared with phone.py / moto.py). Run:
#   blender -b --factory-startup --python assets/models/src/bobble.py -- assets/models/bobble.glb [preview.png]
# Authored in game axes (x right, y up, z forward); G() maps them to Blender (x, -z, y) so the glTF
# exporter's Y-up conversion lands back on game axes. Colours are material names the game maps at load:
import bpy, bmesh, sys, math
from mathutils import Vector, Matrix
argv = sys.argv[sys.argv.index('--') + 1:]
OUT = argv[0]; PREVIEW = argv[1] if len(argv) > 1 else None
bpy.ops.wm.read_factory_settings(use_empty=True)
COLS = { 'BASE': (0.07, 0.11, 0.28), 'YELLOW': (1.0, 0.78, 0.12), 'BLUE': (0.10, 0.30, 0.78), 'BLUE_DK': (0.07, 0.2, 0.55), 'BOOT': (0.10, 0.08, 0.07),
  'SKIN': (1.0, 0.80, 0.60), 'METAL': (0.62, 0.62, 0.65), 'H_SKIN': (1.0, 0.80, 0.60), 'H_SKIN_DK': (0.85, 0.58, 0.42), 'H_HAIR': (1.0, 0.84, 0.30),
  'H_BROW': (0.55, 0.38, 0.12), 'H_BLACK': (0.03, 0.03, 0.035), 'H_WHITE': (1.0, 1.0, 0.97), 'H_MOUTH': (0.35, 0.06, 0.06) }
MATS = {}
for k, c in COLS.items():
    m = bpy.data.materials.new(k); m.diffuse_color = (*c, 1); m.use_nodes = True
    bsdf = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); bsdf.inputs['Base Color'].default_value = (*c, 1)
    MATS[k] = m
parts = []
def G(x, y, z): return Vector((x, -z, y))
def finish(o, mat, smooth=False):
    o.data.materials.clear(); o.data.materials.append(MATS[mat]); parts.append(o); return o
def box(sx, sy, sz, x, y, z, mat, bevel=0.0, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=G(x, y, z)); o = bpy.context.object
    o.scale = (sx, sz, sy); o.rotation_euler = (math.radians(-rot[0]), math.radians(rot[2]), math.radians(-rot[1]))
    if bevel: md = o.modifiers.new('b', 'BEVEL'); md.width = bevel; md.segments = 1
    return finish(o, mat)
def orient(o, d):
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(G(*d).normalized())
def cyl(r, length, x, y, z, d, mat, verts=10, r2=None):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=length, location=G(x, y, z))
    else: bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r, radius2=r2, depth=length, location=G(x, y, z))
    o = bpy.context.object; orient(o, d); return finish(o, mat)
def rod(a, b, r, mat, verts=6):
    a, b = Vector(a), Vector(b); m = (a + b) / 2; d = b - a
    return cyl(r, d.length, m.x, m.y, m.z, d, mat, verts)
def sphere(r, x, y, z, mat, sx=1, sy=1, sz=1, seg=10, ring=7):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=ring, radius=r, location=G(x, y, z)); o = bpy.context.object
    o.scale = (sx, sz, sy); return finish(o, mat)
def torus(R, r, x, y, z, mat, seg=14, mseg=6):
    bpy.ops.mesh.primitive_torus_add(major_segments=seg, minor_segments=mseg, major_radius=R, minor_radius=r, location=G(x, y, z)); o = bpy.context.object
    orient(o, (1, 0, 0)); return finish(o, mat)
def loft(sections, mat):
    """sections: list of (z, [(x, y), ...]) rings in game space, closed at both ends"""
    bm = bmesh.new(); rings = []
    for z, pts in sections: rings.append([bm.verts.new(G(x, y, z)) for x, y in pts])
    n = len(rings[0])
    for a, b in zip(rings, rings[1:]):
        for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    bm.faces.new(list(reversed(rings[0]))); bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('loft'); bm.to_mesh(me); o = bpy.data.objects.new('loft', me); bpy.context.collection.objects.link(o)
    return finish(o, mat)
def ring(w, h, cy, n=8, flat=0.0):
    """an octagon-ish cross section: half width w, half height h, centre height cy"""
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n + math.pi / n
        out.append((w * math.cos(a), cy + h * math.sin(a) * (1 - flat if math.sin(a) < 0 else 1)))
    return out
# ---- the bobblehead: a cartoon vault-dweller on a round dash base (private fan tribute, no logos or text).
# Faces +z (toward the driver). Origin at the base centre. ~0.2 m tall. Two groups by material prefix:
# body roles plain, head roles 'H_' (the game splits them and hangs the head on a spring at the neck, NECK_Y).
NECK_Y = 0.100
def vloft(sections, mat):
    """sections: list of (y, [(x, z), ...]) rings stacked up the y axis, capped"""
    bm = bmesh.new(); rings = []
    for y, pts in sections: rings.append([bm.verts.new(G(x, y, z)) for x, z in pts])
    n = len(rings[0])
    for a, b in zip(rings, rings[1:]):
        for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    bm.faces.new(list(reversed(rings[0]))); bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('vl'); bm.to_mesh(me); o = bpy.data.objects.new('vl', me); bpy.context.collection.objects.link(o)
    return finish(o, mat)
def oval(w, d, n=10, front=1.0):
    return [(w * math.cos(2 * math.pi * i / n), d * math.sin(2 * math.pi * i / n) * (front if math.sin(2 * math.pi * i / n) > 0 else 1)) for i in range(n)]
def strip(top, bot, mat, off=0.0):
    """a quad strip between two point lists (same length), facing +z"""
    bm = bmesh.new(); T = [bm.verts.new(G(x, y, z + off)) for x, y, z in top]; B = [bm.verts.new(G(x, y, z + off)) for x, y, z in bot]
    for i in range(len(T) - 1): bm.faces.new((B[i], B[i + 1], T[i + 1], T[i]))
    me = bpy.data.meshes.new('st'); bm.to_mesh(me); o = bpy.data.objects.new('st', me); bpy.context.collection.objects.link(o)
    return finish(o, mat)
# base: navy puck with a yellow rim, like the real collectible stands
cyl(0.036, 0.014, 0, 0.007, 0, (0, 1, 0), 'BASE', 16)
cyl(0.031, 0.003, 0, 0.0155, 0, (0, 1, 0), 'YELLOW', 16)
cyl(0.026, 0.0015, 0, 0.0175, 0, (0, 1, 0), 'BASE', 16)
# boots and legs
for sx in (-1, 1):
    sphere(0.0095, sx * 0.0105, 0.0225, 0.004, 'BOOT', 1.0, 0.65, 1.45, 10, 6)
    cyl(0.0078, 0.03, sx * 0.0102, 0.039, 0, (0, 1, 0), 'BLUE', 8)
    cyl(0.0085, 0.004, sx * 0.0102, 0.027, 0, (0, 1, 0), 'BLUE_DK', 8)          # trouser cuff
# torso: a short barrel of jumpsuit
vloft([(0.050, oval(0.0205, 0.0145)), (0.060, oval(0.0215, 0.0155)), (0.078, oval(0.0205, 0.015)), (0.090, oval(0.0175, 0.0128)), (0.0955, oval(0.010, 0.008))], 'BLUE')
cyl(0.0218, 0.0045, 0, 0.0545, 0, (0, 1, 0), 'BOOT', 12)                          # belt
box(0.008, 0.0055, 0.003, 0, 0.0545, 0.0155, 'YELLOW')                             # buckle
box(0.0062, 0.032, 0.0022, 0, 0.0755, 0.0148, 'YELLOW', 0, (-6, 0, 0))             # front stripe (zip)
cyl(0.0105, 0.0045, 0, 0.0955, 0, (0, 1, 0), 'YELLOW', 10)                         # collar
for sx in (-1, 1): box(0.012, 0.0025, 0.004, sx * 0.0075, 0.0925, 0.0095, 'YELLOW', 0, (-25, 0, sx * -18))   # collar points
# hand on hip (our right, +x)
rod((0.0185, 0.087, 0), (0.031, 0.073, -0.002), 0.0058, 'BLUE', 8)
rod((0.031, 0.073, -0.002), (0.021, 0.061, 0.007), 0.0055, 'BLUE', 8)
sphere(0.0062, 0.031, 0.073, -0.002, 'BLUE')                                       # elbow
cyl(0.0062, 0.003, 0.0225, 0.0625, 0.006, (-0.6, -0.8, 0.5), 'YELLOW', 8)          # cuff
sphere(0.0056, 0.0195, 0.059, 0.0085, 'SKIN', 1, 1, 1, 8, 6)
# thumbs up (our left, -x): elbow out, fist up beside the head
sphere(0.0072, -0.019, 0.088, 0, 'BLUE')                                           # shoulder
rod((-0.019, 0.088, 0), (-0.037, 0.079, 0.006), 0.0058, 'BLUE', 8)
sphere(0.0062, -0.037, 0.079, 0.006, 'BLUE')
rod((-0.037, 0.079, 0.006), (-0.047, 0.095, 0.013), 0.0055, 'BLUE', 8)
cyl(0.0064, 0.0035, -0.0465, 0.0945, 0.0128, (-0.5, 0.85, 0.3), 'YELLOW', 8)
sphere(0.0088, -0.048, 0.1015, 0.0145, 'SKIN', 0.95, 1.0, 0.95, 10, 7)              # fist
for k in range(3): rod((-0.0430, 0.1055 - k * 0.0036, 0.0215), (-0.0525, 0.1055 - k * 0.0036, 0.0215), 0.0019, 'SKIN', 5)   # curled fingers
rod((-0.0482, 0.1075, 0.0165), (-0.0470, 0.1180, 0.0170), 0.0040, 'SKIN', 8)        # thumb, stubby and proud
sphere(0.0041, -0.0470, 0.1182, 0.0170, 'SKIN', 1, 1.1, 1, 8, 5)
# neck spring (body side, it stays put; the head bobs on top of it)
for k in range(4): torus(0.0056, 0.0013, 0, 0.0995 + k * 0.0028, 0, 'METAL', 10, 4)
# ---- head (H_ roles): big, round, grinning
HY = 0.150
def on_head(x, y, rx=0.044, ry=0.042, rz=0.0405):
    t = 1 - (x / rx) ** 2 - ((y - HY) / ry) ** 2
    return rz * math.sqrt(max(t, 0))
for o in [sphere(0.044, 0, HY, 0, 'H_SKIN', 1.0, 0.955, 0.92, 18, 12)]: pass
cyl(0.0040, 0.010, 0, 0.108, 0, (0, 1, 0), 'H_SKIN', 8)                            # neck stub inside the spring
for sx in (-1, 1):
    sphere(0.0095, sx * 0.0425, 0.147, -0.002, 'H_SKIN', 0.5, 1.0, 0.8, 10, 6)     # ears
    sphere(0.0045, sx * 0.0455, 0.147, 0.0005, 'H_SKIN_DK', 0.4, 0.9, 0.6, 6, 4)
# hair: a blond pompadour swept up and over to one side
sphere(0.0435, 0, 0.170, -0.006, 'H_HAIR', 1.03, 0.68, 0.98, 16, 9)
sphere(0.029, 0.004, 0.186, 0.014, 'H_HAIR', 1.25, 0.6, 1.05, 12, 7)
sphere(0.016, 0.012, 0.190, 0.034, 'H_HAIR', 1.55, 0.75, 0.95, 10, 6)              # the front curl
sphere(0.010, -0.010, 0.192, 0.040, 'H_HAIR', 1.3, 0.7, 0.9, 8, 5)
sphere(0.012, -0.040, 0.162, -0.002, 'H_HAIR', 0.45, 1.0, 0.9, 8, 5); sphere(0.012, 0.040, 0.162, -0.002, 'H_HAIR', 0.45, 1.0, 0.9, 8, 5)   # sideburns
# eyes, highlights, brows
for sx in (-1, 1):
    ex, ey = sx * 0.0145, 0.153
    sphere(0.0058, ex, ey, on_head(ex, ey) - 0.0004, 'H_BLACK', 0.72, 1.3, 0.5, 10, 6)
    sphere(0.0017, ex - 0.0012, ey + 0.0028, on_head(ex, ey) + 0.0024, 'H_WHITE', 1, 1, 0.6, 6, 4)
    bx, by = sx * 0.0150, 0.1645
    box(0.0105, 0.0022, 0.003, bx, by, on_head(bx, by) - 0.0002, 'H_BROW', 0, (-20, sx * 12, sx * -8))
sphere(0.0055, 0, 0.1445, on_head(0, 0.1445) + 0.002, 'H_SKIN', 1.1, 0.85, 0.9, 8, 5)   # nose
# the grin: teeth strip on top, open mouth below, following the face
N = 12; XW = 0.0215
xs = [-XW + 2 * XW * i / N for i in range(N + 1)]
def lip(x): return 0.1330 + 0.0035 * (x / XW) ** 2              # top lip, corners lifted
def chin(x): return 0.1330 - 0.0125 * (1 - (x / XW) ** 2) + 0.0035 * (x / XW) ** 2
def teeth(x): return lip(x) - 0.0045 * max(0.0, 1 - (x / XW) ** 2) ** 0.5
P = lambda x, y: (x, y, on_head(x, y) + 0.0006)
strip([P(x, lip(x)) for x in xs], [P(x, teeth(x)) for x in xs], 'H_WHITE')
strip([P(x, teeth(x)) for x in xs], [P(x, chin(x)) for x in xs], 'H_MOUTH')
for sx in (-1, 1):                                               # dimples at the corners
    a = (sx * XW, lip(sx * XW)); b = (sx * (XW + 0.004), lip(sx * XW) + 0.004)
    rod((a[0], a[1], on_head(*a) + 0.0006), (b[0], b[1], on_head(*b) + 0.0006), 0.0009, 'H_BLACK', 4)
# ---- join, apply, triangulate, export
bpy.ops.object.select_all(action='DESELECT')
for o in parts: o.select_set(True)
bpy.context.view_layer.objects.active = parts[0]
bpy.ops.object.convert(target='MESH')
bpy.ops.object.join()
o = bpy.context.object; o.name = 'bobble'
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
md = o.modifiers.new('t', 'TRIANGULATE'); bpy.ops.object.modifier_apply(modifier='t')
print('TRIS', len(o.data.polygons))
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', use_selection=True, export_apply=True, export_normals=False, export_texcoords=False, export_materials='EXPORT', export_yup=True)
if PREVIEW:
    scn = bpy.context.scene; scn.render.engine = 'BLENDER_WORKBENCH'; scn.display.shading.light = 'STUDIO'; scn.display.shading.color_type = 'MATERIAL'
    scn.display.shading.show_cavity = False; scn.render.resolution_x = 900; scn.render.resolution_y = 600; scn.render.film_transparent = False
    cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); scn.collection.objects.link(co); scn.camera = co
    co.location = (0.16, -0.36, 0.17); co.rotation_euler = (Vector((0, 0, 0.1)) - co.location).to_track_quat('-Z', 'Y').to_euler()
    cam.lens = 40; scn.render.filepath = PREVIEW; bpy.ops.render.render(write_still=True)
