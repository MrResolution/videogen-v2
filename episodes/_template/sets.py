"""The 3D places of this episode:  engine/render_sets.sh episodes/<this folder> street   (add SAMPLES=8 PCT=35 for a preview)
Helpers come from engine/blender/setkit.py. More worked places: episodes/ep02-the-letter/build/scenes.py and episodes/ep01-the-snowball/build/full/scenes.py."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../engine/blender"))
from setkit import *

SCENES = {"street": ["bg", "mid", "fg"]}

if SCENE == "street":
    town(True)
    for cx, tone, h in ((-4.7, "#7d5140", 5.8), (0, "#83543f", 5.6), (4.7, "#6a463c", 5.4)):
        W = brick(cx, tone=tone, h=h)
        if cx == 0: front = W[2]
    pole(-7.0); light((2.4, -3.4, 3.4), 160, .15)
    mound("fg", (-3.0, -10.4, -.1), (2.0, .9, .8)); pine("fg", (-3.9, -9.6, -.3), 4.2)
    sun(.55, (.55, .68, 1), 42, 25); world((.2, .28, .5), .32)
    camera((.2, -14.0, 1.9), (.2, 0, 2.9), 32)          # the camera first, then anything that measures the screen
    x, y, z, w, h = front
    POINTS["window"] = rect((x - w / 2, y, z + h / 2), (x + w / 2, y, z - h / 2)); stand("person", -1.5, -3.6, 1.68)

render(SCENES)
