# Blender pipeline: 3D places as depth layers

## Contents
1. Running Blender headless
2. Building a location
3. Materials
4. Light
5. Camera and depth layers
6. Exporting screen positions
7. Preview, then the full render
8. Problems already hit, and their fixes

---

## 1. Running Blender headless

Sets live in the episode's `sets.py` and use `engine/blender/setkit.py` (materials, `box`, `cyl`, `prism`, `pine`, `brick`, `kitchen`, `room`, `town`, light and camera). `engine/render_sets.sh` finds Blender, runs it and reports the layers.

```bash
# Quick preview: about a minute
SAMPLES=8 PCT=35 engine/render_sets.sh episodes/ep03-slug street
# Full quality (24 samples), in the background
engine/render_sets.sh episodes/ep03-slug street
# Then always
python3 engine/bake.py episodes/ep03-slug
```

- Made with Blender 5.3. Blender 4.2 LTS builds ep01's sets with identical positions.
- Judge the **baked** black-and-white image, not the colour render.
- Look at `episodes/ep02-the-letter/build/scenes.py` for ten finished places.

## 2. Building a location

Build from primitives, like a premium miniature set:
- **Boxes with a bevel modifier** for walls, steps, fences and furniture (width 0.02 to 0.06, 3 segments). A sharp unbevelled edge looks cheap.
- **A bmesh prism** for gabled roofs. Add a second, slightly smaller white prism on top as a snow cap.
- **Stacked cones** for pine trees, with smaller white cones on each tier for snow.
- **Squashed UV spheres** for snowbanks, hills and bushes.
- **One large subdivided plane** for the ground. Put roads and paths on it as very thin boxes.
- Give the scene detail at three distances: far (treeline, hills), middle (the subject and its props) and near (a snowbank or branch that frames the shot).
- Add lived-in detail that keeps the background interesting: lit windows, a chimney, a fence, a streetlamp, tyre tracks, drifts. Keep it calm and lower in contrast than the subject.
- Use real-world scale in metres (a door is about 2.1 m, a house about 6 m wide). Consistent scale is what makes separate scenes feel like one world.
- Add new kit pieces to `engine/blender/setkit.py`, so every location is built from the same parts.

## 3. Materials

Use a small shared library, created once and reused by name:

| Material | Settings |
|---|---|
| Snow | near-white, roughness 0.7, subsurface 0.25, noise bump 0.25 |
| Wall or body | the palette colour, roughness 0.75 |
| Trim | off-white, roughness 0.6 |
| Accent | brand navy `#1E2A38`, roughness 0.4 to 0.45 |
| Foliage | deep green `#2c4a45`, roughness 0.8 |
| Warm window | **saturated orange `(1.0, 0.48, 0.16)`, emission strength about 2.6** |
| Lamp (off) | pale cream. The glow is added in Remotion |
| Brand glow | cyan `#05BFF6` emission, for brand moments only |

Look up shader nodes by type, not by name: `next(n for n in nodes if n.type == "BSDF_PRINCIPLED")`. Convert hex or sRGB colours to linear before setting them.

## 4. Light

- **Day or studio:** a large soft area key (about 6 m disc), a cool fill, a rim light from behind, and a soft world colour at about 0.35 strength.
- **Dusk or night:** a low cool sun (energy about 0.45, colour `(0.62, 0.74, 1.0)`), a world colour of `(0.34, 0.44, 0.66)` at 0.38 strength, a warm point light at each streetlamp, and a soft warm area light in front of each lit window to spill onto the snow.
- Keep one lighting recipe per time of day and reuse it in every location, so the scenes match.
- Contact shadows come free with Cycles. Floating objects mean the geometry doesn't touch the ground.

## 5. Camera and depth layers

- Eye level is about 1.6 to 2 m. Use a 28 to 35 mm lens for places and 50 to 60 mm for objects. Aim with `(target - cam).to_track_quat("-Z", "Y")`.
- **Overscan:** render at `1920×1.15` by `1080×1.15` (2208×1242), which keeps the picture sharp during a push. `Depth` hides the edges.
- **Layers:** put objects in collections named `bg`, `mid` and `fg`. For each layer, hide the other collections (`collection.hide_render`) and render a transparent PNG (`film_transparent = True`, RGBA).
  - Keep lights in the scene's master collection, so they light every layer.
  - The ground belongs in `mid`. It covers the bottom of `bg`, which hides the bases of far objects naturally.
  - Leave the sky transparent. Remotion paints it with a CSS gradient, which is cheaper and easier to adjust.
- Choose the layer split by distance from the camera: very far (more than about 40 m) is `bg`, the subject and its surroundings are `mid`, and anything within about 8 m of the camera is `fg`.

## 6. Exporting screen positions

For anything Remotion animates on top (lamp glows, windows, where a number lands):

```python
from bpy_extras.object_utils import world_to_camera_view
p = world_to_camera_view(scene, cam, Vector((x, y, z)))
pos = [p.x, 1 - p.y]   # fractions of the frame, top-left origin
```

`setkit` has `screen()`, `rect()` and `stand()` for this. Save them in `POINTS`; `render()` writes `<scene>_points.json`, and `story.tsx` imports it. They're fractions of the frame, so they stay valid at any resolution and overscan.

## 7. Preview, then the full render

1. Render the preview, bake it, and check a still with `npm run stills`. **Look at the image.**
2. Fix framing, light and detail. Usually two or three rounds are enough.
3. Start the full render in the background and write the shots while it runs.

## 8. Problems already hit, and their fixes

| Problem | Fix |
|---|---|
| The script "could not be opened" | Use `engine/render_sets.sh`, which passes absolute paths. The Flatpak sandbox breaks relative ones |
| Warm windows render pale pink or white | AgX desaturates very bright emission. Use a saturated orange at a low emission strength (about 2.6) |
| The frame is too tight, with no room around the subject | Pull the camera back so the subject fills about 50 to 55% of the width, and add near-camera `fg` pieces for depth |
| The facade is washed out and flat | Lower the window spill lights, darken the wall colour, and lower the world strength |
| A transparent cutout shows hard grey edges from the shadow catcher | Mask it in Remotion with a radial `maskImage`, or crop the shadow-catcher plane |
| The render is slow | Use fewer samples with denoising (40 is fine for layers), render on the CPU in the background, and render places as layers instead of every frame |
| Light glows drift off the lamps | Put the glows *inside* the same layer container as the image, so they move with it |
