# Deliverable templates

Copy these formats so every project reads the same way. Delete the sections that don't apply, and keep the headings in the sections that do.

---

## treatment.md

```markdown
# Treatment: <title>

**Logline:** <one sentence: who/what, the turn, why it matters>
**Controlling idea:** <what the viewer understands or feels at the end>
**Tone:** <word> · <word> · <word>
**Format:** <length> · <aspect ratios> · <platform> · <VO / talent>

## Visual metaphor system
<the one metaphor, how it maps to the concept, how it evolves, how it pays off>

## World rules
- <rule> (for example "everything sits on one infinite pale-navy stage")
- <rule>

## Structure
| Act | Time | What happens | Feeling | Visual mode |
|---|---|---|---|---|
| Hook | 0:00–0:25 | … | curiosity | … |

## Key image
<describe the single frame that sums up the film; also the thumbnail candidate>

## References (craft terms)
<lighting, materials, camera, motion, described the way an animator could execute them>
```

## look-bible.md

```markdown
# Look bible: <project / series>

Extends: <path to brand bible, if any>. Brand rules win on conflicts.

## Palette
| Role | Colour | Meaning / usage |
|---|---|---|
| Background | #… | … |
| Primary subject | #… | … |
| Accent | #… | only for the most important element |
| Semantic: gain | #… | always means … |
| Semantic: loss | #… | always means … |

## Typography
Family · weights · size scale · number style · label placement zone · safe areas

## Shape & material language
## Lighting
## Camera language
Lens range · heights · allowed moves and what each means · forbidden moves
## Motion language
Default easing · stagger · speed rules · hold rules
## Transition set
| Transition | Job |
|---|---|
## Recurring elements
Title card · lower third · number callout · end card · motif graphics (with specs)
## Characters (if any)
Character sheets: proportions, colours, outfit, expressions
## Style frames
Key frames every shot is checked against
```

## beat-map.md

```markdown
# Beat map: <title>

| Beat | In | Out | VO (abridged) | Info / feeling | Emphasis words | Notes |
|---|---|---|---|---|---|---|
| B01 | 0:00.0 | 0:04.2 | "Two twins. Same job…" | setup / curiosity | same | hold on second door |
```

## shotlist.md

```markdown
# Shot list: <title> · <fps> fps · <resolution>

| Shot | In | Out | Beat | Purpose | Visual | Framing / camera | Motion | On-screen text | Transition in → out | Sound |
|---|---|---|---|---|---|---|---|---|---|---|
| S01 | 0:00.0 | 0:03.5 | B01 | story | two front doors, snowy dusk | wide, static, eye level | snow falls, porch lights flick on | — | fade from black → cut | wind; VO starts 0:00.5 |
```

Purpose is one of: **story**, **clarity** or **emotion**. If you can't name one, cut the shot.

## sound.md

```markdown
# Sound plan: <title>

## Music arc
| Section | In | Out | Music direction | Level vs VO |
## SFX palette
| Sound | Used for | Consistency rule |
## Sync points
| Time | Picture | Sound |
## Silence
<where it drops out, and why>
```

## handoff.md

```markdown
# Handoff: <title>

**Build tool:** <Remotion / After Effects / Blender / three.js / …> · **fps:** … · **Resolution:** … · **Cutdowns:** …
**Read first:** look bible (<path>), style frames (<path>), VO audio (<path>) with word timings (<path>)

## Asset kit (build once, reuse)
| Asset | Description | Used in shots |

## Shots
### S01 · 0:00.0–0:03.5 (frames 0–105)
- Visual: …
- Camera: …
- Motion: …
- Text: …
- Transition: …
- Sound sync: …
- **Done when:** <acceptance criteria, testable>

## Open questions
- …
```

## review-notes-vN.md

```markdown
# Review notes: <title> · cut vN · <date>

Ranked by impact. Story → clarity → rhythm → consistency → polish.

| # | Time | Problem | Why it matters | Fix |
|---|---|---|---|---|
| 1 | 1:42 | The $309K reveal is on screen for under a second | The film's payoff doesn't register | Hold 2.5 s; drop music 0.5 s before; tick SFX on land |
```
