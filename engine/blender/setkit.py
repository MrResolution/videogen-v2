"""The shared 3D set kit: materials, props, houses, rooms, light and camera, taken unchanged from episodes 1 and 2.

Use it from an episode's sets.py (see episodes/_template/sets.py):
    from setkit import *
    SCENES = {"porch": ["bg", "mid", "fg"]}
    if SCENE == "porch": ...build with box(), brick(), pine()..., then sun(), world(), camera(), stand()
    render(SCENES)
engine/render_sets.sh runs it. Env: SAMPLES (24), PCT (100), OVERSCAN (1.15), NORENDER=1 for the points only.
Every object goes in a depth layer (bg, mid, fg or your own name). Call camera() before screen(), stand() or rect().
"""
import bpy, sys, math, os, json, bmesh, random
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

argv = sys.argv[sys.argv.index("--") + 1:]
out_dir, SCENE, LAYERS = argv[0], argv[1], argv[2:]
os.makedirs(out_dir, exist_ok=True)
POINTS = {}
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


CYAN, CORAL = hexc("#05BFF6"), hexc("#E8735A")


def emit_mat(name, color, strength):
    return mat(name, color, 0.4, emit=strength)


# ---------------- characters: one toy-like kit for every age ----------------
def sphere(layer, loc, scale, material, segs=48):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=segs, ring_count=segs // 2, location=loc)
    o = bpy.context.object
    o.scale = scale
    smooth(o)
    o.data.materials.append(material)
    return put(o, layer)


def limb(layer, a, b, r, material):
    a, b = Vector(a), Vector(b)
    d = b - a
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=r, depth=d.length, location=(a + b) / 2)
    o = bpy.context.object
    o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    bevel(o, r * 0.6, 4)
    smooth(o)
    o.data.materials.append(material)
    put(o, layer)
    sphere(layer, b, (r, r, r), material, 24)  # rounded hand/foot end
    return o


def person(layer, x, y, h, scarf, coat, hat=True, hair=None, reach=False, face=0.0):
    """A figure standing at (x, y), h metres tall, facing -Y (the camera), turned by `face` radians."""
    S = h / 1.75
    skin = mat("Skin", (0.86, 0.68, 0.56), 0.6)
    pants = mat("Pants", hexc("#2a3442"), 0.7)
    boot = mat("Boot", hexc("#3a2e28"), 0.6)
    eye = mat("Eye", (0.04, 0.05, 0.06), 0.3)
    scarf_m = mat("Scarf" + str(scarf), scarf, 0.75)
    coat_m = mat("Coat" + str(coat), coat, 0.7)
    cx, cy = x, y
    for side in (-1, 1):
        limb(layer, (cx + side * 0.1 * S, cy, 0.08 * S), (cx + side * 0.1 * S, cy, 0.78 * S), 0.075 * S, pants)
        sphere(layer, (cx + side * 0.1 * S, cy - 0.04 * S, 0.06 * S), (0.09 * S, 0.13 * S, 0.06 * S), boot, 24)
    sphere(layer, (cx, cy, 1.1 * S), (0.27 * S, 0.2 * S, 0.42 * S), coat_m)  # coat body
    for side in (-1, 1):
        if reach and side == 1:
            limb(layer, (cx + 0.24 * S, cy, 1.32 * S), (cx + 0.36 * S, cy - 0.42 * S, 0.9 * S), 0.06 * S, coat_m)
        else:
            limb(layer, (cx + side * 0.25 * S, cy, 1.32 * S), (cx + side * 0.36 * S, cy, 0.9 * S), 0.06 * S, coat_m)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.13 * S, minor_radius=0.055 * S, location=(cx, cy, 1.5 * S))
    sc = bpy.context.object
    smooth(sc)
    sc.data.materials.append(scarf_m)
    put(sc, layer)
    box(layer, (0.1 * S, 0.05 * S, 0.32 * S), (cx + 0.07 * S, cy - 0.16 * S, 1.33 * S), scarf_m, 0.02 * S)  # scarf tail
    hz = 1.68 * S
    sphere(layer, (cx, cy, hz), (0.15 * S, 0.15 * S, 0.16 * S), skin)
    for side in (-1, 1):
        sphere(layer, (cx + side * 0.055 * S, cy - 0.142 * S, hz + 0.01 * S), (0.018 * S,) * 3, eye, 16)
    if hat:
        sphere(layer, (cx, cy, hz + 0.06 * S), (0.16 * S, 0.16 * S, 0.12 * S), scarf_m)
        sphere(layer, (cx, cy, hz + 0.2 * S), (0.05 * S,) * 3, mat("Pom", (0.95, 0.95, 0.95), 0.9), 16)
    if hair:
        hair_m = mat("Hair", hair, 0.8)
        sphere(layer, (cx, cy + 0.03 * S, hz + 0.04 * S), (0.16 * S, 0.16 * S, 0.14 * S), hair_m)
        sphere(layer, (cx, cy + 0.1 * S, hz + 0.16 * S), (0.07 * S,) * 3, hair_m, 24)  # bun
    return Vector((cx, cy, 1.0 * S))


def snowman(layer, x, y):
    sphere(layer, (x, y, 0.45), (0.55, 0.55, 0.5), SNOW())
    sphere(layer, (x, y, 1.12), (0.38, 0.38, 0.36), SNOW())
    sphere(layer, (x, y, 1.6), (0.26, 0.26, 0.26), SNOW())
    bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.045, radius2=0.0, depth=0.22, location=(x, y - 0.33, 1.6))
    c = bpy.context.object
    c.rotation_euler = (math.radians(90), 0, 0)
    c.data.materials.append(mat("Carrot", hexc("#e07a2e"), 0.5))
    put(c, layer)
    for side in (-1, 1):
        sphere(layer, (x + side * 0.09, y - 0.23, 1.68), (0.03,) * 3, mat("Eye", (0.04, 0.05, 0.06), 0.3), 16)
        limb(layer, (x + side * 0.35, y, 1.2), (x + side * 0.8, y, 1.5), 0.025, TRUNK())


# ---------------- lighting recipes ----------------
def world(color, strength):
    w = bpy.data.worlds.new("World")
    scene.world = w
    w.use_nodes = True
    b = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND")
    b.inputs["Color"].default_value = (*lin(color), 1)
    b.inputs["Strength"].default_value = strength


def sun(energy, color, elev, azim, angle=8):
    bpy.ops.object.light_add(type="SUN", location=(0, 0, 20))
    s = bpy.context.object
    s.data.energy = energy
    s.data.color = color
    s.data.angle = math.radians(angle)
    s.rotation_euler = (math.radians(90 - elev), 0, math.radians(azim))


def window_spill(xs, energy):
    for cx in xs:
        bpy.ops.object.light_add(type="AREA", location=(cx, -1.6, 1.6))
        a = bpy.context.object
        a.data.size = 3.2
        a.data.energy = energy
        a.data.color = (1.0, 0.72, 0.45)
        a.rotation_euler = (math.radians(70), 0, 0)


def camera(loc, target, lens):
    global cam
    bpy.ops.object.camera_add(location=loc)
    cam = bpy.context.object
    cam.data.lens = lens
    cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    scene.camera = cam


def stand(name, x, y, h):
    """Where a 2D cut-out character should stand: screen position of the feet and of the top of the head."""
    POINTS.setdefault("stand", {})[name] = {"feet": screen((x, y, 0.0)), "head": screen((x, y, h))}


def screen(v):
    p = world_to_camera_view(scene, cam, Vector(v))
    return [round(p.x, 4), round(1 - p.y, 4)]


# ---------------- the street (shared by dusk and morning) ----------------
def street(time, cam_loc=(0, -24.0, 1.8), cam_target=(0, 2.0, 2.9), lens=32):
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 10, 0))
    g = bpy.context.object
    g.scale = (90, 60, 1)
    bpy.ops.object.transform_apply(scale=True)
    bpy.ops.object.modifier_add(type="SUBSURF")
    g.data.materials.append(SNOW())
    put(g, "mid")
    box("mid", (90, 5.0, 0.04), (0, -5.0, 0.01), ROAD(), 0)
    house(-4.1)
    house(4.1)
    for cx in (-4.1, 4.1):
        box("mid", (1.3, 2.4, 0.03), (cx, -1.9, 0.02), ROAD(), 0)
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.07, depth=4.2, location=(0, -2.7, 2.1))
    put(bpy.context.object, "mid").data.materials.append(POST())
    lamp_m = STREETLAMP() if time == "dusk" else mat("LampDay", (0.95, 0.93, 0.88), 0.3)
    sphere("mid", (0, -2.7, 4.3), (0.24,) * 3, lamp_m)
    if time == "dusk":
        bpy.ops.object.light_add(type="POINT", location=(0, -2.9, 4.0))
        sl = bpy.context.object
        sl.data.energy = 220
        sl.data.color = (1.0, 0.78, 0.55)
        sl.data.shadow_soft_size = 0.4
    for p, h in [((-10.5, 2.5, 0), 7.5), ((10.8, 3.5, 0), 8.0), ((0.0, 9.0, 0), 9.0), ((-7.5, 11, 0), 8.5), ((7.0, 12, 0), 9.5)]:
        pine("mid", p, h)
    for x0, x1 in [(-8.6, -5.0), (-3.2, 3.2), (5.0, 8.6)]:
        n = int(round((x1 - x0) / 0.9))
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n
            box("mid", (0.12, 0.12, 1.0), (x, -3.4, 0.5), TRIM(), 0.02)
            box("mid", (0.2, 0.2, 0.1), (x, -3.4, 1.03), SNOW(), 0.04)
        for z in (0.4, 0.8):
            box("mid", (x1 - x0 + 0.12, 0.06, 0.1), ((x0 + x1) / 2, -3.43, z), TRIM(), 0.01)
    for x in (-0.9, 0.9):
        box("mid", (90, 0.35, 0.02), (0, -5.6 + x * 0.6, 0.035), mat("Track", (0.62, 0.68, 0.78), 0.8), 0)
    for x, y, s in [(-9.5, -8.5, (2.4, 1.2, 0.35)), (8.0, -10.5, (3.0, 1.4, 0.4)), (-1.5, -12.5, (2.0, 1.0, 0.25))]:
        mound("mid", (x, y, -0.1), s)
    for x, y, sx, sz in [(-30, 70, 40, 8), (10, 80, 50, 11), (45, 72, 35, 7)]:
        mound("bg", (x, y, -2), (sx, 10, sz))
    for i in range(26):
        pine("bg", (-60 + i * 4.8 + (i * 37 % 7) * 0.6, 55 + (i * 53 % 9), 0), 7 + (i * 29 % 5))
    mound("fg", (-4.6, -17.0, -0.55), (2.6, 1.3, 0.85))
    mound("fg", (3.6, -17.6, -0.7), (2.2, 1.2, 0.9))
    pine("fg", (6.2, -15.2, 0), 6.5)
    camera(cam_loc, cam_target, lens)
    if time == "dusk":
        sun(0.45, (0.62, 0.74, 1.0), 28, -35)
        window_spill((-4.1, 4.1), 70)
        world((0.34, 0.44, 0.66), 0.38)
    else:  # bright winter morning
        sun(3.2, (1.0, 0.95, 0.88), 24, -40, 3)
        world((0.62, 0.74, 0.92), 0.75)
        next(n for n in MATS["Window"].node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Emission Strength"].default_value = 0.25
    POINTS.update({
        "lamps": [{"lamp": screen(L["lamp"]), "pool": screen(L["pool"])} for L in LAMPS],
        "roof_left": screen((-4.1, 3.0, 7.4)), "roof_right": screen((4.1, 3.0, 7.4)),
        "door_left": screen((-4.1, -0.1, 1.2)), "door_right": screen((4.1, -0.1, 1.2)),
    })


random.seed(4)
_camera = camera


def camera(loc, target, lens):
    global cam
    _camera(loc, target, lens)
    cam = scene.camera
    bpy.context.view_layer.update()


scene.cycles.samples = int(os.environ.get("SAMPLES", "24"))
scene.cycles.use_adaptive_sampling = True
scene.cycles.adaptive_threshold = 0.03
scene.cycles.max_bounces = 5
scene.render.use_persistent_data = True

SIDING = lambda: mat("Siding", hexc("#7d93a8"), 0.8)
DARK = lambda: mat("Dark", hexc("#1b2430"), 0.5)
MIDG = lambda: mat("MidGrey", hexc("#7b8490"), 0.7)
LIGHTG = lambda: mat("LightGrey", hexc("#c3c8cd"), 0.7)
WOOD = lambda: mat("Wood", hexc("#8b6a4f"), 0.7)
DWOOD = lambda: mat("DarkWood", hexc("#4d3a2c"), 0.6)
GLASS = lambda: mat("DayWindow", (0.93, 0.96, 1.0), 0.4, emit=1.6)
SCREEN = lambda: mat("Screen", (0.05, 0.06, 0.08), 0.25)
METAL = lambda: mat("Metal", hexc("#9aa3ad"), 0.3)


def cyl(layer, loc, r, h, material, rot=(0, 0, 0), bev=0.02, v=40):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=h, location=loc, rotation=rot)
    o = bpy.context.object
    smooth(o)
    if bev:
        bevel(o, bev)
    o.data.materials.append(material)
    return put(o, layer)


def torus(layer, loc, R, r, material, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, rotation=rot)
    o = bpy.context.object
    smooth(o)
    o.data.materials.append(material)
    return put(o, layer)


def ground(size=(90, 60), y=10, rough=0.0):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=160, y_subdivisions=110, size=1, location=(0, y, 0))
    g = bpy.context.object
    g.scale = (size[0], size[1], 1)
    bpy.ops.object.transform_apply(scale=True)
    if rough:
        t = bpy.data.textures.new("drift", "CLOUDS")
        t.noise_scale = 2.2
        d = g.modifiers.new("Drift", "DISPLACE")
        d.texture, d.strength, d.mid_level = t, rough, 0.75
    smooth(g)
    g.data.materials.append(SNOW())
    return put(g, "mid")


def window(layer, x, y, z, w, h, glow, face=1, curtains=True):
    """A trimmed window with mullions; its front faces -Y."""
    box(layer, (w + .22, .1, h + .22), (x, y, z), TRIM(), 0.03)
    box(layer, (w, .1, h), (x, y - .03, z), glow, 0.01)
    if curtains:
        for s in (-1, 1):
            box(layer, (w * .2, .03, h), (x + s * w * .4, y - .085, z), LIGHTG(), 0.01)
    box(layer, (.06, .05, h), (x, y - .1, z), TRIM(), 0.01)
    box(layer, (w, .05, .06), (x, y - .1, z + h * .08), TRIM(), 0.01)


def footprints(path, n, layer="mid"):
    m = mat("Foot", (0.50, 0.56, 0.66), 0.9)
    (x0, y0), (x1, y1) = path
    a = math.atan2(y1 - y0, x1 - x0)
    for i in range(n):
        t = i / (n - 1)
        s = 1 if i % 2 else -1
        x, y = x0 + (x1 - x0) * t - math.sin(a) * .13 * s, y0 + (y1 - y0) * t + math.cos(a) * .13 * s
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, location=(x, y, 0.035))
        o = bpy.context.object
        o.scale = (.17, .085, .012)
        o.rotation_euler = (0, 0, a)
        smooth(o)
        o.data.materials.append(m)
        put(o, layer)


def house2(cx, wreath=True):
    """The twin house, richer: siding, mullions, porch roof, wreath, icicles, chimney."""
    W, D, H = 6.2, 6.0, 3.4
    box("mid", (W, D, H), (cx, D / 2, H / 2), WALL(), 0.05)
    for i in range(13):
        box("mid", (W + .04, .05, .2), (cx, -.015, .18 + i * .25), SIDING(), 0.02)
    for s in (-1, 1):
        box("mid", (.2, .14, H), (cx + s * (W / 2 - .06), -.03, H / 2), TRIM(), 0.02)
    prism("mid", W + 0.9, D + 0.8, 2.3, (cx, D / 2, H), DOOR(), 0.05)
    prism("mid", W + 0.7, D + 0.85, 1.95, (cx, D / 2, H + 0.42), SNOW(), 0.1)
    cyl("mid", (cx, -.46, H + 1.12), .36, .08, TRIM(), (math.pi / 2, 0, 0))
    cyl("mid", (cx, -.51, H + 1.12), .27, .08, WINDOW(), (math.pi / 2, 0, 0))
    box("mid", (1.35, 0.14, 2.45), (cx, -0.06, 1.27), TRIM(), 0.03)
    box("mid", (1.1, 0.12, 2.25), (cx, -0.11, 1.17), DOOR(), 0.03)
    for z in (.72, 1.62):
        box("mid", (.72, .05, .62), (cx, -.175, z), DARK(), 0.03)
    sphere("mid", (cx + .4, -.2, 1.12), (.05,) * 3, METAL(), 16)
    if wreath:
        torus("mid", (cx, -.23, 1.72), .24, .075, PINE(), (math.pi / 2, 0, 0))
    # porch: little gabled roof on posts, two steps
    prism("mid", 2.3, 1.3, .62, (cx, -.55, 2.72), DOOR(), 0.03)
    prism("mid", 2.2, 1.34, .5, (cx, -.55, 2.88), SNOW(), 0.06)
    for s in (-1, 1):
        box("mid", (.13, .13, 2.7), (cx + s * .98, -1.08, 1.35), TRIM(), 0.02)
    box("mid", (2.3, 1.2, .28), (cx, -.6, .14), TRIM(), 0.03)
    box("mid", (1.6, .45, .15), (cx, -1.38, .07), TRIM(), 0.03)
    for dx in (-1.98, 1.98):
        window("mid", cx + dx, -.06, 1.85, 1.1, 1.15, WINDOW())
        box("mid", (1.45, .3, .13), (cx + dx, -.17, 1.17), SNOW(), 0.05)
    for i in range(22):  # icicles
        x = cx - W / 2 - .3 + i * (W + .6) / 21
        l = .12 + .22 * random.random()
        bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=.032, radius2=0, depth=l, location=(x, -.4, H - .02 - l / 2), rotation=(math.pi, 0, 0))
        put(bpy.context.object, "mid").data.materials.append(SNOW())
    lamp = Vector((cx + .78, -0.24, 2.05))
    box("mid", (.1, .1, .1), (lamp.x, -.12, lamp.z + .1), DARK(), 0.01)
    sphere("mid", lamp, (.12,) * 3, LAMP_OFF(), 24)
    LAMPS.append({"lamp": lamp, "pool": Vector((cx + 0.1, -2.2, 0.0))})
    box("mid", (0.7, 0.7, 1.6), (cx + 1.7, D * 0.6, H + 1.5), WALL(), 0.04)
    box("mid", (0.85, 0.85, 0.22), (cx + 1.7, D * 0.6, H + 2.35), SNOW(), 0.06)


def mailbox(x, y):
    box("mid", (.09, .09, 1.05), (x, y, .52), WOOD(), .01)
    box("mid", (.3, .5, .3), (x, y, 1.18), DARK(), .08)
    box("mid", (.32, .52, .09), (x, y, 1.37), SNOW(), .04)


def car(x, y):
    body = mat("Car", hexc("#39434f"), 0.35)
    box("mid", (3.7, 1.6, .55), (x, y, .62), body, .16)
    box("mid", (2.1, 1.42, .55), (x - .1, y, 1.12), body, .2)
    box("mid", (1.75, 1.46, .34), (x - .1, y, 1.12), mat("CarGlass", (.1, .12, .15), .15), .06)
    box("mid", (2.0, 1.4, .16), (x - .1, y, 1.46), SNOW(), .08)
    box("mid", (.85, 1.4, .1), (x + 1.4, y, .94), SNOW(), .05)
    for dx in (-1.15, 1.15):
        cyl("mid", (x + dx, y - .72, .34), .34, .24, DARK(), (math.pi / 2, 0, 0))
        cyl("mid", (x + dx, y - .85, .34), .17, .06, METAL(), (math.pi / 2, 0, 0))


def bushes(xs, y):
    for x in xs:
        sphere("mid", (x, y, .28), (.55, .42, .42), PINE(), 24)
        sphere("mid", (x, y, .43), (.5, .38, .32), SNOW(), 24)


def street2(time, cam_loc, cam_target, lens):
    ground(rough=.10)
    box("mid", (90, 5.0, 0.05), (0, -6.0, 0.02), ROAD(), 0)
    house2(-4.1); house2(4.1)
    for cx in (-4.1, 4.1):
        box("mid", (1.3, 2.6, 0.05), (cx, -2.6, 0.03), ROAD(), 0)
        footprints(((cx - .1, -1.7), (cx + .25, -5.6)), 9)
    bushes((-6.4, -2.3, 2.3, 6.4), -.75)
    cyl("mid", (0, -3.1, 2.1), .07, 4.2, POST())
    cyl("mid", (0, -3.1, .12), .17, .24, POST())
    box("mid", (.5, .5, .1), (0, -3.1, 4.6), SNOW(), .05)
    sphere("mid", (0, -3.1, 4.32), (0.24,) * 3, STREETLAMP() if time == "dusk" else mat("LampDay", (0.95, 0.93, 0.88), 0.3))
    mailbox(-5.6, -3.7); mailbox(2.6, -3.7)
    car(11.2, -4.6)
    for p, h in [((-10.5, 2.5, 0), 7.5), ((12.5, 3.5, 0), 8.0), ((0.0, 9.0, 0), 9.0), ((-7.5, 11, 0), 8.5), ((7.0, 12, 0), 9.5), ((-14.5, 6, 0), 9)]:
        pine("mid", p, h)
    for x0, x1 in [(-8.6, -5.9), (-3.2, 2.3), (5.0, 8.6)]:
        n = int(round((x1 - x0) / 0.36))
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n
            box("mid", (0.13, 0.05, .82), (x, -3.4, .45), TRIM(), 0.02)
            box("mid", (0.15, 0.09, 0.06), (x, -3.4, .88), SNOW(), 0.02)
        for z in (.28, .64):
            box("mid", (x1 - x0 + .1, .05, .08), ((x0 + x1) / 2, -3.35, z), TRIM(), 0.01)
    for x in (-0.9, 0.9):
        box("mid", (90, .3, .03), (0, -6.3 + x * .75, .045), mat("Track", (0.55, 0.61, 0.72), 0.85), 0)
    for x, y, s in [(-9.5, -9.2, (2.4, 1.2, .4)), (8.0, -10.5, (3.0, 1.4, .45)), (-1.5, -12.5, (2.0, 1.0, .25)), (6.6, -3.9, (1.2, .5, .4)), (-1.6, -4.0, (1.2, .45, .35))]:
        mound("mid", (x, y, -0.1), s)
    # neighbours far behind, then hills and a treeline
    for i, x in enumerate((-34, -22, 19, 31, 43)):
        box("bg", (6, 5, 3.4), (x, 42 + i % 2 * 5, 1.7), WALL(), .05)
        prism("bg", 7, 5.6, 2.4, (x, 42 + i % 2 * 5, 3.4), SNOW(), .05)
        for dx in (-1.6, 1.6):
            box("bg", (1, .1, 1), (x + dx, 39.4 + i % 2 * 5, 1.9), WINDOW(), 0)
    for x, y, sx, sz in [(-30, 90, 40, 13), (10, 100, 50, 17), (45, 92, 35, 12)]:
        mound("bg", (x, y, -2), (sx, 10, sz))
    for i in range(26):
        pine("bg", (-60 + i * 4.8 + (i * 37 % 7) * 0.6, 55 + (i * 53 % 9), 0), 7 + (i * 29 % 5))
    mound("fg", (-4.6, cam_loc[1] + 7, -0.55), (2.6, 1.3, 0.85))
    mound("fg", (3.6, cam_loc[1] + 6.4, -0.7), (2.2, 1.2, 0.9))
    if time == "dusk":
        pine("fg", (6.2, cam_loc[1] + 8.8, 0), 6.5)
        bpy.ops.object.light_add(type="POINT", location=(0, -3.4, 4.0))
        sl = bpy.context.object
        sl.data.energy, sl.data.color, sl.data.shadow_soft_size = 420, (1.0, .78, .55), .4
        sun(.7, (0.62, 0.74, 1.0), 28, -35)
        window_spill((-4.1, 4.1), 110)
        world((0.34, 0.44, 0.66), 0.42)
    else:
        sun(3.4, (1.0, 0.95, 0.88), 22, -48, 2)
        world((0.62, 0.74, 0.92), 0.7)
        next(n for n in MATS["Window"].node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Emission Strength"].default_value = 0.12
    camera(cam_loc, cam_target, lens)
    POINTS.update({"lamps": [{"lamp": screen(L["lamp"]), "pool": screen(L["pool"])} for L in LAMPS],
                   "roof_left": screen((-4.1, 3.0, 7.0)), "roof_right": screen((4.1, 3.0, 7.0)),
                   "door_left": screen((-4.1, -0.1, 1.2)), "door_right": screen((4.1, -0.1, 1.2)),
                   "street_lamp": screen((0, -3.1, 4.32)),
                   "chimneys": [screen((-2.4, 3.6, 6.0)), screen((5.8, 3.6, 6.0))]})


# ---------------- interiors ----------------
def room(w=11, h=3.7, win=None, panel=True):
    wallm = mat("RoomWall", hexc("#a9b0b6"), .85)
    box("mid", (w, .2, h), (0, .1, h / 2), wallm, 0)
    for s in (-1, 1):
        box("mid", (.2, 12, h), (s * w / 2, -6, h / 2), wallm, 0)
    box("mid", (w, 12, .1), (0, -6, -.05), mat("Floor", hexc("#8d7a68"), .55), 0)
    for i in range(int(w / .42)):  # floorboards
        box("mid", (.012, 12, .004), (-w / 2 + i * .42, -6, .003), DWOOD(), 0)
    box("mid", (w, .06, .18), (0, -.02, .09), TRIM(), .01)
    box("mid", (w, .1, .14), (0, -.04, h - .1), TRIM(), .02)
    box("mid", (w, 12, .1), (0, -6, h + .05), LIGHTG(), 0)
    if panel:
        box("mid", (w, .05, 1.0), (0, -.01, .5), LIGHTG(), 0)
        box("mid", (w, .09, .06), (0, -.03, 1.02), TRIM(), .01)
        for i in range(int(w / .8)):
            box("mid", (.62, .03, .62), (-w / 2 + .5 + i * .8, -.04, .56), mat("PanelIn", hexc("#aeb4b9"), .8), .02)


def area(loc, target, size, energy, color=(1, 1, 1)):
    bpy.ops.object.light_add(type="AREA", location=loc)
    a = bpy.context.object
    a.data.size, a.data.energy, a.data.color = size, energy, color
    a.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()


def frame(x, z, w, h, inner=None):
    box("mid", (w + .12, .06, h + .12), (x, -.04, z), DARK(), .015)
    box("mid", (w, .06, h), (x, -.06, z), inner or TRIM(), .005)


def potted(layer, x, y, s=1.0):
    cyl(layer, (x, y, .2 * s), .2 * s, .4 * s, MIDG(), bev=.03)
    for i in range(11):
        a = i * 2.4
        limb(layer, (x, y, .4 * s), (x + math.cos(a) * .34 * s, y + math.sin(a) * .3 * s, (.8 + .35 * (i % 3) / 2) * s), .012 * s, PINE())
        sphere(layer, (x + math.cos(a) * .36 * s, y + math.sin(a) * .32 * s, (.84 + .35 * (i % 3) / 2) * s), (.15 * s, .06 * s, .2 * s), PINE(), 16)


def rect(a, b):
    """Screen rectangle of an upright rectangle given two opposite world corners."""
    p, q = screen(a), screen(b)
    return [min(p[0], q[0]), min(p[1], q[1]), abs(p[0] - q[0]), abs(p[1] - q[1])]


# ---------------- from episode 2: the kitchen, brick houses and the town ----------------
DX, DW, DH = 1.62, 1.0, 2.12          # doorway centre, width, height
JX = DX - DW / 2 - .09                 # the measured side of the frame
MARKS = [.95, 1.03, 1.10, 1.165, 1.23, 1.29]  # metres: age 3 to 8
CARDB = lambda: mat("Cardboard", hexc("#a98a63"), .85)
PLASTER = lambda: mat("Plaster", hexc("#aeb4b8"), .9)
PAPERW = lambda: mat("PaperW", (.95, .95, .93), .8)


def kitchen(night):
    wall = PLASTER()
    L, R_ = DX - DW / 2, DX + DW / 2
    box("room", (L + 6, .16, 3.0), ((L - 6) / 2, .08, 1.5), wall, 0)
    box("room", (6 - R_, .16, 3.0), ((R_ + 6) / 2, .08, 1.5), wall, 0)
    box("room", (DW, .16, 3.0 - DH), (DX, .08, DH + (3.0 - DH) / 2), wall, 0)
    for i in range(24): box("room", (.52, 12, .05), (-6 + i * .53, -5.6, -.03), WOOD() if i % 2 else mat("Wood2", hexc("#7c5e46"), .7), .008)
    box("room", (12, 12, .1), (0, -5.6, 3.05), wall, 0)
    for a, b in ((-6, L - .18), (R_ + .18, 6)): box("room", (b - a, .05, .16), ((a + b) / 2, -.02, .08), TRIM(), .01)
    # the door frame, slightly worn, with a header and plinth blocks
    for s in (-1, 1):
        x = DX + s * (DW / 2 + .09)
        box("room", (.18, .07, DH + .02), (x, -.035, DH / 2), TRIM(), .014); box("room", (.05, .02, DH - .1), (x, -.075, DH / 2), TRIM(), .008)
        box("room", (.21, .085, .2), (x, -.04, .1), TRIM(), .012)
        box("room", (.03, .3, DH), (DX + s * DW / 2, .14, DH / 2), TRIM(), .005)
    box("room", (DW + .46, .085, .2), (DX, -.04, DH + .1), TRIM(), .02)
    # light switch, hook with a small coat, framed drawings by the door
    box("room", (.09, .02, .14), (JX - .32, -.01, 1.18), PAPERW(), .008) if not SCENE.startswith("marks") else None
    for x, z, w, h in ((.05, 1.95, .36, .46), (.05, 1.4, .3, .24)): box("room", (w, .015, h), (x, -.01, z), PAPERW(), .003)
    for i, (dx, dz) in enumerate(((-.08, .08), (.06, .1), (0, -.08), (.09, -.1))): sphere("room", (.05 + dx, -.022, 1.95 + dz), (.035, .004, .035), [DARK(), MIDG()][i % 2], 16)
    # counter, cupboards, window with snow outside, kettle, fridge
    cab = mat("Cab2", hexc("#7d8a94"), .6)
    for i in range(4):
        x = -3.55 + i * .9
        box("room", (.88, .66, .86), (x, -.36, .43), cab, .02); box("room", (.7, .04, .6), (x, -.71, .45), LIGHTG(), .025); cyl("room", (x + .27, -.75, .66), .018, .13, METAL())
    box("room", (3.75, .74, .07), (-2.2, -.38, .9), WOOD(), .02)
    window("room", -2.1, -.02, 1.85, 1.5, 1.15, mat("NightGlass", (.10, .13, .2), .25, emit=.5) if night else GLASS())
    box("room", (1.9, .28, .06), (-2.1, -.16, 1.2), TRIM(), .02); potted("room", -2.65, -.2, .28) if False else None
    for i in range(3): cyl("room", (-3.5 + i * .17, -.32, 1.02), .06, .16 + .04 * i, [TRIM(), MIDG(), DARK()][i], bev=.015)
    sphere("room", (-.95, -.38, 1.05), (.14, .14, .12), DARK(), 32); cyl("room", (-.95, -.38, 1.18), .025, .05, METAL()); limb("room", (-.83, -.38, 1.06), (-.72, -.38, 1.14), .018, DARK())
    box("room", (.95, .7, 1.95), (-4.35, -.36, .98), LIGHTG(), .06)
    # the hall behind: creaky stairs, a banister, a lamp at the top
    box("hall", (5, .1, 3.4), (DX, 3.0, 1.7), mat("HallWall", hexc("#8d959b"), .9), 0); box("hall", (5, 3.2, .05), (DX, 1.6, -.03), WOOD(), 0)
    for i in range(9):
        box("hall", (.242, 1.0, .19 + i * .2), (DX - .55 + i * .24, 1.87, (.19 + i * .2) / 2), LIGHTG(), 0); box("hall", (.27, 1.06, .035), (DX - .55 + i * .24, 1.85, .21 + i * .2), WOOD(), .01)
        cyl("hall", (DX - .5 + i * .24, 1.38, .62 + i * .2), .018, .8, TRIM(), bev=0, v=12)
    limb("hall", (DX - .62, 1.38, .98), (DX + 1.5, 1.38, 2.75), .035, DWOOD())
    frame_x = DX + .28; box("hall", (.34, .03, .42), (frame_x - .55, 2.93, 1.9), DARK(), .01); box("hall", (.27, .02, .35), (frame_x - .55, 2.91, 1.9), PAPERW(), 0)


def light(loc, energy, r=.12, col=(1, .8, .58)):
    bpy.ops.object.light_add(type="POINT", location=loc); l = bpy.context.object.data; l.energy, l.shadow_soft_size, l.color = energy, r, col


def frame_points():
    POINTS["marks"] = [screen((JX, -.075, z)) for z in MARKS]
    POINTS["jamb"] = [screen((JX - .09, -.075, 1))[0], screen((JX + .09, -.075, 1))[0]]
    POINTS["floor"] = screen((JX, -.3, 0)); POINTS["window"] = rect((-2.85, -.05, 2.42), (-1.35, -.05, 1.28))


def brick(cx, y=0, w=3.5, h=5.6, night=True, tone="#7a4a3c", porch=1, seed=0):
    """A narrow Hamilton brick house: gable, porch, tall windows. Returns its window centres."""
    b = mat("Brick" + tone, hexc(tone), .9); m = mat("Mortar", hexc("#a08d80"), .95); g = mat("NightGlass2", (.05, .065, .1), .2) if night else GLASS()
    box("mid", (w, 7, h), (cx, y + 3.5, h / 2), b, .02)
    for i in range(int(h / .17)):
        box("mid", (w + .012, .02, .016), (cx, y - .004, .16 + i * .17), m, 0)
    prism("mid", w + .5, 7.4, 1.75, (cx, y + 3.4, h), DWOOD(), .03); prism("mid", w + .62, 7.5, 1.7, (cx, y + 3.42, h + .16), SNOW(), .06)
    box("mid", (.62, .7, 1.3), (cx + w * .28, y + 3, h + 1.6), b, .02); box("mid", (.74, .82, .12), (cx + w * .28, y + 3, h + 2.28), SNOW(), .03)
    W = []
    for dx, z, ww, hh in ((-.85, 4.15, .82, 1.35), (.85, 4.15, .82, 1.35), (-.72, 1.75, 1.25, 1.35)):
        window("mid", cx + dx, y - .02, z, ww, hh, g); box("mid", (ww + .36, .2, .12), (cx + dx, y - .1, z - hh / 2 - .12), SNOW(), .03); W.append((cx + dx, y - .1, z, ww, hh))
    dx = cx + 1.02
    box("mid", (.98, .1, 2.1), (dx, y - .02, 1.45), TRIM(), .02); box("mid", (.8, .1, 1.95), (dx, y - .07, 1.4), DOOR(), .02); box("mid", (.44, .04, .6), (dx, y - .13, 1.95), g, .01); sphere("mid", (dx - .3, y - .15, 1.35), (.035,) * 3, METAL(), 12)
    box("mid", (.34, .04, .1), (dx, y - .135, 1.15), METAL(), .008)   # letter slot
    if porch:
        box("mid", (w, 1.5, .36), (cx, y - .8, .18), DWOOD(), .02); box("mid", (1.2, .4, .2), (dx, y - 1.7, .1), DWOOD(), .02)
        for s in (-1, 1): box("mid", (.15, .15, 2.35), (cx + s * (w / 2 - .12), y - 1.42, 1.5), TRIM(), .015)
        box("mid", (w + .25, 1.75, .16), (cx, y - .8, 2.76), TRIM(), .02); box("mid", (w + .3, 1.8, .14), (cx, y - .8, 2.9), SNOW(), .05)
        for i in range(9): box("mid", (.05, .05, .62), (cx - w / 2 + .25 + i * .22, y - 1.45, .72), TRIM(), .005)
        box("mid", (2.0, .07, .07), (cx - w / 2 + 1.1, y - 1.45, 1.05), TRIM(), .01)
    return W


def town(night):
    ground((120, 60), 8, .1); box("mid", (120, 4.6, .05), (0, -7.4, .03), mat("Road2", hexc("#8f979f"), .8), 0); box("mid", (120, 1.5, .1), (0, -4.0, .05), mat("Walk", hexc("#c9ced2"), .85), .02)
    for x, s in ((-30, 26), (4, 34), (38, 28)): mound("bg", (x, 78, -3), (s, 9, 11))   # the escarpment
    for i in range(30): pine("bg", (-58 + i * 4, 62 + (i * 37 % 9), 5 + (i * 17 % 3)), 4.5 + (i * 29 % 3))
    for i in range(13): box("bg", (3.4, 5, 4.6 + (i * 7 % 3) * .7), (-30 + i * 5, 24, 2.3), mat("FarB", hexc("#5a5f66"), .9), .02); prism("bg", 3.9, 5.4, 1.5, (-30 + i * 5, 24, 4.6 + (i * 7 % 3) * .7), SNOW(), .05)


def pole(x, y=-4.6):
    cyl("mid", (x, y, 3.8), .11, 7.6, DWOOD()); box("mid", (2.0, .1, .12), (x, y, 7.0), DWOOD(), .01)
    for s in (-.85, 0, .85): cyl("mid", (x + s, y, 7.14), .04, .16, METAL())


def render(scenes):
    """Write <scene>_points.json, then one transparent PNG per layer. Call it last."""
    json.dump(POINTS, open(os.path.join(out_dir, f"{SCENE}_points.json"), "w"))
    if os.environ.get("NORENDER"):
        return
    for layer in LAYERS or scenes[SCENE]:
        for name, c in COLL.items():
            c.hide_render = name != layer
        scene.render.filepath = os.path.join(out_dir, f"{SCENE}_{layer}.png")
        bpy.ops.render.render(write_still=True)
        print("WROTE", layer)
