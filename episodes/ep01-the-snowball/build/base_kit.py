"""TEMPLATE: a 3D place rendered as depth layers for Remotion (tested: ep01 snowy street at dusk).

Copy this file, keep the helpers and the render section, and replace the part between
"SCENE BUILD: START" and "SCENE BUILD: END" with the new location (the street is the example).

Run headless:  blender -b --python street_layers.py -- <out_dir> [layer ...]
Layers (all from the same camera, transparent PNG):
  bg   distant hills and pines
  mid  street, the twin houses, lamppost, near pines
  fg   snowbanks and a pine right at the camera
Remotion stacks them, adds the sky, haze, snowfall and porch-light glows, and moves each
layer at its own speed so the camera push has real depth.
Writes <out_dir>/street_<layer>.png and <out_dir>/street_points.json (screen positions
of the porch lamps, for the 2D glows). Cycles on the CPU, to spare the laptop GPU.
"""
import bpy, sys, math, os, json, bmesh
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

argv = sys.argv[sys.argv.index("--") + 1:]
out_dir = argv[0]
layers = argv[1:] or ["bg", "mid", "fg"]
SCALE = float(os.environ.get("OVERSCAN", "1.15"))  # headroom for the push-in


def lin(c):
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)


def hexc(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = int(os.environ.get("SAMPLES", "64"))
scene.cycles.use_denoising = True
scene.render.resolution_x = int(1920 * SCALE)
scene.render.resolution_y = int(1080 * SCALE)
scene.render.resolution_percentage = int(os.environ.get("PCT", "100"))
scene.render.film_transparent = True
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGBA"
try:
    scene.view_settings.view_transform = "AgX"
except TypeError:
    pass

MATS = {}


def mat(name, color, rough=0.6, emit=0.0, sss=0.0, bump=0.0):
    if name in MATS:
        return MATS[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (*lin(color), 1)
    b.inputs["Roughness"].default_value = rough
    if emit:
        b.inputs["Emission Color"].default_value = (*lin(color), 1)
        b.inputs["Emission Strength"].default_value = emit
    if sss:
        b.inputs["Subsurface Weight"].default_value = sss
        b.inputs["Subsurface Radius"].default_value = (0.6, 0.8, 1.0)
        b.inputs["Subsurface Scale"].default_value = 0.1
    if bump:
        tex = nt.nodes.new("ShaderNodeTexNoise")
        tex.inputs["Scale"].default_value = 6.0
        tex.inputs["Detail"].default_value = 4.0
        bp = nt.nodes.new("ShaderNodeBump")
        bp.inputs["Strength"].default_value = bump
        nt.links.new(tex.outputs["Fac"], bp.inputs["Height"])
        nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    MATS[name] = m
    return m


SNOW = lambda: mat("Snow", (0.93, 0.95, 0.99), 0.7, sss=0.25, bump=0.25)
WALL = lambda: mat("Wall", hexc("#5f7891"), 0.75)
TRIM = lambda: mat("Trim", (0.92, 0.93, 0.94), 0.6)
DOOR = lambda: mat("Door", hexc("#1E2A38"), 0.45)
WINDOW = lambda: mat("Window", (1.0, 0.48, 0.16), 0.4, emit=2.6)
LAMP_OFF = lambda: mat("LampOff", (0.85, 0.82, 0.75), 0.3)
PINE = lambda: mat("Pine", hexc("#2c4a45"), 0.8)
TRUNK = lambda: mat("Trunk", hexc("#4a3a30"), 0.8)
POST = lambda: mat("Post", hexc("#1E2A38"), 0.4)
STREETLAMP = lambda: mat("StreetLamp", (1.0, 0.8, 0.55), 0.3, emit=6.0)
ROAD = lambda: mat("Road", (0.80, 0.84, 0.90), 0.75, bump=0.15)

COLL = {}


def coll(name):
    if name not in COLL:
        c = bpy.data.collections.new(name)
        scene.collection.children.link(c)
        COLL[name] = c
    return COLL[name]


def put(o, layer):
    for c in o.users_collection:
        c.objects.unlink(o)
    coll(layer).objects.link(o)
    return o


def smooth(o):
    for p in o.data.polygons:
        p.use_smooth = True


def bevel(o, w=0.05, seg=3):
    m = o.modifiers.new("Bevel", "BEVEL")
    m.width = w
    m.segments = seg
    m.limit_method = "ANGLE"
    return o


def box(layer, size, loc, material, bev=0.04):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.object
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2)
    bpy.ops.object.transform_apply(scale=True)
    if bev:
        bevel(o, bev)
    o.data.materials.append(material)
    return put(o, layer)


def prism(layer, w, d, h, loc, material, bev=0.04):
    """Gabled roof: triangle in X-Z, extruded along Y."""
    me = bpy.data.meshes.new("roof")
    bm = bmesh.new()
    pts = [(-w / 2, 0), (w / 2, 0), (0, h)]
    f = [bm.verts.new((x, -d / 2, z)) for x, z in pts]
    b = [bm.verts.new((x, d / 2, z)) for x, z in pts]
    bm.faces.new(f[::-1])
    bm.faces.new(b)
    for i in range(3):
        j = (i + 1) % 3
        bm.faces.new((f[i], f[j], b[j], b[i]))
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new("roof", me)
    scene.collection.objects.link(o)
    o.location = loc
    if bev:
        bevel(o, bev)
    o.data.materials.append(material)
    return put(o, layer)


def pine(layer, loc, h=6.0, snow=True):
    x, y, z = loc
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=h * 0.035, depth=h * 0.25, location=(x, y, z + h * 0.125))
    put(bpy.context.object, layer).data.materials.append(TRUNK())
    tiers = [(0.18, 0.42, 0.40), (0.42, 0.33, 0.34), (0.64, 0.24, 0.28)]
    for base, r, th in tiers:
        bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=h * r, radius2=0, depth=h * th,
                                        location=(x, y, z + h * base + h * th / 2))
        o = bpy.context.object
        smooth(o)
        o.data.materials.append(PINE())
        put(o, layer)
        if snow:  # a white cap on each tier
            bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=h * r * 0.55, radius2=0, depth=h * th * 0.5,
                                            location=(x, y, z + h * base + h * th * 0.76))
            s = bpy.context.object
            smooth(s)
            s.data.materials.append(SNOW())
            put(s, layer)


def mound(layer, loc, scale):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, location=loc)
    o = bpy.context.object
    o.scale = scale
    smooth(o)
    o.data.materials.append(SNOW())
    return put(o, layer)


LAMPS = []


def house(cx):
    """One of the twin houses, front facing -Y, centred on x=cx, front wall at y=0."""
    W, D, H = 6.2, 6.0, 3.4
    box("mid", (W, D, H), (cx, D / 2, H / 2), WALL(), 0.06)
    # roof + snow cap, with overhang
    prism("mid", W + 0.9, D + 0.8, 2.3, (cx, D / 2, H), DOOR(), 0.05)
    prism("mid", W + 0.7, D + 0.85, 1.95, (cx, D / 2, H + 0.42), SNOW(), 0.08)
    # door, frame, step
    box("mid", (1.35, 0.14, 2.45), (cx, -0.02, 1.27), TRIM(), 0.03)
    box("mid", (1.1, 0.12, 2.25), (cx, -0.07, 1.17), DOOR(), 0.03)
    box("mid", (1.9, 0.9, 0.3), (cx, -0.45, 0.15), TRIM(), 0.04)
    # windows with trim
    for dx in (-1.95, 1.95):
        box("mid", (1.3, 0.1, 1.25), (cx + dx, -0.01, 1.85), TRIM(), 0.03)
        box("mid", (1.1, 0.1, 1.05), (cx + dx, -0.04, 1.85), WINDOW(), 0.02)
        box("mid", (1.45, 0.3, 0.12), (cx + dx, -0.12, 1.18), SNOW(), 0.04)  # snow on the sill
    # porch lamp (off here: Remotion fades in the glow), on the right of the door
    lamp = Vector((cx + 0.95, -0.12, 2.15))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.13, location=lamp)
    o = bpy.context.object
    smooth(o)
    o.data.materials.append(LAMP_OFF())
    put(o, "mid")
    LAMPS.append({"lamp": lamp, "pool": Vector((cx + 0.2, -1.6, 0.0))})
    # chimney
    box("mid", (0.7, 0.7, 1.6), (cx + 1.7, D * 0.6, H + 1.5), WALL(), 0.04)
    box("mid", (0.85, 0.85, 0.22), (cx + 1.7, D * 0.6, H + 2.35), SNOW(), 0.06)


# ==================== SCENE BUILD: START (replace for a new location) ====================
# ---------- the world ----------
# ground: one big snowy plane for the street and lawns
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 10, 0))
g = bpy.context.object
g.scale = (90, 60, 1)
bpy.ops.object.transform_apply(scale=True)
bpy.ops.object.modifier_add(type="SUBSURF")
g.data.materials.append(SNOW())
put(g, "mid")
# a cleared, slightly darker road in front of the houses
box("mid", (90, 5.0, 0.04), (0, -5.0, 0.01), ROAD(), 0)

house(-4.1)
house(4.1)
# shared walk-up paths
for cx in (-4.1, 4.1):
    box("mid", (1.3, 2.4, 0.03), (cx, -1.9, 0.02), ROAD(), 0)

# streetlamp between the houses, by the road
bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.07, depth=4.2, location=(0, -2.7, 2.1))
put(bpy.context.object, "mid").data.materials.append(POST())
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.24, location=(0, -2.7, 4.3))
o = bpy.context.object
smooth(o)
o.data.materials.append(STREETLAMP())
put(o, "mid")
bpy.ops.object.light_add(type="POINT", location=(0, -2.9, 4.0))
sl = bpy.context.object
sl.data.energy = 220
sl.data.color = (1.0, 0.78, 0.55)
sl.data.shadow_soft_size = 0.4  # lights stay in the master collection so every layer is lit

# pines beside and behind the houses
for p, h in [((-10.5, 2.5, 0), 7.5), ((10.8, 3.5, 0), 8.0), ((0.0, 9.0, 0), 9.0), ((-7.5, 11, 0), 8.5), ((7.0, 12, 0), 9.5)]:
    pine("mid", p, h)

# a low snowy fence along the front yards, with gaps for the paths
for x0, x1 in [(-8.6, -5.0), (-3.2, 3.2), (5.0, 8.6)]:
    n = int(round((x1 - x0) / 0.9))
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        box("mid", (0.12, 0.12, 1.0), (x, -3.4, 0.5), TRIM(), 0.02)
        box("mid", (0.2, 0.2, 0.1), (x, -3.4, 1.03), SNOW(), 0.04)
    for z in (0.4, 0.8):
        box("mid", (x1 - x0 + 0.12, 0.06, 0.1), ((x0 + x1) / 2, -3.43, z), TRIM(), 0.01)
# tyre tracks in the road
for x in (-0.9, 0.9):
    box("mid", (90, 0.35, 0.02), (0, -5.6 + x * 0.6, 0.035), mat("Track", (0.62, 0.68, 0.78), 0.8), 0)
# a few soft drifts in the front snow
for x, y, s in [(-9.5, -8.5, (2.4, 1.2, 0.35)), (8.0, -10.5, (3.0, 1.4, 0.4)), (-1.5, -12.5, (2.0, 1.0, 0.25))]:
    mound("mid", (x, y, -0.1), s)

# background: soft hills and a far treeline
for x, y, sx, sz in [(-30, 70, 40, 8), (10, 80, 50, 11), (45, 72, 35, 7)]:
    mound("bg", (x, y, -2), (sx, 10, sz))
for i in range(26):
    x = -60 + i * 4.8 + (i * 37 % 7) * 0.6
    y = 55 + (i * 53 % 9)
    pine("bg", (x, y, 0), 7 + (i * 29 % 5))

# foreground: snowbanks at the frame edges and one close pine at the right
mound("fg", (-4.6, -17.0, -0.55), (2.6, 1.3, 0.85))
mound("fg", (3.6, -17.6, -0.7), (2.2, 1.2, 0.9))
pine("fg", (6.2, -15.2, 0), 6.5)

# ==================== SCENE BUILD: END ====================

# ---------- camera ----------
target = Vector((0, 2.0, 2.9))
cam_loc = Vector((0, -24.0, 1.8))
bpy.ops.object.camera_add(location=cam_loc)
cam = bpy.context.object
cam.data.lens = 32
cam.rotation_euler = (target - cam_loc).to_track_quat("-Z", "Y").to_euler()
scene.camera = cam

# ---------- dusk light ----------
bpy.ops.object.light_add(type="SUN", location=(0, 0, 20))
sun = bpy.context.object
sun.data.energy = 0.45
sun.data.color = (0.62, 0.74, 1.0)
sun.data.angle = math.radians(8)
sun.rotation_euler = (math.radians(62), 0, math.radians(-35))
for cx in (-4.1, 4.1):  # warm spill from the windows onto the snow
    bpy.ops.object.light_add(type="AREA", location=(cx, -1.6, 1.6))
    a = bpy.context.object
    a.data.size = 3.2
    a.data.energy = 70
    a.data.color = (1.0, 0.72, 0.45)
    a.rotation_euler = (math.radians(70), 0, 0)
world = bpy.data.worlds.new("World")
scene.world = world
world.use_nodes = True
bgn = next(n for n in world.node_tree.nodes if n.type == "BACKGROUND")
bgn.inputs["Color"].default_value = (*lin((0.34, 0.44, 0.66)), 1)
bgn.inputs["Strength"].default_value = 0.38

# ---------- screen positions for the Remotion glows ----------
pts = []
for L in LAMPS:
    p = world_to_camera_view(scene, cam, L["lamp"])
    q = world_to_camera_view(scene, cam, L["pool"])
    pts.append({"lamp": [p.x, 1 - p.y], "pool": [q.x, 1 - q.y]})
with open(os.path.join(out_dir, "street_points.json"), "w") as f:
    json.dump(pts, f)

# ---------- render each layer ----------
for layer in layers:
    for name, c in COLL.items():
        c.hide_render = name != layer
    scene.render.filepath = os.path.join(out_dir, f"street_{layer}.png")
    bpy.ops.render.render(write_still=True)
    print("WROTE", scene.render.filepath)
