"""Clean-3D plates for the style-frame test.

Run headless:  blender -b --python snow_scene.py -- <out_dir> <mode>
  mode "scene": full 16:9 plate, two snowballs on navy plinths (preset 1)
  mode "hero":  one big snowball, transparent background + shadow catcher (preset 4)
Renders on the CPU with Cycles (no GPU) to stay gentle on the laptop.
"""
import bpy, sys, math, os
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
out_dir, mode = argv[0], argv[1]

NAVY = (0x1E / 255, 0x2A / 255, 0x38 / 255)
ICE = (0.88, 0.93, 0.96)


def srgb_to_lin(c):
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)


bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

# ---------- render settings ----------
try:
    scene.render.engine = "CYCLES"
except TypeError as e:
    print("engine error", e)
scene.cycles.device = "CPU"
scene.cycles.samples = int(os.environ.get("SAMPLES", "160"))
scene.cycles.use_denoising = True
scene.render.resolution_x, scene.render.resolution_y = (1920, 1080) if mode == "scene" else (1400, 1400)
scene.render.resolution_percentage = int(os.environ.get("PCT", "100"))
scene.render.film_transparent = mode == "hero"
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGBA" if mode == "hero" else "RGB"
for vt in ("AgX", "Filmic"):
    try:
        scene.view_settings.view_transform = vt
        break
    except TypeError:
        pass
try:
    scene.view_settings.look = "AgX - Medium High Contrast" if scene.view_settings.view_transform == "AgX" else "None"
except TypeError:
    pass


# ---------- materials ----------
def principled(name, color, rough=0.55, sss=0.0, coat=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (*srgb_to_lin(color), 1)
    b.inputs["Roughness"].default_value = rough
    if sss and "Subsurface Weight" in b.inputs:
        b.inputs["Subsurface Weight"].default_value = sss
        b.inputs["Subsurface Radius"].default_value = (0.6, 0.8, 1.0)
        b.inputs["Subsurface Scale"].default_value = 0.08
    if coat and "Coat Weight" in b.inputs:
        b.inputs["Coat Weight"].default_value = coat
        b.inputs["Coat Roughness"].default_value = 0.25
    return m, b


def snow_material():
    m, b = principled("Snow", (0.97, 0.98, 1.0), rough=0.62, sss=0.35)
    nt = m.node_tree
    tex = nt.nodes.new("ShaderNodeTexNoise")
    tex.inputs["Scale"].default_value = 34.0
    tex.inputs["Detail"].default_value = 6.0
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.3
    bump.inputs["Distance"].default_value = 0.02
    nt.links.new(tex.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], b.inputs["Normal"])
    return m


snow = snow_material()
navy_mat, _ = principled("NavySatin", NAVY, rough=0.38, coat=0.4)
cyan_mat, cyan_b = principled("CyanGlow", (0.02, 0.75, 0.96), rough=0.3)
cyan_b.inputs["Emission Color"].default_value = (*srgb_to_lin((0.02, 0.75, 0.96)), 1)
cyan_b.inputs["Emission Strength"].default_value = 3.0
stage_mat, _ = principled("Stage", ICE, rough=0.8)


def obj_smooth(o):
    for p in o.data.polygons:
        p.use_smooth = True


def snowball(name, r, loc):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=r, location=loc)
    o = bpy.context.object
    o.name = name
    obj_smooth(o)
    o.data.materials.append(snow)
    return o


def plinth(name, r, h, loc):
    bpy.ops.mesh.primitive_cylinder_add(vertices=128, radius=r, depth=h, location=(loc[0], loc[1], h / 2))
    o = bpy.context.object
    o.name = name
    bev = o.modifiers.new("Bevel", "BEVEL")
    bev.width = 0.06
    bev.segments = 6
    bev.limit_method = "ANGLE"
    obj_smooth(o)
    o.data.materials.append(navy_mat)
    # thin cyan ring at the top edge: the one emissive brand accent
    bpy.ops.mesh.primitive_torus_add(major_radius=r - 0.02, minor_radius=0.018, location=(loc[0], loc[1], h - 0.01))
    ring = bpy.context.object
    ring.name = name + "_ring"
    obj_smooth(ring)
    ring.data.materials.append(cyan_mat)
    return o


# ---------- stage (seamless cyclorama) ----------
def cyclorama():
    bpy.ops.mesh.primitive_plane_add(size=1)
    o = bpy.context.object
    o.name = "Cyc"
    me = o.data
    import bmesh
    bm = bmesh.new()
    W, D, H, R, steps = 40.0, 14.0, 14.0, 4.0, 24
    prof = [(-D, 0.0), (0.0, 0.0)]
    for i in range(1, steps + 1):
        a = (math.pi / 2) * i / steps
        prof.append((R * math.sin(a), R - R * math.cos(a)))
    prof.append((R, H))
    rows = []
    for x in (-W / 2, W / 2):
        rows.append([bm.verts.new((x, y + 6.0, z)) for y, z in prof])
    for j in range(len(prof) - 1):
        bm.faces.new((rows[0][j], rows[1][j], rows[1][j + 1], rows[0][j + 1]))
    bm.to_mesh(me)
    bm.free()
    obj_smooth(o)
    me.materials.append(stage_mat)
    return o


if mode == "scene":
    cyclorama()
    plinth("PlinthMaya", 1.25, 0.55, (-1.55, 0.6, 0))
    plinth("PlinthDev", 1.25, 0.55, (1.55, 0.6, 0))
    snowball("Maya", 1.05, (-1.55, 0.6, 0.55 + 1.05))
    snowball("Dev", 0.98, (1.55, 0.6, 0.55 + 0.98))
    target = Vector((0, 0.6, 1.75))
    cam_loc = Vector((0, -12.5, 2.2))
    lens = 50
else:
    bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, 0))
    ground = bpy.context.object
    ground.is_shadow_catcher = True
    snowball("Hero", 1.0, (0, 0, 1.0))
    target = Vector((0, 0, 0.92))
    cam_loc = Vector((0, -5.6, 1.6))
    lens = 60

# ---------- camera ----------
bpy.ops.object.camera_add(location=cam_loc)
cam = bpy.context.object
cam.data.lens = lens
cam.rotation_euler = (target - cam_loc).to_track_quat("-Z", "Y").to_euler()
scene.camera = cam


# ---------- lights: soft studio ----------
def area(name, loc, size, energy, color=(1, 1, 1)):
    bpy.ops.object.light_add(type="AREA", location=loc)
    l = bpy.context.object
    l.name = name
    l.data.shape = "DISK"
    l.data.size = size
    l.data.energy = energy
    l.data.color = color
    l.rotation_euler = (target - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return l


area("Key", (-4.5, -4.0, 6.5), 6.0, 1400, (1.0, 0.97, 0.93))
area("Fill", (5.5, -5.0, 2.5), 7.0, 380, (0.85, 0.92, 1.0))
area("Rim", (0.0, 5.0, 4.5), 4.0, 700, (0.75, 0.9, 1.0))

world = bpy.data.worlds.new("World")
scene.world = world
world.use_nodes = True
bg = next(n for n in world.node_tree.nodes if n.type == "BACKGROUND")
bg.inputs["Color"].default_value = (*srgb_to_lin((0.80, 0.87, 0.92)), 1)
bg.inputs["Strength"].default_value = 0.35

out = f"{out_dir}/clean3d_{mode}.png"
scene.render.filepath = out
bpy.ops.render.render(write_still=True)
print("WROTE", out)
