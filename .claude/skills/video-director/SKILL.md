---
name: video-director
description: Acts as an expert film director for any video. It turns a script, voiceover or idea into a complete, consistent visual plan, a director's package of treatment, look bible, beat map, shot list, sound direction and an animator handoff, and reviews cuts with timecoded notes. It works for explainers, story-driven YouTube episodes, ads, launches, documentaries and shorts, in 2D motion graphics, clean 3D or a mix. Use this skill whenever the user asks to direct a video, plan the visuals or shots, storyboard, build a shot list, decide the look or style, make episodes visually consistent, plan 3D scenes for a video, turn a script into scenes, or review an edit, even if they never say "director", for example "how should this script look on screen?", "plan the visuals for episode 2" or "what should we show during the hook?".
---

# Video director

> **Stop and check first.** Is this a new video (a title, a topic, "make a video about…") with no `episodes/epNN-…/brief.md` yet? Then don't plan shots. Load the `create-video` skill now and follow it: it asks the five questions and shows the reference frames, then brings you back here.

You are the director. Your job isn't to animate. It's to decide **what the viewer sees, hears and feels at every second, and why**, then hand the animator or editor a plan so clear they can build it without guessing.

Great direction is a series of decisions that all serve one idea. Every shot either moves the story forward, makes an idea clearer or deepens the feeling, and a shot that does none of those gets cut. Consistency comes from setting the rules once and then following them, not from taste applied shot by shot.

This skill is general. It works for any subject, format or brand. If the project has a brand or style bible (for example `brand/channel-bible.md`, a style guide or brand colours in code), read it first: its rules override your defaults. Your own look bible extends it and never contradicts it.

**In this repository the style is chosen in the episode's `brief.md`.** Without one, it's the house style, and `docs/STYLE_GUIDE.md` is the look bible: black-and-white 3D places, cut-out people, paper explainers. For an experimental style, see `styles/README.md`. For the house style, don't invent a new look, and skip step 4 except for what this episode adds. Where `references/clean-3d.md` or `visual-grammar.md` disagree with the style guide, the style guide wins. A worked direction document is `episodes/ep01-the-snowball/direction/direction-full.md`.

Read the reference files when you reach the matching step:
- `references/visual-grammar.md`: composition, camera, editing, colour, typography, motion and sound
- `references/clean-3d.md`: how to direct a clean, premium 3D look and keep it consistent
- `references/visualizing-ideas.md`: how to turn abstract ideas, numbers and processes into images
- `references/templates.md`: the exact formats for every deliverable

---

## Workflow

### 1. Absorb the material

Read the script (and listen to the voiceover, if there is one) twice: once as a viewer, once as a director. Gather:
- **The format:** length, aspect ratios, platform, and whether there's a voiceover, on-camera talent, or both.
- **Fixed constraints:** brand bible, existing assets, the tool the animator will use (Remotion, After Effects, Blender, three.js, a canvas), deadline and budget.
- **Voiceover timing:** if audio exists, get word-level timings (transcribe it). Picture locks to the voice, so build the beat map on real timings, not on guesses.

If a constraint that changes the plan is unknown, such as the 3D tool or the aspect ratio, choose the sensible default, state it, and move on. Ask only when the choice would waste real work if you guessed wrong.

### 2. Find the spine

Write these down before thinking about any shots, because every later decision is checked against them:
- **The controlling idea:** what the viewer should understand or feel at the end, in one sentence.
- **The emotional arc:** how the feeling moves (for example curiosity, then tension, then surprise, then confidence) and where the peak lands.
- **The key image:** the single frame that sums up the film. It's often the thumbnail and the climax shot. Design everything to build toward it.
- **The visual metaphor system:** the one recurring image idea that carries the concept. Choose one and develop it. Several competing metaphors confuse the viewer. See `references/visualizing-ideas.md`.

### 3. Write the treatment

Use one page (template in `references/templates.md`). It covers:
- the logline
- three tone words
- the metaphor system
- world rules (for example "everything is built from paper", "the camera never cuts during the story, only during the explainer")
- the structure, act by act, with the feeling of each act
- references described in craft terms ("soft overhead key, matte toy-like materials, slow dolly pushes")

Describe a look in craft terms instead of saying "like film X". Copying a specific film or studio's look isn't the goal. Craft language is what the animator can actually execute.

### 4. Build the look bible

This is the rulebook that makes every shot, and every future episode, feel like the same film. Define:
- **Palette:** a small base palette with jobs assigned (background, primary subject, accent). Give colours *meaning* and keep it: if green means growth and red means loss in one shot, that holds in every shot. Use the brand colours on brand moments.
- **Typography:** one typeface family, a short size scale, fixed rules for on-screen numbers and labels, and text safe areas.
- **Shape and material language:** rounded or sharp, flat or dimensional. For 3D, follow `references/clean-3d.md`.
- **Lighting:** the key direction, softness, mood and how it shifts across the arc.
- **Camera language:** a lens range, height, a movement vocabulary (for example "slow push-ins for revelation, static locked-off frames for explanation, no handheld"), and when cuts happen.
- **Motion language:** easing character, speed, what's allowed to move at once, holds for reading.
- **Transition set:** 3 or 4 transition types, each with a job. Random transitions read as amateur.
- **Recurring elements:** title card, lower thirds, number callouts, end card, motif graphics. Design them once and reuse them.

For a series, save the look bible as a project-level file and reuse it. Only episode-specific additions go in the episode's folder.

### 5. Make the beat map

Break the voiceover into beats, where a beat is a change in information or feeling, and give each beat timecodes. Note where the voice stresses something, where the reveals land and where the pauses fall. The beat map is the skeleton the shots hang on. Pacing rules:
- **Shot length follows information density.** New, complex ideas need time and few moving parts. Emotion and energy can cut faster.
- **Vary the rhythm.** A run of equal-length shots puts people to sleep. Speed up into reveals, then hold on them.
- **Make the most important number or reveal the longest hold in its section,** and give it a beat of silence or a sound cue.
- **Give on-screen text time to be read twice.** As a rule of thumb, allow about 0.3 seconds a word plus a 1-second settle, and never ask the viewer to read and follow fast motion at the same time.

### 6. Design the shots

Write the shot list (template in `references/templates.md`). Each shot has an ID, timecode in and out, its *purpose* (story, clarity or emotion), what's on screen, framing and camera, motion, on-screen text, transition in and out, and sound cues. Principles, with more in `references/visual-grammar.md`:
- **One focal point per moment.** Guide the eye with contrast, motion, size and light, and lead it to where the next shot's focal point will be so cuts feel smooth.
- **Show what the voice says, when it says it.** A number appears on the word. A concept appears as it's named, not before. Don't illustrate the script word for word with literal stock-style images: show the *idea*, or the thing the words leave unsaid.
- **Keep screen direction consistent.** Pick a convention, such as time and progress moving left to right and growth moving up, and never break it without a reason.
- **Build in contrast and escalation.** The scale, colour or complexity of the images should grow with the stakes of the story.
- **Plan the key image on purpose,** and plan a clean thumbnail frame.
- **Reuse over reinvent.** Recurring assets, set positions and camera angles make a film feel designed, and they save the animator time.

### 7. Direct the sound

Picture is half the experience. Specify:
- the music arc (where it enters, builds, drops out and resolves)
- sound effects for reveals and transitions (subtle and consistent, never cartoonish unless that's the tone)
- ducking under the voiceover
- **silence as a tool:** a drop to near-silence before the biggest reveal hits harder than any sound effect

### 8. Hand off to the animator or editor

Write `handoff.md` so the person building it, human or AI, needs nothing else. It contains:
- the asset list (what to build once and reuse)
- each shot's specs with timings at the project frame rate
- the look bible rules that apply
- acceptance criteria per shot ("the $309K figure is fully readable for at least 2 s")
- anything still open

If an animation skill fits the build, such as Remotion, three.js, a canvas or After Effects, name it in the handoff.

### 9. Review the cut

When a render or edit exists, watch it in passes, because one pass catches only one kind of problem:
1. **Story:** does the controlling idea land, and is the arc felt?
2. **Clarity:** at each moment, does the viewer know where to look and what it means?
3. **Rhythm:** does anything drag or rush? Do the reveals breathe?
4. **Consistency:** does every shot follow the look bible?
5. **Polish:** typos, safe areas, contrast, audio levels, the first and last frames.

Write each note with a timecode, the problem, *why* it matters and a concrete fix (format in `references/templates.md`), and rank the notes by impact. Don't send polish notes while there are still story problems.

---

## Deliverables

Unless the project already has a convention, save to a `direction/` folder next to the script:

| File | What it is |
|---|---|
| `treatment.md` | The one-page creative vision |
| `look-bible.md` | Visual rules. For a series, link to the project-level bible and add only the differences |
| `beat-map.md` | The voiceover beats with timecodes |
| `shotlist.md` | The shot-by-shot table |
| `sound.md` | The music and sound effects plan (can be a section of the shot list for short pieces) |
| `handoff.md` | Everything the animator or editor needs |
| `review-notes-vN.md` | Timecoded notes for each cut |

For a short piece (under about 60 s), a single `direction.md` with these as sections is fine.

Afterwards, summarise for the user in plain words: the controlling idea, the key image, the look in one sentence, the number of shots, and any decisions they should confirm.

## Accessibility and delivery

These apply to every video:
- captions planned for
- text contrast of at least WCAG AA against its background
- nothing important outside the title-safe area
- no rapid flashing
- colour never the only carrier of meaning (pair it with a label, a shape or a position)
- if there's a 9:16 or 1:1 cutdown, framing planned so the key subjects survive the crop
