---
name: create-video
description: The guided flow for making a new video in this repository, from a title to the finished MP4. It ALWAYS researches first, before suggesting anything: what viewers watch and ask about the given title, or what's current if there is no title yet. Then it asks exactly five follow-up questions with tailored suggestions (animation style, angle, main character, takeaway, length), saves the answers as a brief, always shows five reference frames for approval, then runs script, voice (it always asks whether to use ElevenLabs or the free local Kokoro voice), characters, look check, build and render with the person approving each stage. Use this skill FIRST, before any other skill, whenever someone wants a new video or episode, or sends a bare title, topic or idea with no other instruction, says "let's start", "make a video about…" or "make the next episode", or wants to continue a video that has a brief.md. For a single piece of work on an existing episode, such as only a script edit or a re-render, use the specific skill instead.
---

# Create a video

You lead the person from an idea to a finished video, one clear stage at a time. They may never have opened this repository before, so keep every message short, plain and free of file or code talk they don't need.

## Stage 1: Research first, then the title

> **No research, no suggestions.** Until you have run real searches in this session, don't offer a title, topic, angle or character, and don't ask the five questions. Ideas from memory feel random to the person, and they are.

Read `brand/channel-bible.md` (for the company, past episodes and the audience), `styles/README.md` and `.claude/skills/finel-script-writer/references/research.md`. Then research straight away. Don't ask permission, and don't ask for a title first: say in one line what you're checking, and do it. Keep it to a few minutes.

**They gave a title or idea:** research that topic (the "One topic" part of the research guide), then go to Stage 2. If it repeats a past episode, say so and suggest a fresh angle from what you found.

**They gave no title** ("create a new video", "let's start", "next episode"): research what Canadians are watching and worrying about right now (the "What's current" part). Then offer **three titles, each with the finding behind it and why now**, recommend one, and say they can type their own instead. Say in one line where the picture comes from, such as "news and surveys only, no YouTube key yet". When they choose, look a little deeper at that one topic before Stage 2. If they type their own, research it first.

If a search fails, try another. If nothing works at all, say so plainly, and ask for their own title instead of making some up. If they have a Reddit thread, they can paste it in at any time, but don't wait for one.

## Stage 2: Five follow-up questions

Open with two or three short lines on what you found: what people ask most, what they get wrong, and the gap this video can fill. If YouTube wasn't available, say so in one line.

**Show the picture `styles/styles.jpg` first,** with whatever tool can display an image to them (for example SendUserFile). If none can, give the path. Then ask **exactly five questions, all of them about this title.** Skip a question only if they have already answered it, and then say what you understood.

| # | Question | Your suggestions |
|---|---|---|
| 1 | **Animation style:** which look do you want? | The two in `styles/README.md`: House style (black-and-white places, ready) and House style in colour (coloured places, new). Recommend the one that suits this topic and say why. Offer no others |
| 2 | **Angle:** what's the surprising idea? | Three different angles on this title, each one sentence a teenager could repeat. At least two come from the research, with the finding behind them in a few words |
| 3 | **Main character:** whose story is it? | Three people with a name, age, job and Canadian town, each fitting the topic. Not a past character |
| 4 | **Takeaway:** what should viewers do afterwards? | Three specific actions they could take this week |
| 5 | **Length:** how long should it be? | About 6 minutes (the channel's usual, recommended), about 3 minutes, about 60 seconds |

How to ask:
- Use the question tool (AskUserQuestion) if you have it. It takes four questions at a time, so ask 1 to 4 together, then 5. Otherwise ask them as a numbered list with lettered suggestions, so "1A, 2C, 3B…" is a full answer.
- Every question carries suggestions written for **this** title, your recommendation first with a short reason. Never use generic ones such as "educational" or "a young person".
- They can always answer in their own words, or say "you choose".
- Every angle, character and takeaway must fit what the research found. If you can't name the finding behind an angle, replace it.
- Suggest no figure, rate or rule as fact until it's checked. Write angles so they hold whatever the exact number turns out to be.
- Don't add a sixth question. Assume the rest and state it in one line: the Finel AI channel, a creator-style ending with no company pitch, general viewers, light Canadian flavour, 16:9.

## Stage 3: The brief

If `node_modules/` or `.venv/` is missing, run `bash setup.sh` first. Then run `npm run new -- epNN slug` with the next free number and a short name for the story, such as `the-refund`. Save the research as `research.md` in the new folder, and save `brief.md` there too in the new folder: title, style, angle, character, takeaway, length, assumptions, and a **Status** line with the current stage. Update Status after each stage, so another session can pick up where this one stopped. Tell them the plan in three or four lines and go straight on to the reference frames.

## Stage 4: Five reference frames. *They approve them*

**Always do this, straight after the questions, whether or not they ask for it.** Don't wait to be asked and don't ask permission. If they ask for frames earlier, do it as soon as the five answers are in. Give exactly five real frames of **their** video in the chosen style, not pictures from past episodes:

1. **The opening:** the first thing viewers see
2. **The main character** in their place
3. **The turning point** of the story
4. **How it works:** the mechanism on paper, or this style's version of it
5. **The big number,** or the last image

How to make them:
- Replace the example shots in the new episode's `story.tsx` with five shots of 4 seconds each, empty `LEAKS`, and set `end` to 20 in `episode.json`. Leave `mix.py` for later.
- Render one full-size still from each: `SCALE=1 npm run stills -- episodes/epNN-slug /tmp/epNN-frames 2.5 6.5 10.5 14.5 18.5`. To see them together: `python3 engine/contact_sheet.py /tmp/epNN-frames /tmp/epNN-sheet 3 2`. For the house style in colour, set `"look": "colour"` in `episode.json` before baking.
- Build at least one new place for this story in `sets.py`. Add its name to `bake` in `episode.json`: under `dark` if it's lit at night, and its near layer under `blur`. Then run `SAMPLES=8 PCT=50 engine/render_sets.sh episodes/epNN-slug <place>` and `python3 engine/bake.py episodes/epNN-slug`.
- The camera push enlarges near layers most, so anything close to the frame edge in the foreground slides out. Keep it well inside.
- The characters don't exist yet. Use `<Worker x y h c={CYAN} />` from `engine/lib` as a stand-in, with `c` as their accent colour, and say it's a stand-in. Don't use a past episode's character. Don't generate images here: the characters come in stage 6, after the script is approved.
- Use only figures you have checked against a source; something the person told you isn't checked yet. Otherwise show a plain "$?" and say the number comes with the script. If frame 5 would then be weak, use the closing image instead.
- Look at all five yourself and fix what's wrong before showing them.

Show all five, one line each on what it is, and ask what to change. Rework them until they approve, and record what they liked in `brief.md`. These frames set the look for the rest of the video.

## Stage 5: Script. *They approve it*

Follow the `finel-script-writer` skill, using the brief and `research.md`. Show the hook and why it was chosen, the story in a few lines, the moves and the running time, and say where the full script is. Change it until they approve. **Nothing later starts before this yes**, because everything is timed to these words.

## Stage 6: Voice and characters. *They choose the voice and approve the cost, you make them*

You make both. Don't send the person away to fetch files.

1. **Prepare, for free.** Check the annotated narration (`engine/voice.py check`) and whether the local voice is installed (`python3 engine/kokoro_voice.py status`). Write the image prompts. Price the ElevenLabs voice and the character sheets with free estimates.
2. **Always ask which voice to use. Never choose it for them,** even if they said "just make it" or an earlier episode used one. Use the question tool if you have it, with these two choices:

   | Choice | What to tell them |
   |---|---|
   | **ElevenLabs** (recommended for the final video) | The most expressive, and it acts out the tags. Costs credits: give the estimate and what's left. One take |
   | **Kokoro, on this computer** | Free and private, with as many retakes as they like. Uses the improved recipe, but it's flatter, and it can't act: tags only change its speed and pauses. If it isn't installed, say it needs a download of about 1 GB first |

   If ElevenLabs isn't connected, still offer both, and say it needs connecting first. Put the character sheets, their credits and the total in the same message, so they answer once. They can approve all or some. If they pick ElevenLabs, offer a free Kokoro draft to listen to first, so script problems are fixed before paying. Picking ElevenLabs with its price shown is the yes to that one take, unless they want the draft first or the script changes: then confirm the price again. If you couldn't show a price, ask again once you have it.
3. **Make exactly what they approved,** save it into the project, look at it and show it. The voice follows "Generating the audio" in the `finel-script-writer` skill, which has a part for each choice. Character images follow `references/character-images.md` in this skill. Read both before any ElevenLabs call.
4. **Record the choice** in `brief.md`. Let them hear the voice and approve it before Stage 7, because every shot is timed to it: changing the voice later means timing the film again.

No credits are spent without that yes, and never on variants. Kokoro is only for the voice: character sheets still come from ElevenLabs. Never use a video model: every movement in the film is animated in code. If ElevenLabs isn't connected, ask them to connect it, or to bring the files from somewhere else. While you wait, plan the shots with the `video-director` skill and start the 3D places.

## Stage 7: Look check. *They approve it*

Follow the `video-editor-3d` skill to time the words, cut the characters and rebuild the five reference frames with the real characters, full-quality places and final numbers. Look at the frames yourself and fix what's wrong, then show them. Build the rest only after they approve.

## Stage 8: Build and hand over

Build all the shots, check stills across the whole film, mix the sound and render, following `docs/PIPELINE.md`. Send them the video with its length, what you checked and any weak spots. Then offer title options, a thumbnail idea and a description. Add the episode to the table in `brand/channel-bible.md`.

## Throughout

- Finish each message with the one thing you need from them next.
- "Just make it" is never a yes to spending credits. Voices and paid images always need their own yes.
- If they say "just make it", choose your recommended answers, tell them which, and still show the five reference frames, and still stop for the script and the look check.
- To resume, read `brief.md` and carry on from its Status. Don't ask the five questions again.
