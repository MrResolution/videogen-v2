"""Ep02 "The Letter": 3D places. Reuses the episode 1 set kit, so both episodes share one look.

  blender -b --python scenes.py -- <out_dir> <scene> [layer ...]      scenes: night, door, marks_day, marks_night, market
Env: SAMPLES (24), PCT (100). Writes <scene>_<layer>.png and <scene>_points.json.
"""
import os
KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../ep01-the-snowball/build/full")
_s = open(os.path.join(KIT, "scenes.py")).read().split("SCENES = {")[0]
exec(compile(_s.replace("os.path.dirname(os.path.abspath(__file__))", repr(os.path.abspath(KIT)), 1), "kit.py", "exec"))

SCENES = {"night": ["hall", "room", "table"], "door": ["hall", "room", "boxes"], "marks_day": ["hall", "room"], "marks_night": ["hall", "room"], "market": ["bg", "mid", "crates", "toms"],
          "street": ["bg", "mid", "fg"], "house": ["bg", "mid", "boxes"], "hallway": ["hall", "room"], "morning": ["hall", "room", "table"], "birthday": ["party"]}
SCENE = argv[1]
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


if SCENE == "street":
    town(True); W = []
    for k, (cx, tone, h) in enumerate(((-13.4, "#6b4438", 5.4), (-9.0, "#7d5140", 5.8), (-4.5, "#6f4a41", 5.5), (0, "#83543f", 5.8), (4.5, "#6a463c", 5.4), (9.0, "#7a4e3f", 5.9), (13.4, "#704a3e", 5.5))): W.append(brick(cx, tone=tone, h=h))
    for x in (-6.75, 6.75): pole(x)
    for s in (-.85, 0, .85): limb("mid", (-30, -4.6, 7.2), (30, -4.6, 7.2), .012, DARK()) if s == 0 else limb("mid", (-30, -4.6 + s * .1, 7.05), (30, -4.6 + s * .1, 7.05), .012, DARK())
    cyl("mid", (2.25, -3.5, 2.0), .05, 4.0, POST()); sphere("mid", (2.25, -3.5, 4.15), (.17, .17, .22), STREETLAMP(), 24); light((2.25, -3.7, 3.9), 260, .15)
    for x, c in ((-9.5, "#39424d"), (8.4, "#4a525b")):   # parked cars under snow
        box("mid", (3.6, 1.55, .75), (x, -6.2, .62), mat("Car" + c, hexc(c), .4), .2); box("mid", (2.0, 1.4, .62), (x + .1, -6.2, 1.2), mat("Car" + c, hexc(c), .4), .22); box("mid", (2.05, 1.45, .16), (x + .1, -6.2, 1.55), SNOW(), .07); box("mid", (1.0, 1.5, .1), (x - 1.35, -6.2, 1.02), SNOW(), .04)
        for s in (-1.1, 1.1): cyl("mid", (x + s, -6.98, .34), .34, .2, DARK(), (math.pi / 2, 0, 0))
    mound("fg", (-3.6, -15, -.1), (2.4, 1.0, .95)); mound("fg", (3.9, -15.2, -.15), (2.2, 1.0, .85)); pine("fg", (-4.1, -13.6, -.3), 4.6)
    sun(.55, (.55, .68, 1), 42, 25); world((.2, .28, .5), .32)
    camera((0, -19.5, 2.4), (0, 0, 3.45), 30)
    POINTS["windows"] = [[rect((x - ww / 2, y, z + hh / 2), (x + ww / 2, y, z - hh / 2)) for x, y, z, ww, hh in w] for w in W]; POINTS["doors"] = [screen((cx + 1.02, -.2, 1.2)) for cx in (-13.4, -9, -4.5, 0, 4.5, 9, 13.4)]
elif SCENE == "house":
    town(False)
    for cx, tone, h in ((-9.4, "#6f4a41", 5.5), (-4.7, "#7d5140", 5.8), (0, "#8a5a45", 5.7), (4.7, "#6a463c", 5.4), (9.4, "#7a4e3f", 5.9)): brick(cx, tone=tone, h=h, night=False)
    pole(-7.1); footprints(((1.0, -3.6), (1.05, -1.9)), 7)
    for x, y, z, s in ((-1.05, -1.15, .62, (.62, .5, .5)), (-.98, -1.12, 1.08, (.48, .42, .4)), (-.42, -1.2, .56, (.46, .42, .38)), (2.35, -2.3, .33, (.8, .62, .6)), (2.4, -2.3, .86, (.6, .5, .42)), (2.95, -2.7, .24, (.5, .46, .44))):
        box("boxes", s, (x, y, z), CARDB(), .012); box("boxes", (.06, s[1] + .01, s[2] + .008), (x, y, z), mat("Tape", hexc("#cbb591"), .6), .002)
    sun(3.0, (1, .95, .86), 34, -38); world((.72, .8, .95), .75)
    camera((.35, -10.6, 1.75), (.35, 0, 2.95), 30); stand("nadia", 1.0, -3.0, 1.68); stand("dad", -1.7, -3.1, 1.74); POINTS["door"] = screen((1.02, -.2, 1.4))
elif SCENE == "hallway":
    kitchen(True); light((-1.2, -1.9, 2.0), 40, .12); light((DX + .7, 1.1, 2.4), 85, .15); area((-2.2, -4.2, 2.2), (.8, 0, 1), 1.6, 9); world((.3, .38, .6), .12)
    camera((.88, -4.15, 1.12), (.88, 0, 1.06), 32); frame_points(); stand("sofia8", DX - .02, -.1, 1.29); POINTS["stairs"] = [screen((DX - .55 + i * .24, 1.5, .23 + i * .2)) for i in range(9)]
elif SCENE == "morning":
    kitchen(False)
    box("table", (2.5, 1.05, .07), (-.75, -2.75, .76), WOOD(), .03)
    for sx in (-1, 1): box("table", (.09, .09, .74), (-.75 + sx * 1.1, -3.15, .37), DWOOD(), .015)
    cyl("table", (.12, -2.55, .85), .05, .11, TRIM(), bev=.012); torus("table", (.185, -2.55, .85), .03, .009, TRIM(), (math.pi / 2, 0, 0))
    cyl("room", (-.75, -2.3, 2.62), .01, .8, DARK(), bev=0)
    bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=.27, radius2=.05, depth=.22, location=(-.75, -2.3, 2.16)); put(bpy.context.object, "room").data.materials.append(DARK())
    area((-2.1, -1.3, 2.2), (.2, -2.6, .7), 1.1, 105); area((-3.4, -4.6, 2.6), (.4, -.4, 1), 2.2, 120); light((DX + .3, 1.0, 2.5), 55, .4, (1, .95, .86)); world((.8, .84, .92), .4)
    camera((.12, -5.55, 1.42), (.3, 0, 1.28), 29); frame_points()
elif SCENE == "birthday":
    kitchen(False); px = None
    for i in range(16):
        x = -1.6 + i * .33; z = 2.06 - .17 * math.sin((i % 7.5) / 7.5 * math.pi)
        bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=.115, radius2=0, depth=.22, location=(x, -.35, z), rotation=(math.pi, 0, math.pi / 2)); put(bpy.context.object, "party").data.materials.append([TRIM(), DARK(), MIDG()][i % 3])
        if px is not None: limb("party", (px, -.35, pz + .11), (x, -.35, z + .11), .006, DARK())
        px, pz = x, z
    for x, z, m in ((-.62, 1.62, TRIM), (-.36, 1.78, MIDG), (-.84, 1.86, DARK)): sphere("party", (x, -.7, z), (.16, .16, .2), m(), 32); limb("party", (x, -.7, z - .2), (x + .05, -.7, .95), .004, DARK())
    cyl("party", (-.72, -.42, .98), .17, .1, TRIM(), bev=.015); cyl("party", (-.72, -.42, 1.075), .12, .09, TRIM(), bev=.015)
    for i in range(5): cyl("party", (-.72 + .07 * math.cos(i * 1.257), -.42 + .07 * math.sin(i * 1.257), 1.16), .008, .08, DARK(), bev=0); sphere("party", (-.72 + .07 * math.cos(i * 1.257), -.42 + .07 * math.sin(i * 1.257), 1.215), (.011, .011, .02), STREETLAMP(), 10)
    area((-3.4, -3.6, 2.7), (.6, -.2, .9), 2.2, 210); world((.8, .82, .88), .42); camera((.88, -4.15, 1.12), (.88, 0, 1.06), 32)
elif SCENE == "night":
    kitchen(True)
    box("table", (2.5, 1.05, .07), (-.75, -2.75, .76), WOOD(), .03)
    for sx in (-1, 1): box("table", (.09, .09, .74), (-.75 + sx * 1.1, -3.15, .37), DWOOD(), .015)
    cyl("table", (.12, -2.55, .85), .05, .11, TRIM(), bev=.012); torus("table", (.185, -2.55, .85), .03, .009, TRIM(), (math.pi / 2, 0, 0))
    box("table", (.3, .21, .006), (-1.45, -2.7, .80), PAPERW(), 0)   # the torn envelope
    # pendant over the table
    cyl("room", (-.75, -2.3, 2.62), .01, .8, DARK(), bev=0)
    bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=.27, radius2=.05, depth=.22, location=(-.75, -2.3, 2.16)); put(bpy.context.object, "room").data.materials.append(DARK())
    sphere("room", (-.75, -2.3, 2.07), (.075,) * 3, STREETLAMP(), 20)
    light((-.75, -2.35, 1.98), 62, .1); light((DX + .7, 1.1, 2.3), 48, .15); area((-3.2, -5, 2.6), (0, -.5, 1), 2.5, 12)
    world((.3, .38, .6), .1)
    camera((.12, -5.55, 1.42), (.3, 0, 1.28), 29)
    stand("nadia", -.72, -2.1, 1.5); frame_points()
    POINTS["table"] = rect((-2.0, -3.27, .795), (.5, -2.23, .795)); POINTS["lamp"] = screen((-.75, -2.3, 2.07)); POINTS["letter"] = screen((-.62, -2.85, .8))
elif SCENE == "door":
    kitchen(False)
    for x, y, z, s in ((-.95, -1.5, .27, (.8, .6, .54)), (-.98, -1.52, .75, (.66, .52, .42)), (-.35, -1.75, .2, (.52, .5, .4)), (2.85, -1.25, .3, (.75, .6, .6)), (2.8, -1.25, .8, (.55, .5, .38)), (.12, -1.3, .27, (.74, .56, .54)), (.09, -1.31, .75, (.66, .5, .42)), (.13, -1.3, 1.04, (.5, .42, .16))):
        box("boxes", s, (x, y, z), CARDB(), .012); box("boxes", (.07, s[1] + .01, s[2] + .008), (x, y, z), mat("Tape", hexc("#cbb591"), .6), .002)
    area((-3.4, -3.6, 2.7), (.6, -.2, .9), 2.2, 210); area((3, -5, 2.4), (1, 0, 1), 3, 45); light((DX + .3, 1.0, 2.5), 70, .4, (1, .95, .86))
    world((.8, .82, .88), .42)
    camera((.88, -4.15, 1.12), (.88, 0, 1.06), 32)
    stand("sofia", JX, -.32, .95); stand("sofia8", JX, -.32, 1.29); stand("dad", .3, -.62, 1.74); frame_points()
elif SCENE.startswith("marks"):
    n = SCENE.endswith("night"); kitchen(n)
    if n: light((-1.0, -2.0, 1.9), 34, .1); light((DX + .7, 1.1, 2.3), 42, .15); world((.3, .38, .6), .1)
    else: area((-2.6, -2.8, 2.4), (JX, 0, 1.1), 1.4, 95); light((DX + .3, 1.0, 2.4), 60, .4, (1, .95, .86)); world((.8, .82, .88), .42)
    camera((JX + .06, -1.75, 1.13), (JX + .06, 0, 1.12), 52); frame_points()
elif SCENE == "market":
    # an old covered market: iron columns, high windows, bulbs, other stalls behind
    box("bg", (40, 20, .1), (0, 5, -.05), mat("Concrete", hexc("#8f9498"), .85), 0); box("bg", (40, .2, 7), (0, 12, 3.5), mat("Brick", hexc("#6e7378"), .9), 0)
    for i in range(9): window("bg", -12 + i * 3, 11.85, 4.4, 1.7, 2.1, GLASS(), curtains=False)
    for i in range(5): cyl("bg", (-8 + i * 4, 8.6, 3), .11, 6, DARK()); box("bg", (4, .16, .2), (-6 + i * 4, 8.6, 5.3), DARK(), .01)
    for k, x in enumerate((-6.2, -2.9, 3.0, 6.3)):
        for j in range(8): box("bg", (.33, 1.5, .05), (x - 1.16 + j * .33, 7.2, 2.5), [TRIM(), MIDG()][(j + k) % 2], .01, )
        box("bg", (2.6, .9, .85), (x, 7.2, .43), DWOOD(), .02)
        for s in (-1, 1): cyl("bg", (x + s * 1.2, 6.6, 1.25), .035, 2.5, WOOD(), v=12)
        for j in range(16): sphere("bg", (x - 1.1 + (j % 8) * .31, 6.95 + (j // 8) * .35, .95), (.15, .15, .13), [LIGHTG(), MIDG(), DARK()][(j + k) % 3], 16)
    for i in range(22):
        x = -7 + i * .68; sphere("bg", (x, 4.6, 3.35 - .28 * abs(math.sin(i * .52))), (.055,) * 3, STREETLAMP(), 14)
    # Dad's stall: striped awning, posts, a hanging scale, his stool
    for j in range(12):
        o = box("mid", (.34, 1.7, .04), (-1.87 + j * .34, 1.2, 2.72), [TRIM(), DARK()][j % 2], .008); o.rotation_euler = (.24, 0, 0)
        box("mid", (.34, .03, .24), (-1.87 + j * .34, .36, 2.41), [TRIM(), DARK()][j % 2], .01)
    for s in (-1, 1): cyl("mid", (s * 1.98, .5, 1.3), .04, 2.6, WOOD())
    limb("mid", (-1.98, .45, 2.3), (1.98, .45, 2.3), .02, DWOOD())
    cyl("mid", (1.25, .45, 2.12), .008, .3, METAL(), bev=0); cyl("mid", (1.25, .4, 1.9), .15, .06, TRIM(), (math.pi / 2, 0, 0)); limb("mid", (1.25, .36, 1.9), (1.32, .36, 1.97), .008, DARK())
    for a in (-1, 0, 1): limb("mid", (1.25, .45, 1.76), (1.25 + a * .17, .45, 1.45), .005, METAL())
    cyl("mid", (1.25, .45, 1.43), .2, .035, METAL())
    cyl("mid", (-.05, 1.05, 1.14), .2, .06, WOOD())
    sphere("mid", (-.05, 1.03, 1.22), (.17, .19, .075), MIDG(), 32); sphere("mid", (-.05, .88, 1.195), (.13, .12, .025), DARK(), 32)  # his cap
    for a in range(4): limb("mid", (-.05 + .12 * math.cos(a * 1.57 + .78), 1.05 + .12 * math.sin(a * 1.57 + .78), 1.12), (-.05 + .22 * math.cos(a * 1.57 + .78), 1.05 + .22 * math.sin(a * 1.57 + .78), 0), .022, DWOOD())
    box("crates", (4.1, 1.0, .5), (0, -.35, .25), DWOOD(), .02)
    for i in range(4):
        x = -1.5 + i * 1.0
        for yy, zz in ((-.82, .6), (-.0, .86)):
            b = box("crates", (.94, .025, .2), (x, yy, zz), WOOD(), .006)
        for s in (-1, 1): b = box("crates", (.025, .86, .2), (x + s * .465, -.41, .73), WOOD(), .006); b.rotation_euler = (.31, 0, 0)
        for r in range(4):
            for c in range(5):
                px_, py_ = x - .36 + c * .18 + (r % 2) * .05 + random.uniform(-.015, .015), -.72 + r * .2
                sphere("toms", (px_, py_, .68 + (py_ + .72) * .31 + random.uniform(0, .03)), (.095, .095, .082), mat("Tomato", (.75, .1, .06), .32), 24)
                if (r * 5 + c + i) % 2 == 0: sphere("toms", (px_ + .01, py_ - .01, .765 + (py_ + .72) * .31), (.03, .03, .008), PINE(), 8)
    area((-3, -4, 4), (0, 0, 1.1), 2.5, 330); area((3.5, 6, 6), (0, 7, 0), 5, 500); light((0, .3, 2.25), 45, .15)
    world((.8, .82, .88), .5)
    camera((0, -5.0, 1.55), (0, 0, 1.42), 32)
    stand("dad", -.05, .75, 1.74); POINTS["stool"] = screen((-.05, 1.05, 1.2)); POINTS["crate_top"] = screen((0, .1, .98))

json.dump(POINTS, open(os.path.join(out_dir, f"{SCENE}_points.json"), "w"))
for layer in LAYERS or SCENES[SCENE]:
    for name, c in COLL.items(): c.hide_render = name != layer
    scene.render.filepath = os.path.join(out_dir, f"{SCENE}_{layer}.png"); bpy.ops.render.render(write_still=True); print("WROTE", layer)
