# Finel AI channel bible

The shared source of truth for every skill in this content pipeline: the writer (`.claude/skills/finel-script-writer/`), the director (`.claude/skills/video-director/`) and the editor and 3D artist (`.claude/skills/video-editor-3d/`). Each skill reads this file instead of keeping its own copy, so a change here reaches all of them.

**Only verified facts go in this file.** If a fact about the company isn't here, don't make one up. Write around it, or ask the user and then add the answer here.

## The company

- **Name:** Finel AI. In narration, write it as "Finel A.I." so the voice reads the letters.
- **What it does:** bookkeeping, taxes, mortgages and financial planning for Ontario businesses.
- **Website:** finel.ai. In narration, write "finel dot A.I."
- **Call to action already in use:** "Book a consultation at finel.ai."

## Visual identity

| Element | Value | Where it comes from |
|---|---|---|
| Navy (primary) | `#1E2A38` | `engine/lib.tsx` |
| Cyan (accent) | `#05BFF6` | `engine/lib.tsx` |
| Coral (loss, cost) | `#E8735A` | `engine/lib.tsx` |
| Yellow (child, memory object) | `#F5B82E` | `engine/lib.tsx` |
| Typeface | Inter | `public/inter.woff2` |
| Logo | `public/logo.png` | supplied brand file |

Pick other colours to suit each episode, but navy and cyan should stay recognisable on brand moments: the logo, the plug and the end card.

## Visual rules for the videos

The finished look, with exact values, is in `docs/STYLE_GUIDE.md`. The rules below are the reasons behind it.

The channel owner set these on 2026-12-21:
- **Story scenes are real places with depth.** When the script describes a setting, show it as a 3D environment with a foreground, middle ground and background, not flat illustration or shapes. Backgrounds carry lived-in detail that keeps viewers watching.
- **Keep continuity between places:** the same light style, palette, materials and scale, with recurring props and characters.
- **Facts and charts can be flat 2D.**
- **No support text on screen.** Keep frames clean, proper and minimal. The exceptions are key amounts, percentages and time spans, the title, the move numbers 1 to 4, and the disclaimer.
- **The 3D look is clean and stylised,** like a premium miniature set, then turned black and white. Not voxel, not photoreal.
- The video pipeline is code-based: Remotion as the main tool, with Blender as the 3D support tool.

## The YouTube channel

- **Format:** financial storytelling. Each episode takes one money idea, tells it as a memorable story, explains how it works and ends with real moves viewers can make.
- **Default length:** about 6 minutes.
- **Audience:** everyday viewers, with light Canadian flavour. Ontario settings and Canadian accounts like the TFSA, RRSP and FHSA appear as real tools, never as a costume.
- **Brand plug:** only at the end, after the takeaway, then the subscribe ask.
- **Subscribe pop-up (channel owner, 2026-12-23):** the narrator asks viewers to subscribe and press the bell once in the middle, at a natural break, and again at the end. The pop-up (logo, channel name, Subscribe, bell) rolls up on that line. It's reusable: `engine/SubscribePopup.tsx`, with its sound from `subscribe()` in `engine/audio/soundtrack.py`. The exact YouTube channel name still has to be confirmed; it shows "Finel AI" for now.
- **Compliance:** general education, not personal financial advice. Every episode carries an end-card disclaimer.

## Episodes

| # | Slug | Concept | Folder |
|---|---|---|---|
| 01 | the-snowball | Compound interest (twins in Sudbury) | `episodes/ep01-the-snowball/` |
| 02 | the-letter | Mortgage renewal (Nadia, a nurse in Hamilton; the pencil marks on the door frame) | `episodes/ep02-the-letter/` |

Add a row for each new episode so later ones don't repeat a concept, character or metaphor.
