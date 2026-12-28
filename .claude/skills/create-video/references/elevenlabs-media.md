# Pictures and clips from ElevenLabs

You make these yourself, with the same ElevenLabs connection as the voice. Credits are the person's money, so the rules are the same: **the price first, then a yes, then exactly what was agreed.** The voice has its own steps, under "Generating the audio" in the `finel-script-writer` skill.

**If the ElevenLabs tools are missing** (`creative_generate_image`, `creative_generate_video`), say so and give both ways on: connect ElevenLabs in Claude's connector settings and say "continue", or bring the files from somewhere else, using the prompts you wrote.

## One message, one budget

Before asking, write the image prompts, choose any clips, and price everything for free: the same call with `estimate_only: true`, `generations_count: 1` and the real `model_parameters`. Read the balance with `account_get_usage`. Then ask once:

| | For example |
|---|---|
| Voice, one take | 2,500 credits |
| Character sheets: 3, plus up to 2 redos if one comes out wrong | 915, at most 1,525 |
| Video clips: none needed, or name each one and why | 0, or about 1,450 each |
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
- **After each one:** follow it with `creative_get_flow_run_status`, get `full_res_url` with `creative_get_generations`, then `python3 engine/save_media.py image episodes/epNN-slug <name> "<link>"`. Look at the picture: the same face, whole borders, five fingers, right colours, no text.
- Then fill in `puppets.json` and run `python3 engine/cut_puppets.py episodes/epNN-slug`.
- For a small mistake, such as an extra object, use `creative_edit_image` on that sheet and say exactly what to change and what to keep. It counts as a redo.

## Video clips

**The film is animated in code, and that costs nothing.** Most episodes need no clips. Always look for one or two moments where real movement would add something code can't do well (water, smoke, steam, a crowd, traffic, hands at work), tell them what you found, and let them choose. "None" is a good answer; say so when it's true. At most two per episode, 6 seconds each, unless they ask for more.

- **Model:** `ltx-v2-fast` with `{"resolution": "1080p", "duration_secs": 6, "target_fps": 25, "generate_audio": false}`. About 1,450 credits a clip in December 2026.
- **Watch the price.** Other models can cost far more: 5 seconds of `bytedance-seedance-v2.5` in 1080p was over 31,000 credits, more than a month of the Starter plan. Never switch model, length or resolution without a new price and a new yes.
- **Keep it in the style:** start from a picture instead of words alone. Make or upload a start frame that looks like the episode (a miniature set, soft light, no people's faces) and connect it with `connect_from`. Ask for one slow movement and a still camera. No text, no logos, no real people or places. The characters stay paper cut-outs: put them on top, never inside the clip.
- **Save and use:** `python3 engine/save_media.py clip episodes/epNN-slug <name> "<link>"`, then `<Clip n="<name>" />` from `engine/props`. It follows the episode's look, black and white or colour, and has no sound: add that in `mix.py`.
- Show a frame of it at the look check, before the full build.

## Always

- **`generations_count: 1` on every call,** even where 1 is the default.
- **Never call again to retry.** If a run is slow or shows an error, look at the flow first. If it truly failed, check whether it was charged, then ask.
- Before making anything, check it isn't there already: the `characters/` folder, `public/epNN/clips/`, and `brief.md`.
- Record each item in `brief.md` straight away: what, model, settings, credits, `flow_id`, `generation_id`.
