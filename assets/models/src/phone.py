# Headless Blender build of the service-area phone booth (helpers shared with moto.py). Run:
#   blender -b --factory-startup --python assets/models/src/phone.py -- assets/models/phone.glb [preview.png]
# Authored in game axes (x right, y up, z forward); G() maps them to Blender (x, -z, y) so the glTF
# exporter's Y-up conversion lands back on game axes. Colours are material names the game maps at load:
import bpy, bmesh, sys, math
from mathutils import Vector, Matrix
argv = sys.argv[sys.argv.index('--') + 1:]
OUT = argv[0]; PREVIEW = argv[1] if len(argv) > 1 else None
bpy.ops.wm.read_factory_settings(use_empty=True)
COLS = { 'FRAME': (0.12, 0.36, 0.22), 'FRAME_DK': (0.06, 0.2, 0.12), 'BASE': (0.35, 0.34, 0.32), 'ROOF': (0.05, 0.14, 0.09),
  'GLASS': (0.10, 0.14, 0.13), 'SIGN': (0.85, 1.0, 0.9), 'LIGHT': (1.0, 0.97, 0.85), 'PHONE': (0.2, 0.55, 0.3), 'HANDSET': (0.12, 0.35, 0.18),
  'METAL': (0.4, 0.41, 0.43), 'BLACK': (0.03, 0.03, 0.035), 'BOOK': (0.6, 0.5, 0.2), 'SCREEN': (0.4, 0.8, 0.5) }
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
# A Japanese public phone booth: green frame, glass all round, a lit roof sign, the phone on a shelf inside.
# Origin on the ground at the centre; the door faces +z. 1.0 x 1.0 x 2.4 m.
W, D, H = 0.96, 0.96, 2.3
box(1.06, 0.12, 1.06, 0, 0.06, 0, 'BASE', 0.01)                                  # plinth
for sx in (-1, 1):
    for sz in (-1, 1): box(0.07, H, 0.07, sx * W / 2, 0.12 + H / 2, sz * D / 2, 'FRAME', 0.008)   # corner posts
for y in (0.16, 0.95, 2.36):                                                       # rails: kick plate, waist, top
    for sz in (-1, 1): box(W, 0.05, 0.05, 0, y, sz * D / 2, 'FRAME', 0.005)
    for sx in (-1, 1): box(0.05, 0.05, D, sx * W / 2, y, 0, 'FRAME', 0.005)
for sz in (-1, 1): box(W - 0.06, 0.16, 0.02, 0, 0.26, sz * D / 2, 'FRAME_DK')     # kick plates
for sx in (-1, 1): box(0.02, 0.16, D - 0.06, sx * W / 2, 0.26, 0, 'FRAME_DK')
# glass panes (the game draws GLASS faintly lit, see-through)
for sz in (-1, 1): box(W - 0.07, 2.0, 0.01, 0, 1.35, sz * D / 2, 'GLASS')
for sx in (-1, 1): box(0.01, 2.0, D - 0.07, sx * W / 2, 1.35, 0, 'GLASS')
# door: a mullion splitting the front, handle
box(0.04, 2.0, 0.04, 0.18, 1.35, D / 2 + 0.005, 'FRAME')
box(0.03, 0.32, 0.05, 0.12, 1.1, D / 2 + 0.04, 'METAL', 0.01)
# roof: overhanging cap and a lit sign band on all four sides
box(1.14, 0.08, 1.14, 0, 2.48, 0, 'ROOF', 0.02)
box(1.0, 0.2, 1.0, 0, 2.34, 0, 'FRAME_DK')
for sz in (-1, 1): box(0.8, 0.14, 0.012, 0, 2.34, sz * 0.507, 'SIGN')
for sx in (-1, 1): box(0.012, 0.14, 0.8, sx * 0.507, 2.34, 0, 'SIGN')
box(0.3, 0.03, 0.3, 0, 2.22, 0, 'LIGHT')                                          # ceiling light
# inside: shelf, phone, cord, handset, phone book
box(0.62, 0.03, 0.3, 0, 0.98, -0.32, 'METAL', 0.005)
box(0.26, 0.36, 0.2, 0, 1.3, -0.36, 'PHONE', 0.02)                                # the phone
box(0.12, 0.05, 0.012, 0.04, 1.4, -0.255, 'SCREEN')
for r in range(4):
    for c in range(3): box(0.025, 0.02, 0.01, -0.05 + c * 0.035, 1.3 - r * 0.03, -0.258, 'BLACK')   # keypad
box(0.05, 0.22, 0.06, -0.1, 1.36, -0.24, 'HANDSET', 0.015)                        # handset on its hook
sphere(0.035, -0.1, 1.48, -0.23, 'HANDSET', 1, 0.8, 1.2, 8, 5); sphere(0.035, -0.1, 1.24, -0.23, 'HANDSET', 1, 0.8, 1.2, 8, 5)
rod((-0.1, 1.24, -0.22), (-0.06, 1.1, -0.27), 0.008, 'BLACK', 5)                    # cord
box(0.24, 0.05, 0.3, 0.2, 1.03, -0.33, 'BOOK')                                    # phone book
# ---- join, apply, triangulate, export
bpy.ops.object.select_all(action='DESELECT')
for o in parts: o.select_set(True)
bpy.context.view_layer.objects.active = parts[0]
bpy.ops.object.convert(target='MESH')
bpy.ops.object.join()
o = bpy.context.object; o.name = 'phone'
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
md = o.modifiers.new('t', 'TRIANGULATE'); bpy.ops.object.modifier_apply(modifier='t')
print('TRIS', len(o.data.polygons))
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', use_selection=True, export_apply=True, export_normals=False, export_texcoords=False, export_materials='EXPORT', export_yup=True)
if PREVIEW:
    scn = bpy.context.scene; scn.render.engine = 'BLENDER_WORKBENCH'; scn.display.shading.light = 'STUDIO'; scn.display.shading.color_type = 'MATERIAL'
    scn.display.shading.show_cavity = False; scn.render.resolution_x = 900; scn.render.resolution_y = 600; scn.render.film_transparent = False
    cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); scn.collection.objects.link(co); scn.camera = co
    co.location = (2.4, -3.0, 2.0); co.rotation_euler = (Vector((0, 0, 1.2)) - co.location).to_track_quat('-Z', 'Y').to_euler()
    cam.lens = 40; scn.render.filepath = PREVIEW; bpy.ops.render.render(write_still=True)
