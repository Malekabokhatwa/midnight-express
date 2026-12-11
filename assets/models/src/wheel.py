# Headless Blender build of the cockpit steering wheel (helpers shared with phone.py / moto.py). Run:
#   blender -b --factory-startup --python assets/models/src/wheel.py -- assets/models/wheel.glb [preview.png]
# Authored in game axes (x right, y up, z forward); G() maps them to Blender (x, -z, y) so the glTF
# exporter's Y-up conversion lands back on game axes. Colours are material names the game maps at load:
import bpy, bmesh, sys, math
from mathutils import Vector, Matrix
argv = sys.argv[sys.argv.index('--') + 1:]
OUT = argv[0]; PREVIEW = argv[1] if len(argv) > 1 else None
bpy.ops.wm.read_factory_settings(use_empty=True)
COLS = { 'RIM': (0.16, 0.13, 0.11), 'RIM_TOP': (0.30, 0.22, 0.15), 'STITCH': (0.45, 0.40, 0.34), 'SPOKE': (0.10, 0.10, 0.11), 'INSERT': (0.55, 0.56, 0.58),
  'HUB': (0.08, 0.08, 0.09), 'BADGE': (0.75, 0.62, 0.30), 'HORN': (0.20, 0.20, 0.22) }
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
# ---- an 80s three-spoke sports wheel, 37 cm across. Wheel plane x-y, the face toward the driver is +z, origin at the hub.
R = 0.185
# leather rim (judge 3: 17.5 mm tube, was 21.5): a torus with thicker grips at 9 and 3 o'clock and a lighter worn band at the top
bpy.ops.mesh.primitive_torus_add(major_segments=36, minor_segments=8, major_radius=R, minor_radius=0.0175, location=G(0, 0, 0)); o = bpy.context.object
orient(o, (0, 0, 1)); finish(o, 'RIM')
for a in (0.45, math.pi - 0.45):                                           # thumb grips where the spokes meet the rim
    for k in range(-2, 3):
        t = a + k * 0.09; sphere(0.0205, R * math.cos(t), R * math.sin(t), 0, 'RIM', 1, 1, 1, 8, 6)
bpy.ops.mesh.primitive_torus_add(major_segments=36, minor_segments=8, major_radius=R, minor_radius=0.0182, location=G(0, 0, 0)); o = bpy.context.object   # worn top: a lighter band of the same rim
orient(o, (0, 0, 1)); bm = bmesh.new(); bm.from_mesh(o.data)
bmesh.ops.delete(bm, geom=[f for f in bm.faces if not (abs(math.atan2(f.calc_center_median().z, f.calc_center_median().x) - math.pi / 2) < 0.22)], context='FACES'); bm.to_mesh(o.data); finish(o, 'RIM_TOP')
# spokes at 3, 9 and 6 o'clock: tapered black bars with a brushed insert
def spoke(ang, w0, w1):
    c, s = math.cos(ang), math.sin(ang); px, py = -s, c
    r0, r1 = 0.05, R - 0.012
    pts = [(r0, -w0), (r1, -w1), (r1, w1), (r0, w0)]
    for zz, mat, sc in ((0.0, 'SPOKE', 1.0), (0.006, 'INSERT', 0.4)):
        bm = bmesh.new(); top = []; bot = []
        for r, w in pts:
            x, y = c * r + px * w * sc, s * r + py * w * sc
            top.append(bm.verts.new(G(x, y, zz + 0.0045))); bot.append(bm.verts.new(G(x, y, zz - 0.0045 if mat == 'SPOKE' else zz + 0.004)))
        bm.faces.new(top); bm.faces.new(list(reversed(bot)))
        for i in range(4): bm.faces.new((bot[i], bot[(i + 1) % 4], top[(i + 1) % 4], top[i]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        me = bpy.data.meshes.new('sp'); bm.to_mesh(me); ob = bpy.data.objects.new('sp', me); bpy.context.collection.objects.link(ob); finish(ob, mat)
spoke(0.45, 0.019, 0.012); spoke(math.pi - 0.45, 0.019, 0.012); spoke(-math.pi / 2, 0.024, 0.016)   # judge 3: slimmer   # side spokes swept up, so they show in the bottom corners
# hub: a padded horn button with a round gold badge
cyl(0.066, 0.03, 0, 0, 0.004, (0, 0, 1), 'HUB', 12)
cyl(0.058, 0.012, 0, 0, 0.024, (0, 0, 1), 'HORN', 12, 0.05)
cyl(0.016, 0.004, 0, 0.004, 0.031, (0, 0, 1), 'BADGE', 10)
# ---- join, apply, triangulate, export
bpy.ops.object.select_all(action='DESELECT')
for o in parts: o.select_set(True)
bpy.context.view_layer.objects.active = parts[0]
bpy.ops.object.convert(target='MESH')
bpy.ops.object.join()
o = bpy.context.object; o.name = 'wheel'
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
md = o.modifiers.new('t', 'TRIANGULATE'); bpy.ops.object.modifier_apply(modifier='t')
print('TRIS', len(o.data.polygons))
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', use_selection=True, export_apply=True, export_normals=False, export_texcoords=False, export_materials='EXPORT', export_yup=True)
if PREVIEW:
    scn = bpy.context.scene; scn.render.engine = 'BLENDER_WORKBENCH'; scn.display.shading.light = 'STUDIO'; scn.display.shading.color_type = 'MATERIAL'
    scn.display.shading.show_cavity = False; scn.render.resolution_x = 900; scn.render.resolution_y = 600; scn.render.film_transparent = False
    cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); scn.collection.objects.link(co); scn.camera = co
    co.location = (0.12, -0.5, 0.18); co.rotation_euler = (Vector((0, 0, 0)) - co.location).to_track_quat('-Z', 'Y').to_euler()
    cam.lens = 40; scn.render.filepath = PREVIEW; bpy.ops.render.render(write_still=True)
