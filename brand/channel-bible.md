# Finel AI channel bible

The shared source of truth for every skill in this content pipeline: the writer (`.claude/skills/finel-script-writer/`), the director (`.claude/skills/video-director/`) and the editor and 3D artist (`.claude/skills/video-editor-3d/`). Each skill reads this file instead of keeping its own copy, so a change here reaches all of them.

**Only verified facts go in this file.** If a fact about the company isn't here, don't make one up. Write around it, or ask the user and then add the answer here.

## The company

- **Name:** Finel AI, and only that. The channel owner decided on 2026-12-28 that videos use no other company name: no legal name, no "Inc.", no "DBA", no parent company. This covers narration, screen text, disclaimers, titles and descriptions. In narration, write it as "Finel A.I." so the voice reads the letters.
- **What it does:** bookkeeping, taxes, mortgages and financial planning for Ontario businesses.
- **Website:** finel.ai. Not mentioned in videos.

### From the company website (saved pages from April 2026, `brand/reference/`)

These may have changed. Check finel.ai before an episode relies on one.

- **Tagline:** "Reimagining Finance with AI."
- **Service lines:** Tax (personal, corporate, self-employed, bookkeeping), Mortgage, Finel Wealth, Finel Money. Also payroll, business registration and financial consulting.
- **Who it serves:** individuals and businesses in Ontario.
- **Legal names:** the site also carries longer legal names. They never appear in a video (see Name above).
- **Licence and brokerage details** never go in a video (channel owner, 2026-12-28). Whether a mortgage episode has to show them under Ontario's rules is the owner's question to settle outside the video; the note is in `episodes/ep02-the-letter/script.md`.
- **The site says Finel AI is not** a licensed CPA firm, a law firm or a registered investment adviser. Never call it one.
- **Never promise** refund amounts, tax outcomes or CRA approval. The site's tax disclaimer rules this out.
- **Finel AI Books** is the company's bookkeeping software. Its features are in `brand/reference/finel-ai-books-features.md`.

## Visual identity

| Element | Value | Where it comes from |
|---|---|---|
| Navy (primary) | `#1E2A38` | `engine/lib.tsx` |
| Cyan (accent) | `#05BFF6` | `engine/lib.tsx` |
| Coral (loss, cost) | `#E8735A` | `engine/lib.tsx` |
| Yellow (child, memory object) | `#F5B82E` | `engine/lib.tsx` |
| Typeface | Inter | `public/inter.woff2` |
| Logo | `public/logo.png`, large: `public/brand/logo-1920.png`, in code: `<Logo />` | supplied brand file |
| Everything else | see `brand/ASSETS.md` | |

Pick other colours to suit each episode, but navy and cyan should stay recognisable on brand moments: the pop-up and the end card.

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
- **Ending (channel owner, 2026-12-28):** the video ends as a creator would end it, not as a company. No pitch, services, website or call to book, anywhere in the video. No business point of view at all, disclaimer included. "Finel AI" appears only as the channel's name: on the subscribe pop-up, and once in the sign-off ("Follow Finel A.I. for more money stories like this one"). Episodes 1 and 2 were finished before this and still have the old company ending: don't copy it.
- **Subscribe pop-up (channel owner, 2026-12-23):** the narrator asks viewers to subscribe and press the bell once in the middle, at a natural break, and again at the end. The pop-up (logo, channel name, Subscribe, bell) rolls up on that line. It's reusable: `engine/SubscribePopup.tsx`, with its sound from `subscribe()` in `engine/audio/soundtrack.py`. The exact YouTube channel name still has to be confirmed; it shows "Finel AI" for now.
- **Compliance:** general education, not personal financial advice. Every episode carries an end-card disclaimer.

## Episodes

| # | Slug | Concept | Folder |
|---|---|---|---|
| 01 | the-snowball | Compound interest (twins in Sudbury) | `episodes/ep01-the-snowball/` |
| 02 | the-letter | Mortgage renewal (Nadia, a nurse in Hamilton; the pencil marks on the door frame) | `episodes/ep02-the-letter/` |

Add a row for each new episode so later ones don't repeat a concept, character or metaphor.
