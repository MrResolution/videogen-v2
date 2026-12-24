# Directing a clean 3D look

"Clean 3D" means simple forms, soft light, considered materials and lots of breathing room: premium, calm and readable. It isn't photoreal clutter, and it isn't voxel, blocky low-poly or noisy clay unless the look bible chooses one on purpose.

Use 3D where depth adds meaning: objects that can be turned and examined, worlds that can be moved through, physical metaphors (a growing stack, a rolling ball, a building) and scale. Use 2D where flat clarity wins: text, charts and diagrams. Mixing them is fine if the rules below hold in both.

## The look, as rules for the animator

### Forms
- Use simple primitive-based shapes with **rounded, bevelled edges**. A small, consistent bevel catches light and makes objects feel made rather than computer-default. Sharp, unbevelled edges read as cheap.
- Use a consistent shape language across all objects, either soft and rounded or crisp and architectural.
- Keep detail low and readable. One clear silhouette beats ten small details, and the silhouette should be recognisable in a small thumbnail.
- Keep a consistent scale system: decide what one unit is and keep relative sizes believable unless scale itself is the metaphor.

### Materials
- Use matte or satin finishes by default (moderate roughness). High gloss and chrome are for hero accents only.
- Keep a **small material library**, for example a base matte, a soft plastic, a frosted or translucent glass for "precious" items, and one emissive accent. Reuse it everywhere.
- Colours come from the look bible palette, not per-object picks. A brand accent can be the one emissive or glossy material.
- Use subtle surface variation, such as a gentle gradient or a fine grain, to avoid flat "default render" surfaces, but no busy textures.

### Light
- Use a **soft studio setup**: a large, soft key light, gentle fill and a rim or back light to separate subjects from the background. An environment map (a studio-style HDRI) gives soft reflections.
- Make soft **contact shadows and ambient occlusion** non-negotiable, because they ground objects. Floating objects without contact shadows look fake.
- Keep a consistent key direction across shots, and change it only on purpose for an emotional shift.
- Shift the mood with colour temperature and intensity along the arc, not by changing the whole setup.

### Environment
- Use a seamless backdrop (an infinite cyclorama) or a simple stage, with a gentle gradient toward the edges to frame the subject.
- Fog or atmospheric falloff adds depth on wide shots.
- Keep backgrounds calm and lower in contrast than the subject.

### Camera
- Use a consistent focal-length range (normal to slightly long reads premium and product-like).
- Use depth of field sparingly to isolate a hero object, and keep text and key data sharp.
- Use slow, eased, motivated moves: push-ins, gentle orbits and cranes. No restless drifting.
- Compose for text: leave clean negative space where overlays will go.

### Motion in 3D
- Things have weight. Ease in and out, small settles and overshoot only if the tone is playful.
- Physical metaphors should behave physically, with a ball that rolls, a stack that settles and a plant that grows from its base.
- Loop secondary motion (a gentle float or a slow rotation) only on idle objects, never on the subject the viewer is reading.

### Render finish
- Use a gentle bloom on emissive accents only.
- Add a subtle film grain to unify 3D and 2D elements and avoid colour banding.
- Use mild tone mapping. Don't crush the blacks or clip the highlights.
- Grade 3D renders and 2D overlays together so they sit in one world.

## Consistency system

- **Build a 3D asset kit once:** the recurring objects, characters, the stage and the material library. Every shot reuses it.
- **Make a lighting rig preset** that every scene starts from.
- **Keep camera presets** for the recurring framings (hero, wide, top-down).
- **Write a style frame spec:** before production, specify or render 2 or 3 key frames (the key image, an explanation frame, the end card). Every other shot is checked against them.

## Tools (choose by pipeline)

| Pipeline | Typical tool |
|---|---|
| Code-driven video (Remotion or a web stack) | three.js or React Three Fiber inside the composition |
| Pre-rendered hero shots | Blender (Eevee for speed, Cycles for final quality), exported as image sequences |
| Single generated objects | A 3D model generation or asset library, then lit and placed by the rules above |

Whatever the tool, the rules above are the brief. Name the tool in the handoff, and state the frame rate and resolution the renders must match.

## Common failure signs, and their fixes

| You see | Fix |
|---|---|
| Objects look pasted on | Add contact shadows and AO, and match the light direction |
| Looks like a default render | Add a bevel, roughness variation, a rim light and grain |
| Busy, cheap or toy-chest look | Use fewer objects, fewer colours and more negative space |
| Shots feel unrelated | Re-use the lighting rig, material library and camera presets |
| Floaty, weightless motion | Ease, settle, and scale motion speed to object size |
| Text hard to read over 3D | Leave clean negative space, reduce DOF, add a subtle backing panel |
