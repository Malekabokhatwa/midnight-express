# Headless Blender build of the traffic motorcycle + rider. Run:
#   blender -b --factory-startup --python assets/models/src/moto.py -- assets/models/moto.glb [preview.png]
# Authored in game axes (x right, y up, z forward); G() maps them to Blender (x, -z, y) so the glTF
# exporter's Y-up conversion lands back on game axes. Colours are material names the game maps at load:
# PAINT/PAINT_DK follow the bike's paint, JACKET is randomised, LAMP_HEAD/LAMP_TAIL become lamp meshes.
import bpy, bmesh, sys, math
from mathutils import Vector, Matrix
argv = sys.argv[sys.argv.index('--') + 1:]
OUT = argv[0]; PREVIEW = argv[1] if len(argv) > 1 else None
bpy.ops.wm.read_factory_settings(use_empty=True)
COLS = { 'PAINT': (0.8, 0.1, 0.08), 'PAINT_DK': (0.45, 0.05, 0.04), 'BLACK': (0.03, 0.03, 0.035), 'RUBBER': (0.018, 0.018, 0.02),
  'CHROME': (0.62, 0.64, 0.68), 'METAL': (0.28, 0.29, 0.31), 'ENGINE': (0.16, 0.16, 0.17), 'SEAT': (0.05, 0.045, 0.045),
  'JACKET': (0.12, 0.14, 0.18), 'JEANS': (0.07, 0.09, 0.15), 'GLOVE': (0.04, 0.035, 0.03), 'BOOT': (0.05, 0.04, 0.035),
  'HELMET': (0.85, 0.85, 0.82), 'VISOR': (0.02, 0.025, 0.04), 'LAMP_HEAD': (1.0, 0.95, 0.85), 'LAMP_TAIL': (1.0, 0.12, 0.08), 'PLATE': (0.85, 0.85, 0.75) }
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

R = 0.31; ZF, ZR = 0.7, -0.68
# ---- wheels: tyre, rim, five spokes, hub, front disc
for zc, wide in ((ZF, 0.055), (ZR, 0.07)):
    torus(R - wide, wide, 0, R, zc, 'RUBBER', 16, 6)
    torus(R - wide * 2 - 0.012, 0.014, 0, R, zc, 'METAL', 16, 4)
    for k in range(5):
        a = 2 * math.pi * k / 5
        rod((0, R + 0.05 * math.sin(a), zc + 0.05 * math.cos(a)), (0, R + (R - 0.13) * math.sin(a), zc + (R - 0.13) * math.cos(a)), 0.012, 'METAL', 4)
    cyl(0.055, 0.14, 0, R, zc, (1, 0, 0), 'CHROME', 8)
cyl(0.17, 0.012, 0.07, R, ZF, (1, 0, 0), 'CHROME', 12)
# ---- front end: forks raked back ~25 deg, triple clamp, headlight, bars, mirrors, fender
rake = Vector((0, math.cos(math.radians(25)), -math.sin(math.radians(25))))
top = Vector((0, R, ZF)) + rake * 0.74
for sx in (-0.085, 0.085):
    rod((sx, R, ZF), (sx, top.y - 0.05, top.z + 0.02), 0.024, 'CHROME', 6)
    rod((sx, R + 0.16, ZF - 0.07), (sx, top.y - 0.05, top.z + 0.02), 0.032, 'METAL', 6)
box(0.26, 0.04, 0.09, 0, top.y - 0.02, top.z, 'METAL', 0.01)
cyl(0.085, 0.09, 0, top.y - 0.12, top.z + 0.12, (0, 0, 1), 'CHROME', 12)
cyl(0.068, 0.012, 0, top.y - 0.12, top.z + 0.168, (0, 0, 1), 'LAMP_HEAD', 12)
for sx in (-1, 1):
    rod((0, top.y + 0.04, top.z - 0.02), (sx * 0.2, top.y + 0.07, top.z - 0.06), 0.013, 'CHROME', 6)
    rod((sx * 0.2, top.y + 0.07, top.z - 0.06), (sx * 0.34, top.y + 0.06, top.z - 0.1), 0.017, 'RUBBER', 6)
    rod((sx * 0.19, top.y + 0.07, top.z - 0.05), (sx * 0.23, top.y + 0.27, top.z - 0.02), 0.007, 'BLACK', 4)
    box(0.09, 0.055, 0.015, sx * 0.25, top.y + 0.29, top.z - 0.02, 'BLACK', 0.006)
    cyl(0.018, 0.02, sx * 0.13, top.y - 0.12, top.z + 0.06, (0, 0, 1), 'LAMP_HEAD', 6)    # indicators
def arc_fender(zc, rr, a0, a1, w, mat, n=6):
    # a thin curved guard following the wheel: rings swept round the axle from angle a0 to a1 (0 = straight up, + = forward)
    bm = bmesh.new(); rings = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n); cy, cz = R + rr * math.cos(a), zc + rr * math.sin(a); ny, nz = math.cos(a), math.sin(a)
        pts = [(-w, 0), (w, 0), (w * 0.8, 0.025), (-w * 0.8, 0.025)]
        rings.append([bm.verts.new(G(x, cy + ny * o, cz + nz * o)) for x, o in pts])
    for A, B in zip(rings, rings[1:]):
        for k in range(4): bm.faces.new((A[k], A[(k + 1) % 4], B[(k + 1) % 4], B[k]))
    bm.faces.new(list(reversed(rings[0]))); bm.faces.new(rings[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('f'); bm.to_mesh(me); o = bpy.data.objects.new('f', me); bpy.context.collection.objects.link(o); return finish(o, mat)
arc_fender(ZF, R + 0.05, -45, 58, 0.075, 'PAINT')
# ---- frame, tank, side covers, seat, tail cowl
loft([(0.44, ring(0.1, 0.06, 0.99, 8, 0.4)), (0.34, ring(0.16, 0.12, 1.0, 8, 0.5)), (0.18, ring(0.19, 0.14, 1.0, 8, 0.5)), (0.0, ring(0.18, 0.12, 0.97, 8, 0.5)), (-0.12, ring(0.12, 0.07, 0.93, 8, 0.6))], 'PAINT')
box(0.03, 0.05, 0.3, -0.182, 1.0, 0.18, 'PAINT_DK'); box(0.03, 0.05, 0.3, 0.182, 1.0, 0.18, 'PAINT_DK')   # tank stripes
cyl(0.035, 0.02, 0, 1.135, 0.24, (0, 1, 0), 'CHROME', 8)                                                       # filler cap
for sx in (-1, 1): rod((sx * 0.07, 0.95, 0.46), (sx * 0.08, 0.58, -0.18), 0.02, 'BLACK', 6)                   # frame rails
loft([(-0.08, ring(0.14, 0.05, 0.9, 8, 0.3)), (-0.42, ring(0.13, 0.05, 0.93, 8, 0.3)), (-0.6, ring(0.09, 0.04, 0.95, 8, 0.3))], 'SEAT')
loft([(-0.14, ring(0.13, 0.1, 0.78, 6)), (-0.5, ring(0.12, 0.07, 0.86, 6)), (-0.84, ring(0.07, 0.04, 0.9, 6))], 'PAINT')
box(0.17, 0.05, 0.03, 0, 0.88, -0.86, 'LAMP_TAIL', 0.008)
rod((0, 0.82, -0.76), (0, 0.6, -0.9), 0.01, 'BLACK', 4); box(0.2, 0.13, 0.01, 0, 0.6, -0.91, 'PLATE')
arc_fender(ZR, R + 0.05, -95, 10, 0.08, 'BLACK')   # rear hugger
# ---- engine, exhaust, swingarm, shocks, pegs, stand
box(0.32, 0.26, 0.36, 0, 0.5, 0.08, 'ENGINE', 0.02)
for k in range(4): box(0.36, 0.018, 0.3, 0, 0.66 + k * 0.035, 0.12, 'METAL')                                 # cylinder fins
box(0.3, 0.06, 0.26, 0, 0.81, 0.12, 'ENGINE', 0.015)
cyl(0.09, 0.08, -0.18, 0.46, 0.02, (1, 0, 0), 'METAL', 10)                                                   # clutch cover
for sx in (-0.09, -0.03, 0.03, 0.09):
    rod((sx, 0.66, 0.26), (sx, 0.42, 0.32), 0.018, 'CHROME', 5); rod((sx, 0.42, 0.32), (sx * 0.6 + 0.09, 0.27, 0.1), 0.018, 'CHROME', 5)
rod((0.12, 0.27, 0.1), (0.17, 0.3, -0.36), 0.03, 'CHROME', 8)
cyl(0.065, 0.46, 0.18, 0.36, -0.58, (0, 0.25, -1), 'CHROME', 10, 0.055)                                       # muffler
cyl(0.05, 0.012, 0.18, 0.42, -0.81, (0, 0.25, -1), 'BLACK', 10)
for sx in (-0.1, 0.1):
    rod((sx, 0.42, -0.08), (sx, R, ZR), 0.025, 'BLACK', 6)                                                    # swingarm
    rod((sx * 1.05, R + 0.06, ZR + 0.1), (sx * 0.9, 0.86, -0.46), 0.03, 'CHROME', 6)                          # shocks
    rod((sx * 1.05, R + 0.15, ZR + 0.18), (sx * 0.92, 0.66, -0.42), 0.05, 'PAINT_DK', 6)
    rod((sx * 1.3, 0.36, -0.1), (sx * 2.3, 0.36, -0.1), 0.014, 'BLACK', 4)                                     # pegs
rod((-0.12, 0.32, -0.12), (-0.24, 0.03, -0.18), 0.012, 'BLACK', 4)                                           # side stand (up)
# ---- rider: helmet, torso leaning in, arms to the bars, legs to the pegs
hz = 0.18
sphere(0.15, 0, 1.6, hz, 'HELMET', 1, 1.02, 1.12, 10, 7)
box(0.2, 0.07, 0.03, 0, 1.6, hz + 0.155, 'VISOR', 0.01, rot=(-12, 0, 0))
loft([(-0.32, ring(0.17, 0.1, 1.04, 8)), (-0.2, ring(0.19, 0.12, 1.2, 8)), (-0.04, ring(0.21, 0.12, 1.36, 8)), (0.08, ring(0.16, 0.09, 1.46, 8))], 'JACKET')
sphere(0.075, 0, 1.47, 0.12, 'JACKET', 1, 0.8, 1, 8, 5)                                                       # collar/neck
hand = lambda sx: (sx * 0.31, top.y + 0.07, top.z - 0.1)
for sx in (-1, 1):
    sh = (sx * 0.19, 1.4, 0.03); el = (sx * 0.27, 1.17, 0.2)
    rod(sh, el, 0.055, 'JACKET', 6); rod(el, hand(sx), 0.045, 'JACKET', 6)
    sphere(0.06, sx * 0.19, 1.4, 0.03, 'JACKET', 1, 1, 1, 8, 5)
    sphere(0.045, *hand(sx), 'GLOVE', 1.2, 1, 1, 6, 4)
    hip = (sx * 0.12, 1.0, -0.2); knee = (sx * 0.2, 0.86, 0.22); ank = (sx * 0.2, 0.38, -0.06)
    rod(hip, knee, 0.075, 'JEANS', 7); rod(knee, ank, 0.06, 'JEANS', 7)
    sphere(0.07, *knee, 'JEANS', 1, 1, 1, 7, 5)
    box(0.1, 0.12, 0.24, sx * 0.2, 0.36, -0.02, 'BOOT', 0.02)
# ---- join, apply, triangulate, export
bpy.ops.object.select_all(action='DESELECT')
for o in parts: o.select_set(True)
bpy.context.view_layer.objects.active = parts[0]
bpy.ops.object.convert(target='MESH')
bpy.ops.object.join()
o = bpy.context.object; o.name = 'moto'
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
md = o.modifiers.new('t', 'TRIANGULATE'); bpy.ops.object.modifier_apply(modifier='t')
print('TRIS', len(o.data.polygons))
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', use_selection=True, export_apply=True, export_normals=False, export_texcoords=False, export_materials='EXPORT', export_yup=True)
if PREVIEW:
    scn = bpy.context.scene; scn.render.engine = 'BLENDER_WORKBENCH'; scn.display.shading.light = 'STUDIO'; scn.display.shading.color_type = 'MATERIAL'
    scn.display.shading.show_cavity = False; scn.render.resolution_x = 900; scn.render.resolution_y = 600; scn.render.film_transparent = False
    cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); scn.collection.objects.link(co); scn.camera = co
    co.location = (2.6, -2.2, 1.6); co.rotation_euler = (Vector((0, 0, 0.75)) - co.location).to_track_quat('-Z', 'Y').to_euler()
    cam.lens = 40; scn.render.filepath = PREVIEW; bpy.ops.render.render(write_still=True)
