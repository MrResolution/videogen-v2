"""Ep01, full episode: every 3D place in the Vox build.

  blender -b --python scenes.py -- <out_dir> <scene> [layer ...]
Env: SAMPLES (32), PCT (100), NORENDER=1 to only write <scene>_points.json.
Reuses the helper kit from ../ep01_scenes.py and the editor skill's template.
"""
import os, sys, json, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, "../ep01_scenes.py")).read().split("SCENE_LAYERS = {")[0]
_src = _src.replace("os.path.dirname(os.path.abspath(__file__))", repr(os.path.dirname(HERE)))
exec(compile(_src, "ep01_scenes.py", "exec"))

random.seed(4)
_camera = camera


def camera(loc, target, lens):
    global cam
    _camera(loc, target, lens)
    cam = scene.camera
    bpy.context.view_layer.update()


scene.cycles.samples = int(os.environ.get("SAMPLES", "32"))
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


SCENES = {"street_dusk": ["bg", "mid", "fg"], "street_morning": ["bg", "mid", "fg"], "hill": ["bg", "mid", "fg"],
          "backyard": ["bg", "mid", "sm1", "sm2", "sm3", "fg"], "living": ["mid", "fg"], "office": ["bg", "mid", "fg"],
          "kitchen": ["mid", "party", "fg"], "ball": []}
SCENE = argv[1]

if SCENE == "street_dusk":
    street2("dusk", (0, -20.5, 1.8), (0, 2.0, 3.1), 31)

elif SCENE == "street_morning":
    street2("morning", (0, -13.2, 1.6), (0, -2.0, 2.0), 29)
    stand("maya_22", -2.0, -5.2, 1.7)
    stand("dev_22", 2.0, -5.2, 1.78)

elif SCENE == "hill":
    ground((140, 90), 20, .16)
    mound("mid", (14, 34, -6), (34, 26, 14))
    for p, h in [((-6, 30, 0), 8), ((-12, 26, 0), 7), ((-16, 18, 0), 6), ((-9, 20, 0), 5), ((22, 24, 5.5), 6.5), ((27, 30, 7.5), 7.5), ((31, 24, 5), 6),
                 ((16, 38, 9.0), 6.0), ((6, 42, 8.0), 6.5), ((20, 40, 8.6), 5), ((-4.6, 14, 0), 5.0), ((13, 8, 0), 5.5), ((16.5, 10, 0), 6.5)]:
        pine("mid", p, h)
    for x, y, s in [(-6, 6, (3.0, 1.6, .5)), (6, 2, (2.5, 1.4, .4)), (-10, 12, (4, 2, .8))]:
        mound("mid", (x, y, -.15), s)
    # a cabin on the ridge and a rail fence, so the hill is a place
    box("mid", (3, 2.4, 1.7), (-10.5, 34, .85), WOOD(), .05)
    prism("mid", 3.7, 3.0, 1.3, (-10.5, 34, 1.7), SNOW(), .06)
    box("mid", (.7, .1, .7), (-10.0, 32.75, .95), WINDOW(), .01)
    for i in range(9):
        x = 4.6 + i * 1.5
        box("mid", (.13, .13, 1.1), (x, 5.2 + i * .28, .5), DWOOD(), .02)
        box("mid", (.2, .2, .08), (x, 5.2 + i * .28, 1.08), SNOW(), .03)
        if i < 8:
            for z in (.45, .85):
                limb("mid", (x, 5.2 + i * .28, z), (x + 1.5, 5.48 + i * .28, z), .04, DWOOD())
    for i in range(24):
        pine("bg", (-78 + i * 6.5 + (i * 37 % 7), 80 + (i * 53 % 9), 0), 8 + (i * 29 % 5))
    for x, y, sx, sz in [(-40, 110, 50, 14), (30, 120, 60, 18)]:
        mound("bg", (x, y, -3), (sx, 12, sz))
    mound("fg", (-3.6, -8.6, -.1), (2.3, 1.0, .75)); mound("fg", (3.9, -8.9, -.1), (2.0, .9, .6)); pine("fg", (-3.75, -7.6, -.3), 5.2); pine("fg", (4.75, -6.6, -.2), 3.6)
    camera((0, -13.0, 1.6), (2.0, 10.0, 3.0), 30)
    sun(1.8, (0.66, 0.76, 1.0), 20, -58, 3)
    area((-6, -8, 6), (-1, 3, 0), 6, 700, (.95, .9, .85))
    world((0.36, 0.46, 0.68), 0.5)
    POINTS.update({"ball_end": screen((-2.2, -1.0, .9)), "ball_end_top": screen((-2.2, -1.0, 1.8)), "ball_start": screen((9.0, 22.0, 6.5)),
                   "track_mid": screen((4.5, 10.0, 2.2)), "stand": {}})
    stand("maya_22", -2.9, -4.4, 1.7)

elif SCENE == "backyard":
    ground((80, 50), 10, .12)
    wm = mat("WallWarm", hexc("#8a6f63"), .8)
    box("mid", (16, 1.0, 4.2), (0, 7.5, 2.1), wm, .06)
    for i in range(16):
        box("mid", (16.02, .05, .21), (0, 6.985, .2 + i * .26), mat("SidingWarm", hexc("#a08477"), .8), .02)
    r = prism("mid", 5.0, 17.0, 1.9, (0, 9.0, 4.2), mat("Roof", hexc("#3b3f4a"), .6), .05); r.rotation_euler = (0, 0, math.pi / 2)
    rs = prism("mid", 4.6, 17.2, 1.6, (0, 9.0, 4.5), SNOW(), .1); rs.rotation_euler = (0, 0, math.pi / 2)
    for i in range(40):
        l = .12 + .28 * random.random()
        bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=.04, radius2=0, depth=l, location=(-8 + i * .41, 6.5, 4.18 - l / 2), rotation=(math.pi, 0, 0))
        put(bpy.context.object, "mid").data.materials.append(SNOW())
    for x in (-4.5, 3.2):
        window("mid", x, 6.9, 2.3, 1.7, 1.4, WINDOW())
        box("mid", (2.1, .35, .14), (x, 6.75, 1.5), SNOW(), .05)
    box("mid", (1.35, .1, 2.45), (-.6, 6.92, 1.22), TRIM(), .03)
    box("mid", (1.1, .1, 2.2), (-.6, 6.86, 1.12), DOOR(), .03)
    box("mid", (.7, .06, .8), (-.6, 6.8, 1.65), WINDOW(), .02)
    box("mid", (2.2, 1.3, .25), (-.6, 6.1, .12), DWOOD(), .03); box("mid", (2.1, 1.2, .08), (-.6, 6.1, .28), SNOW(), .04)
    for i in range(3):  # stacked firewood
        for j in range(7 - i):
            cyl("mid", (5.0 + j * .3 + i * .15, 6.45, .16 + i * .27), .145, .7, DWOOD(), (math.pi / 2, 0, 0), .01, 20)
    box("mid", (2.3, .8, .12), (5.9, 6.45, .98), SNOW(), .06)
    wood = WOOD()
    for side in (-1, 1):
        for i in range(24):
            y = -4 + i * .5
            box("mid", (.07, .34, 1.35), (side * 8.5, y, .67), wood, .02)
            box("mid", (.13, .36, .07), (side * 8.5, y, 1.37), SNOW(), .03)
    # shed, sled, bird feeder
    box("mid", (2.2, 2.0, 1.9), (7.0, 3.6, .95), wood, .04)
    sr = prism("mid", 2.8, 2.5, 1.0, (7.0, 3.6, 1.9), SNOW(), .07)
    box("mid", (.9, .08, 1.5), (6.7, 2.58, .78), DWOOD(), .02)
    for k in (-.17, 0, .17):
        o = box("mid", (.14, .05, 1.5), (4.5 + k, 6.78, .8), wood, .02); o.rotation_euler = (math.radians(-9), 0, 0)
    cyl("mid", (3.9, 4.4, .8), .035, 1.6, DWOOD()); box("mid", (.5, .4, .06), (3.9, 4.4, 1.62), wood, .01)
    prism("mid", .62, .5, .28, (3.9, 4.4, 1.86), SNOW(), .03)
    for s in (-1, 1): box("mid", (.03, .3, .24), (3.9 + s * .2, 4.4, 1.76), wood, 0)
    footprints(((-.6, 5.2), (.2, 2.6)), 8); footprints(((1.8, 1.2), (3.6, 4.0)), 8)
    for p, h in [((-11, 10, 0), 9), ((11.5, 12, 0), 10), ((-6.5, 13, 0), 9), ((9.5, 8.5, 0), 7)]:
        pine("mid", p, h)
    for i in range(18):
        pine("bg", (-50 + i * 6 + (i * 37 % 5), 40 + (i * 53 % 8), 0), 8 + (i * 29 % 5))
    # the snowman in three pieces, so it can be stacked on screen
    x, y = -2.35, 2.3
    sphere("sm1", (x, y, .45), (.55, .55, .5), SNOW())
    sphere("sm2", (x, y, 1.12), (.38, .38, .36), SNOW())
    for z in (1.0, 1.16, 1.3): sphere("sm2", (x + .07, y - .37 + abs(z - 1.12) * .2, z), (.028,) * 3, DARK(), 12)
    for s in (-1, 1):
        limb("sm2", (x + s * .33, y, 1.2), (x + s * .8, y, 1.52), .024, TRUNK())
        limb("sm2", (x + s * .66, y, 1.42), (x + s * .84, y, 1.36), .014, TRUNK())
    sphere("sm3", (x, y, 1.62), (.27,) * 3, SNOW())
    for s in (-1, 1): sphere("sm3", (x + .05 + s * .09, y - .235, 1.7), (.03,) * 3, DARK(), 16)
    bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=.045, radius2=0, depth=.26, location=(x + .06, y - .35, 1.61), rotation=(math.pi / 2, 0, .2))
    put(bpy.context.object, "sm3").data.materials.append(mat("Carrot", hexc("#e07a2e"), .5))
    cyl("sm3", (x, y, 1.86), .3, .035, DARK()); cyl("sm3", (x, y, 2.03), .19, .34, DARK())
    torus("sm3", (x, y, 1.42), .23, .07, MIDG())
    mound("fg", (-3.7, -3.2, -.05), (1.3, .6, .55)); mound("fg", (1.0, -3.3, -.05), (1.1, .5, .45)); pine("fg", (1.98, -2.7, -.2), 2.6); pine("fg", (-3.95, -2.4, -.2), 2.6)
    camera((-1.6, -6.2, 1.35), (.35, 2.2, 1.35), 30)
    sun(3.4, (1.0, .8, .58), 17, -62, 3)
    world((.62, .66, .8), .5)
    stand("grandma", 2.35, 1.5, 1.62); stand("young_dev", .95, .6, 1.12); stand("young_maya", -.5, .2, 1.0)
    POINTS.update({"snowman": screen((x, y, 0)), "sm_mid": screen((x, y, 1.1)), "roll_to": screen((-1.6, -.6, 0)), "window": screen((3.2, 6.9, 2.3))})

elif SCENE == "living":
    room()
    window("mid", -3.0, -.05, 2.05, 1.9, 1.7, GLASS())
    # couch
    c = mat("Couch", hexc("#5d6977"), .85)
    box("mid", (3.3, 1.0, .45), (1.0, -.9, .38), c, .1); box("mid", (3.3, .35, .95), (1.0, -.42, .75), c, .14)
    for s in (-1, 1): box("mid", (.38, 1.1, .72), (1.0 + s * 1.7, -.9, .5), c, .14)
    for s in (-1, 0, 1): box("mid", (.98, .85, .2), (1.0 + s * 1.02, -.95, .66), mat("Cushion", hexc("#74808d"), .9), .08)
    o = box("mid", (.55, .2, .5), (2.2, -.8, .95), TRIM(), .09); o.rotation_euler = (-.2, .3, 0)
    box("mid", (4.4, 2.6, .03), (.6, -2.3, .015), LIGHTG(), .01); box("mid", (4.0, 2.2, .035), (.6, -2.3, .018), MIDG(), .01)
    # skis and a ski poster, floor lamp, shelf, console on a low table
    for k in (0, .16):
        o = box("mid", (.1, .04, 2.3), (4.35 + k, -.2, 1.15), DARK(), .02); o.rotation_euler = (math.radians(-4), math.radians(3), 0)
    frame(.2, 2.35, 1.0, 1.25, LIGHTG())
    prism("mid", .84, .03, .62, (.2, -.1, 1.85), MIDG(), 0); prism("mid", .3, .035, .22, (.2, -.105, 2.25), SNOW(), 0)
    frame(1.75, 2.45, .62, .62, LIGHTG())
    cyl("mid", (-4.5, -.7, 1.0), .025, 2.0, DARK()); cyl("mid", (-4.5, -.7, .03), .2, .06, DARK())
    bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=.36, radius2=.2, depth=.42, location=(-4.5, -.7, 2.1))
    put(bpy.context.object, "mid").data.materials.append(mat("Shade", (.95, .9, .8), .6, emit=1.2))
    box("mid", (1.7, .5, .42), (-2.9, -.5, .21), DWOOD(), .03)
    for i in range(9): box("mid", (.09, .28, .3 + .06 * (i % 3)), (-3.55 + i * .11, -.5, .58), [DARK(), MIDG(), TRIM()][i % 3], .01)
    potted("mid", -2.25, -.5, .55)
    cyl("mid", (3.3, -.08, 2.55), .46, .08, DARK(), (math.pi / 2, 0, 0)); cyl("mid", (3.3, -.12, 2.55), .4, .06, TRIM(), (math.pi / 2, 0, 0))
    # foreground: the back of a TV, a controller and a snack bowl on the coffee table
    box("fg", (2.6, .9, .09), (-1.7, -4.1, .62), DWOOD(), .03)
    for s in (-1, 1): box("fg", (.09, .8, .6), (-1.7 + s * 1.15, -4.1, .3), DWOOD(), .01)
    box("fg", (.42, .24, .09), (-1.1, -4.2, .71), DARK(), .045)
    for s in (-1, 1): sphere("fg", (-1.1 + s * .17, -4.28, .7), (.1, .13, .06), DARK(), 20)
    for s in (-1, 1): cyl("fg", (-1.1 + s * .08, -4.24, .78), .03, .05, METAL())
    cyl("fg", (-2.2, -4.05, .74), .22, .15, TRIM(), bev=.04)
    for i in range(16): sphere("fg", (-2.2 + random.uniform(-.15, .15), -4.05 + random.uniform(-.13, .13), .83 + random.uniform(0, .05)), (.05,) * 3, LIGHTG(), 10)
    camera((0, -7.4, 1.45), (0, 0, 1.5), 28)
    area((-3.4, -3.6, 3.3), (.6, -.8, .8), 2.0, 210); area((3.8, -6, 3.2), (0, -1, 1), 3, 80)
    world((.7, .75, .85), .32)
    stand("dev_22", .75, -2.6, 1.78)
    POINTS.update({"clock": rect((2.9, -.15, 2.95), (3.7, -.15, 2.15)), "window": rect((-3.95, -.1, 2.9), (-2.05, -.1, 1.2))})

elif SCENE == "office":
    room(12, 3.9, panel=False)
    # skyline behind a wide window band
    for o in list(COLL["mid"].objects):
        pass
    for wx in (-4.2, 4.2):
        window("mid", wx, -.05, 2.35, 2.5, 1.9, GLASS(), curtains=False)
        for k in range(6):
            hh = .5 + (k * 37 % 5) * .24
            box("mid", (.36, .02, hh), (wx - 1.03 + k * .41, -.09, 1.42 + hh / 2), LIGHTG(), 0)
    # the wall screen: Remotion draws the market on it
    box("mid", (4.7, .12, 2.35), (0, -.08, 2.35), DARK(), .04); box("mid", (4.45, .1, 2.1), (0, -.11, 2.35), SCREEN(), .01)
    POS = []
    for row, (y, xs) in enumerate([(-1.7, (-4.1, -1.35, 1.35, 4.1))]):
        for x in xs:
            box("mid", (1.9, .85, .07), (x, y, .76), WOOD(), .02)
            for s in (-1, 1): box("mid", (.07, .75, .74), (x + s * .85, y, .37), DARK(), .01)
            box("mid", (.92, .05, .58), (x, y + .05, 1.2), DARK(), .02); box("mid", (.86, .05, .52), (x, y + .02, 1.2), SCREEN(), .005)
            box("mid", (.07, .07, .2), (x, y + .1, .88), DARK(), 0); box("mid", (.3, .2, .02), (x, y + .08, .805), DARK(), .005)
            box("mid", (.5, .17, .025), (x, y - .24, .81), LIGHTG(), .008)
            box("mid", (.26, .34, .06 + .05 * (abs(x) > 2)), (x + .72, y - .1, .83), TRIM(), .005)
            cyl("mid", (x - .68, y - .15, .85), .045, .11, TRIM(), bev=.008)
            box("mid", (.5, .1, .6), (x - .1, y - .95, .85), MIDG(), .07); cyl("mid", (x - .1, y - .8, .3), .03, .5, DARK())
            box("mid", (.52, .5, .1), (x - .1, y - .75, .52), MIDG(), .04)
            for k in range(5): limb("mid", (x - .1, y - .8, .1), (x - .1 + .27 * math.cos(k * 1.256), y - .8 + .27 * math.sin(k * 1.256), .04), .022, DARK())
            POS.append(x)
    cyl("mid", (-5.4, -.6, .5), .2, 1.0, TRIM(), bev=.03); cyl("mid", (-5.4, -.6, 1.25), .17, .5, LIGHTG(), bev=.06)
    potted("mid", 5.4, -.6, 1.25)
    for x in (-3, 0, 3): box("mid", (1.8, .3, .08), (x, -3.0, 3.72), mat("Tube", (1, 1, 1), .4, emit=2.2), .02)
    box("bg", (.1, .1, .1), (0, 40, -5), DARK(), 0)
    potted("fg", -1.58, -5.5, 1.15)
    camera((0, -7.8, 1.6), (0, 0, 1.72), 28)
    area((-4, -4.5, 3.6), (0, -1, .8), 2.5, 200); area((4, -5, 3.6), (0, -1, .8), 2.5, 130)
    world((.75, .8, .88), .34)
    stand("maya_22", 0, -3.6, 1.7)
    for n, x, y in (("w1", -3.6, -2.9), ("w2", -1.9, -3.1), ("w3", 2.1, -3.0), ("w4", 3.8, -2.9)): stand(n, x, y, 1.75)
    POINTS.update({"wall": rect((-2.225, -.16, 3.4), (2.225, -.16, 1.3)), "screens": [rect((x - .43, -1.71, 1.46), (x + .43, -1.71, .94)) for x in POS]})

elif SCENE == "kitchen":
    room()
    cab = mat("Cab", hexc("#8a959f"), .6)
    for i in range(6):
        x = -4.6 + i * .95
        box("mid", (.93, .7, .88), (x, -.4, .44), cab, .02); box("mid", (.74, .04, .62), (x, -.77, .46), LIGHTG(), .03)
        cyl("mid", (x + .28, -.82, .68), .02, .14, METAL())
    box("mid", (5.8, .78, .07), (-2.25, -.42, .92), TRIM(), .02)
    for x in (-4.6, -3.65, -.3):
        box("mid", (.93, .42, .95), (x, -.24, 2.65), cab, .02); box("mid", (.74, .04, .72), (x, -.47, 2.65), LIGHTG(), .03)
    window("mid", -1.98, -.05, 2.2, 1.9, 1.3, GLASS())
    torus("mid", (-1.98, -.42, 1.1), .12, .02, METAL(), (0, math.pi / 2, 0)); box("mid", (.8, .45, .03), (-1.98, -.42, .965), METAL(), .01)
    box("mid", (.62, .42, .3), (-3.9, -.4, 1.1), METAL(), .07)
    for i in range(4): cyl("mid", (-3.1 + i * .2, -.3, 1.05), .07, .2 + .03 * i, [TRIM(), MIDG()][i % 2], bev=.02)
    cyl("mid", (-.5, -.4, 1.05), .13, .18, DARK()); torus("mid", (-.34, -.4, 1.08), .06, .014, DARK(), (math.pi / 2, 0, 0))
    box("mid", (1.25, .85, 2.35), (1.35, -.42, 1.18), LIGHTG(), .07); box("mid", (1.27, .02, .02), (1.35, -.86, 1.55), DARK(), 0)
    for z in (1.15, 1.9): cyl("mid", (.88, -.9, z), .022, .42, METAL())
    for i, (dx, z) in enumerate(((.2, 1.95), (-.1, 1.8), (.3, 1.7), (.1, 1.25))): box("mid", (.18, .01, .15), (1.35 + dx, -.86, z), [TRIM(), DARK()][i % 2], 0)
    frame(3.0, 2.35, .7, .9, LIGHTG()); frame(3.95, 2.35, .7, .9, MIDG())
    box("mid", (1.8, .5, .8), (3.5, -.4, .4), DWOOD(), .03); potted("mid", 3.1, -.4, .5) if False else None
    for i in range(6): box("mid", (.08, .25, .26 + .05 * (i % 3)), (3.0 + i * .1, -.4, .95), [DARK(), TRIM(), MIDG()][i % 3], .008)
    for x in (-1.1, 1.1):  # pendants
        cyl("mid", (x, -2.6, 3.2), .012, 1.0, DARK(), bev=0)
        bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=.3, radius2=.06, depth=.26, location=(x, -2.6, 2.62)); put(bpy.context.object, "mid").data.materials.append(DARK())
        sphere("mid", (x, -2.6, 2.5), (.09,) * 3, STREETLAMP(), 20)
    # bunting and balloons for the party at 65
    for i in range(17):
        x = -4.4 + i * .55; z = 3.32 - .32 * math.sin((i % 8.5) / 8.5 * math.pi)
        bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=.2, radius2=0, depth=.38, location=(x, -1.5, z), rotation=(math.pi, 0, math.pi / 2))
        put(bpy.context.object, "party").data.materials.append([TRIM(), DARK(), MIDG()][i % 3])
        if i: limb("party", (px, -1.5, pz + .19), (x, -1.5, z + .19), .008, DARK())
        px, pz = x, z
    for x, z, m in ((-4.5, 2.2, TRIM), (-4.15, 2.6, MIDG), (4.4, 2.35, TRIM), (4.05, 2.75, DARK)):
        sphere("party", (x, -2.0, z), (.25, .25, .31), m(), 32); limb("party", (x, -2.0, z - .3), (x + .03, -2.0, .9), .005, DARK())
    # the table, in front of whoever stands behind it
    box("fg", (4.6, 1.3, .09), (0, -4.2, .82), WOOD(), .04)
    for sx in (-1, 1): box("fg", (.12, .12, .8), (sx * 2.1, -4.7, .4), DWOOD(), .02)
    camera((0, -7.6, 1.6), (0, 0, 1.55), 28)
    area((-3.6, -4.2, 3.4), (.4, -1, .8), 2.0, 200); area((3.8, -6, 3.2), (0, -1, 1), 3, 85)
    world((.72, .76, .85), .34)
    stand("left", -1.15, -3.2, 1.66); stand("right", 1.15, -3.2, 1.76)
    POINTS.update({"table": rect((-2.3, -4.85, .865), (2.3, -3.55, .865)), "counter": screen((-.95, -.45, .96))})

elif SCENE == "ball":
    # one full turn of a packed snowball, rolled frame by frame
    bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=64, radius=1)
    o = bpy.context.object; smooth(o)
    m = mat("BallSnow", (.93, .95, .99), .8, sss=.2)
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    tc = nt.nodes.new("ShaderNodeTexCoord"); tex = nt.nodes.new("ShaderNodeTexNoise"); tex.inputs["Scale"].default_value = 4.5; tex.inputs["Detail"].default_value = 6
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .55; bp.inputs["Distance"].default_value = .25
    nt.links.new(tc.outputs["Object"], tex.inputs["Vector"]); nt.links.new(tex.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    o.data.materials.append(m)
    t = bpy.data.textures.new("lumps", "CLOUDS"); t.noise_scale = .55
    d = o.modifiers.new("L", "DISPLACE"); d.texture, d.strength, d.mid_level, d.texture_coords = t, .13, .5, "LOCAL"
    camera((0, -8, .5), (0, 0, 0), 105)
    area((-4, -5, 5), (0, 0, 0), 3, 620); area((4, -2, 1), (0, 0, 0), 3, 60)
    world((.6, .65, .75), .4)
    scene.render.resolution_x = scene.render.resolution_y = 760
    scene.cycles.samples = 12
    N = 30
    for i in range(N):
        o.rotation_euler = (0, -2 * math.pi * i / N, 0)
        scene.render.filepath = os.path.join(out_dir, f"ball_{i:02d}.png")
        bpy.ops.render.render(write_still=True)
    print("WROTE ball")

if SCENE != "ball":
    json.dump(POINTS, open(os.path.join(out_dir, f"{SCENE}_points.json"), "w"))
    if os.environ.get("NORENDER") != "1":
        for layer in LAYERS or SCENES[SCENE]:
            if layer not in COLL: continue
            for name, c in COLL.items(): c.hide_render = name != layer
            scene.render.filepath = os.path.join(out_dir, f"{SCENE}_{layer}.png")
            bpy.ops.render.render(write_still=True)
            print("WROTE", scene.render.filepath)
