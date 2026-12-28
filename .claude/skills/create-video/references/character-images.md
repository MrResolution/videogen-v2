# Character images from ElevenLabs

You make these yourself, with the same ElevenLabs connection as the voice. Credits are the person's money, so the rules are the same: **the price first, then a yes, then exactly what was agreed.** The voice has its own steps, under "Generating the audio" in the `finel-script-writer` skill.

**Images and voice only. Never use a video model,** not even for a price check or a short clip: the channel owner ruled it out, and all movement is animated in code.

**If the ElevenLabs tools are missing** (`creative_generate_image`), say so and give both ways on: connect ElevenLabs in Claude's connector settings and say "continue", or bring the files from somewhere else, using the prompts you wrote.

## One message, one budget

Before asking, write the image prompts and price everything for free: the same call with `estimate_only: true`, `generations_count: 1` and the real `model_parameters`. Read the balance with `account_get_usage`. Then ask once:

| | For example |
|---|---|
| Voice, one take | 2,500 credits |
| Character sheets: 3, plus up to 2 redos if one comes out wrong | 915, at most 1,525 |
| Left afterwards | … |

They can say yes to all of it or to some. The yes covers those items up to that total, and nothing else. When the redos are used up, or a price has changed, ask again. If the balance doesn't cover it, say so before anything is made.

## Character sheets

- **Model:** `gemini-nano-banana-3` with `{"aspect_ratio": "16:9", "resolution": "2K", "background": "opaque"}`. About 305 credits a sheet in December 2026. `gemini-3-pro-image` costs about four times as much: suggest it only if faces won't stay the same.
- **Prompts:** write them to `characters/image-prompts.md`, modelled on `episodes/ep02-the-letter/characters/image-prompts.md`. Flat grey background, complete white paper border, nobody touching anybody, one accent colour each. Put anything from the negative list into the prompt as a plain sentence.
- **Order,** all in one flow (keep its `flow_id`):
  1. Put the style reference on the flow with `creative_attach_reference_file` and the url `https://raw.githubusercontent.com/MrResolution/videogen-v2/main/episodes/ep02-the-letter/characters/sheet-nadia.png`. If that fails, use the upload tool and ask them to pick the file.
  2. **The main character's reference sheet,** with `connect_from` set to that reference. Say in the prompt that it gives the print style only and that this is a new person.
  3. Look at it, show it, and get their OK on the face. Everyone else depends on it.
  4. **The pose sheets,** with `connect_from` set to the approved sheet's `node_id`, so the face stays the same.
- **After each one:** follow it with `creative_get_flow_run_status`, get `full_res_url` with `creative_get_generations`, then `python3 engine/save_image.py episodes/epNN-slug <name> "<link>"`. Look at the picture: the same face, whole borders, five fingers, right colours, no text.
- Then fill in `puppets.json` and run `python3 engine/cut_puppets.py episodes/epNN-slug`.
- For a small mistake, such as an extra object, use `creative_edit_image` on that sheet and say exactly what to change and what to keep. It counts as a redo.

## Always

- **`generations_count: 1` on every call,** even where 1 is the default.
- **Never call again to retry.** If a run is slow or shows an error, look at the flow first. If it truly failed, check whether it was charged, then ask.
- Before making anything, check it isn't there already: the `characters/` folder and `brief.md`.
- Record each item in `brief.md` straight away: what, model, settings, credits, `flow_id`, `generation_id`.
