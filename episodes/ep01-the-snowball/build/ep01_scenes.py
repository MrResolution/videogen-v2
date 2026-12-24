"""Ep01, first minute: every 3D place, built from the editor skill's template helpers.

Run headless (absolute paths):
  blender -b --python ep01_scenes.py -- <out_dir> <scene> [layer ...]
Scenes:
  street_dusk     the twin houses at dusk (S1-S4). Layers bg, mid, fg
  street_morning  the same street on a bright morning, with Maya and Dev at 22 (S7). Layers bg, mid, chars, fg
  hill            a dusk hillside for the title; the snowball is its own layer (S5). Layers bg, mid, ball, fg
  backyard        the warm flashback: Grandma, the two kids, a snowman (S6). Layers bg, mid, chars, fg
Env: SAMPLES (default 40), PCT (default 100), NORENDER=1 to only write <scene>_points.json.
"""
import os, sys, json, math

# ---- reuse the template's helpers (materials, primitives, house, pine, layers) ----
HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "base_kit.py")
src = open(TEMPLATE).read().split("# ==================== SCENE BUILD: START")[0]
exec(compile(src, TEMPLATE, "exec"))  # defines scene, mat(), box(), prism(), pine(), mound(), house(), put(), COLL, LAMPS...

argv = sys.argv[sys.argv.index("--") + 1:]
out_dir, SCENE = argv[0], argv[1]
LAYERS = argv[2:]
CYAN, CORAL = hexc("#05BFF6"), hexc("#E8735A")
POINTS = {}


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


SCENE_LAYERS = {"street_dusk": ["bg", "mid", "fg"], "street_morning": ["bg", "mid", "chars", "fg"],
                "hill": ["bg", "mid", "ball", "fg"], "backyard": ["bg", "mid", "chars", "fg"]}

if SCENE == "street_dusk":
    street("dusk")

elif SCENE == "street_morning":
    street("morning", cam_loc=(0, -12.5, 1.55), cam_target=(0, -2.0, 1.75), lens=30)
    stand("maya_22", -2.7, -4.4, 1.70)
    stand("dev_22", 2.7, -4.4, 1.78)

elif SCENE == "hill":
    # a long dusk slope: the snowball rolls from the ridge (right, far) toward the camera (left, near)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 20, 0))
    g = bpy.context.object
    g.scale = (120, 80, 1)
    bpy.ops.object.transform_apply(scale=True)
    g.data.materials.append(SNOW())
    put(g, "mid")
    mound("mid", (14, 34, -6), (34, 26, 14))  # the hill itself
    for p, h in [((-6, 30, 0), 8), ((-12, 26, 0), 7), ((-16, 18, 0), 6), ((22, 24, 5.5), 6.5), ((27, 30, 7.5), 7.5),
                 ((16, 38, 9.0), 6.0), ((6, 42, 8.0), 6.5), ((-3, 14, 0), 5.0), ((13, 8, 0), 5.5)]:
        pine("mid", p, h)
    for x, y, s in [(-6, 6, (3.0, 1.6, 0.5)), (6, 2, (2.5, 1.4, 0.4)), (-10, 12, (4, 2, 0.8))]:
        mound("mid", (x, y, -0.15), s)
    for i in range(22):
        pine("bg", (-70 + i * 6.5 + (i * 37 % 7), 80 + (i * 53 % 9), 0), 8 + (i * 29 % 5))
    for x, y, sx, sz in [(-40, 110, 50, 14), (30, 120, 60, 18)]:
        mound("bg", (x, y, -3), (sx, 12, sz))
    start, end = Vector((9.0, 22.0, 6.3)), Vector((-2.2, -1.0, 0.0))
    R_END = 0.9
    sphere("ball", (end.x, end.y, R_END), (R_END,) * 3, SNOW(), 96)
    mound("fg", (-7.5, -9.5, -0.5), (3.4, 1.6, 0.9))
    mound("fg", (7.0, -10.5, -0.6), (3.0, 1.5, 0.8))
    camera((0, -13.0, 1.4), (2.0, 10.0, 3.0), 30)
    sun(1.1, (0.66, 0.76, 1.0), 22, -50)
    bpy.ops.object.light_add(type="AREA", location=(-6, -6, 5))  # soft key so the snowball reads
    k = bpy.context.object
    k.data.size = 6
    k.data.energy = 900
    k.data.color = (0.95, 0.9, 0.85)
    k.rotation_euler = (Vector((-2.2, -1.0, 0.9)) - Vector((-6, -6, 5))).to_track_quat("-Z", "Y").to_euler()
    world((0.36, 0.46, 0.68), 0.55)
    POINTS.update({"ball_end": screen((end.x, end.y, R_END)), "ball_end_top": screen((end.x, end.y, 2 * R_END)),
                   "ball_start": screen((start.x, start.y, start.z + 0.25)), "ball_start_r": 0.25 / R_END,
                   "track_mid": screen((4.5, 10.0, 2.2))})

elif SCENE == "backyard":
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 10, 0))
    g = bpy.context.object
    g.scale = (80, 50, 1)
    bpy.ops.object.transform_apply(scale=True)
    bpy.ops.object.modifier_add(type="SUBSURF")
    g.data.materials.append(SNOW())
    put(g, "mid")
    # the back of Grandma's house, a lit window and a back door
    box("mid", (16, 1.0, 4.2), (0, 7.5, 2.1), mat("WallWarm", hexc("#8a6f63"), 0.8), 0.06)
    r = prism("mid", 5.0, 17.0, 1.9, (0, 9.0, 4.2), mat("Roof", hexc("#3b3f4a"), 0.6), 0.05)
    r.rotation_euler = (0, 0, math.radians(90))
    rs = prism("mid", 4.6, 17.2, 1.6, (0, 9.0, 4.5), SNOW(), 0.08)
    rs.rotation_euler = (0, 0, math.radians(90))
    for x in (-4.5, 3.5):
        box("mid", (1.6, 0.1, 1.4), (x, 6.96, 2.2), TRIM(), 0.03)
        box("mid", (1.4, 0.1, 1.2), (x, 6.92, 2.2), WINDOW(), 0.02)
    box("mid", (1.2, 0.1, 2.2), (-0.6, 6.95, 1.1), DOOR(), 0.03)
    # wooden fences along the sides
    wood = mat("Wood", hexc("#8b6a4f"), 0.8)
    for side in (-1, 1):
        for i in range(12):
            y = -4 + i * 1.0
            box("mid", (0.14, 0.14, 1.3), (side * 8.5, y, 0.65), wood, 0.02)
            box("mid", (0.24, 0.24, 0.1), (side * 8.5, y, 1.33), SNOW(), 0.04)
        box("mid", (0.06, 11.2, 0.12), (side * 8.45, 1.5, 0.95), wood, 0.01)
    for p, h in [((-11, 10, 0), 9), ((11.5, 12, 0), 10), ((-6.5, 12, 0), 8)]:
        pine("mid", p, h)
    for i in range(18):
        pine("bg", (-50 + i * 6 + (i * 37 % 5), 40 + (i * 53 % 8), 0), 8 + (i * 29 % 5))
    snowman("mid", -1.6, 2.4)
    coat_k, coat_g = hexc("#c9ccd2"), hexc("#6d4c6b")
    gm = person("chars", 1.9, 2.6, 1.62, hexc("#d9cfc4"), coat_g, hat=False, hair=(0.82, 0.82, 0.84))
    mk = person("chars", -0.4, 0.6, 1.05, CYAN, coat_k, reach=True)
    dk = person("chars", 0.9, 1.0, 1.08, CORAL, coat_k)
    ball = Vector((-0.05, -0.1, 0.3))
    sphere("chars", ball, (0.3,) * 3, SNOW(), 64)
    mound("fg", (-3.4, -6.2, -0.4), (2.2, 1.1, 0.7))
    mound("fg", (3.2, -6.6, -0.45), (2.0, 1.0, 0.65))
    camera((-3.9, -4.4, 1.2), (0.5, 1.6, 1.0), 30)
    sun(3.0, (1.0, 0.8, 0.58), 16, -55, 4)
    world((0.62, 0.66, 0.8), 0.6)
    POINTS.update({"kids_ball": screen(ball), "grandma": screen(gm), "maya_kid": screen(mk), "dev_kid": screen(dk)})
    stand("grandma", 1.9, 2.6, 1.62)
    stand("young_dev", 0.9, 1.0, 1.08)
    stand("young_maya", -0.4, 0.6, 1.05)

with open(os.path.join(out_dir, f"{SCENE}_points.json"), "w") as f:
    json.dump(POINTS, f)
print("POINTS", json.dumps(POINTS))

if os.environ.get("NORENDER") != "1":
    for layer in LAYERS or SCENE_LAYERS[SCENE]:
        for name, c in COLL.items():
            c.hide_render = name != layer
        scene.render.filepath = os.path.join(out_dir, f"{SCENE}_{layer}.png")
        bpy.ops.render.render(write_still=True)
        print("WROTE", scene.render.filepath)
