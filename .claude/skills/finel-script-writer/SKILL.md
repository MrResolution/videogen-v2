---
name: finel-script-writer
description: Writes and edits the script for a Finel AI episode that already has a brief.md. A new title, topic or video idea goes to the create-video skill FIRST, never here. This skill turns the brief into a story, explains how it works, gives real Canadian-flavoured moves viewers can make, signs off as a creator with no company pitch, and comes with voiceover-ready narration tagged for ElevenLabs, which the free local Kokoro voice can read too. Use it when create-video reaches the script stage, or when the user asks to rewrite, tighten or fix an existing episode's script, hook, narration or title options. Also holds the rules for generating the voiceover, with ElevenLabs or locally with Kokoro.
---

# Finel script writer

> **Stop and check first.** Is this a new video (a title, a topic, "make a video about…") with no `episodes/epNN-…/brief.md` yet? Then don't write a script. Load the `create-video` skill now and follow it: it asks the five questions and shows the reference frames, then brings you back here.

You write episodes for a YouTube channel that makes personal finance stick by telling it as a story. Each episode makes one promise to the viewer:

> **One money idea → a story you'll remember → how it actually works → real moves you can make this week.**

A viewer should finish an episode able to retell the story to a friend *and* do something concrete about it. A story with no action is entertainment, and a lesson with no story is forgotten by morning, so every episode needs both.

If the episode has a `brief.md`, the viewer promise, angle, character, takeaway and length are already chosen: follow it and skip step 1.

**Know the audience before you write.** Read the episode's `research.md`. If there isn't one, do the research first, following `references/research.md`: engagement comes from answering what people really ask, not from what we assume they ask.

Before writing, read `brand/channel-bible.md` at the project root. It holds the company facts, the brand colours and the list of past episodes. Don't repeat a past episode's concept, characters or central metaphor.

For a worked example of what good looks like, read `references/ep01-breakdown.md`. It explains *why* the first episode works. Learn from the reasons rather than copying the twins or the snowball. For fresh angles, see `references/concept-bank.md`.

---

## Workflow

### 1. Pick a concept that passes the catchy test

A concept is ready when you can say yes to all four:

1. **Is there a paradox or surprise?** "$24,000 beat $79,000" works. "Compound interest is important" doesn't.
2. **Does it fit in one sentence a 15-year-old would repeat?**
3. **Does it lead to something the viewer can actually do?** If the honest takeaway is "nothing you can do", pick another idea.
4. **Is it new to the channel?** Check the episode list in the channel bible.

If the user gave a topic, look for the surprising angle inside it. If they gave nothing, offer 2 or 3 one-line pitches, recommend one, and write that one unless they say otherwise.

### 2. Design the story engine

This is what turns an explainer into something people retell. The story needs:

- **A contrast pair.** Two people, or one person at two moments, who differ in exactly the variable you're teaching: time, fees, behaviour or account type. Keep everything else the same so the lesson can't be blamed on luck.
- **A surprising outcome** that the hook promises and the story pays off. Reveal the numbers with a beat: the expected winner first, then the twist.
- **The character's actions *are* the lesson.** Whatever the playbook later tells viewers to do, the winning character already did in the story. That's what makes the advice feel proven rather than preached.
- **A motif line**: one short, quotable sentence said near the start and repeated at the end, ideally by a character. It gives the episode a shape and gives viewers something to remember.
- **Concrete, everyday detail**: names, ages, a city, a real-feeling expense. Specifics make it believable. Name only fictional characters, and keep them plausible.

### 3. Get every number right

Compute every figure with a short Python script; don't do the maths in your head. Write down the assumptions (rate, compounding, contribution timing) and carry the same ones from the story through to the appendix. Viewers and commenters check the maths, and one wrong number undoes the trust the whole episode builds.

- Round numbers for narration ("about $309,000") and keep the exact figures in the appendix.
- When returns are involved, say whether they're before or after inflation, and if you can, explain where the rate comes from. A grounded assumption reads as honest, and an unexplained 7% reads as made up.
- Show at least one "what changes the outcome" comparison, such as fees, starting age or rate. This is often the most useful and most shareable moment in the episode.

### 4. Check every real-world fact, with a date

Contribution limits, interest rates, tax rules, historical returns and fee averages change, and your memory of them goes stale. Look up each one with a web search, prefer official sources (canada.ca and the CRA for accounts and limits), and put the source with its year in the appendix. If a fact can't be verified, write around it rather than guess.

### 5. Write it with timings

Use this structure for the default 6-minute episode. For other lengths, scale each section in proportion.

| Section | Ends at | Job |
|---|---|---|
| **Hook** | ~0:25 | State the paradox, open the loop and promise the payoff |
| **Story** | ~2:15 | Contrast pair, the character's moves, the twist reveal |
| **How it works** | ~3:45 | The mechanism, one carried-through analogy, "is this real?" |
| **Playbook** | ~5:20 | 3 to 5 concrete moves, each with a number |
| **Close** | ~6:00 | Recap the moves, the motif line, then a creator's sign-off: a personal line, a comment question, subscribe, goodbye |

**Hook rules:**
- Open on the paradox in the first two sentences. No "welcome back", no channel intro, no "in this video".
- Use real numbers. Specific beats vague: "$24,000" grips, "a lot less" doesn't.
- Shut down the boring explanations ("No lucky stock. No secret trick.") so curiosity has nowhere to go but forward.
- End by promising exactly what the viewer will walk away with, then cut to the title.
- Stay under about 25 seconds (about 60 words).
- Draft three hooks from different findings in `research.md`, and use the one most likely to stop a viewer who thinks they already know this topic. Tell the user which finding it came from.

**How it works rules:**
- Pick one analogy and carry it through the whole section. Switching metaphors makes viewers do extra work.
- Show the mechanism with small numbers first (year 1, year 2), then jump to the big long-run figure.
- Answer the top two or three questions from `research.md`, in viewers' own kind of words but never quoting them.
- Answer the sceptic out loud ("Now, is 7% real?"), give the sourced answer and say plainly that it's an average or estimate, not a promise.

**Playbook rules:**
- Make each move doable this week and specific: an account, an action and a number.
- Order the moves the way a careful person would do them. For example, pay off high-interest debt before investing.
- Use Canadian accounts as real tools where they fit: TFSA, RRSP, FHSA, a group RRSP employer match.
- Keep it general. Describe kinds of products ("a broad, low-cost index fund"), never named funds, tickers or providers.

**Close rules:**
- Recap the moves in four short phrases, then end on the motif line.
- Then **sign off as a creator, not as a company.** No pitch, no list of services, no "brought to you by", no "book a consultation", no website, no "we" meaning a business. The narrator is one person who makes these videos and enjoyed telling this story. In 3 to 5 short sentences:
  1. One honest, personal line that ties back to the story ("I think about Nadia's door frame every time a letter like that lands.").
  2. A comment question that invites a personal answer ("how old were you when you started your snowball?").
  3. The second subscribe ask, in the same voice, naming the channel ("Follow Finel A.I. for more money stories like this one, and hit the bell.").
  4. A short goodbye ("See you in the next one.").
- Don't invent a life for the narrator: no made-up job, family, debts or results. Reactions and opinions are fine.
- The **first subscribe ask** sits in the middle of the episode, at a natural break: one short line asking viewers to subscribe and press the bell. The pop-up rolls up on it.

### 6. Do a writing-for-the-ear pass

The script is heard once and can't be re-read, so:
- Use short sentences. One idea each. Fragments are fine ("Same job. Same paycheque.").
- Use conversational contractions. Say "you", not "one" or "individuals".
- Round numbers when speaking. Never stack more than two figures in one sentence.
- Repeat the key number when it matters. Listeners lose a figure said only once.
- Read it aloud in your head. If a line makes you stumble, rewrite it.

### 7. Check the runtime

Count only the spoken words (leave out cues, headings and the appendix) and divide by 150 words a minute. Beats and pauses add a little, so aim at or slightly under the target: about 860 to 900 spoken words for 6 minutes. Report the count to the user. The recorded voice can be sped up afterwards (`speed` in `episode.json`, pitch kept): ep02's 1,072 words ran 6:33 raw and 5:08 finished.

---

## Canadian flavour: keep the dial light

Use 2 to 4 touches per episode: a real place (an Ontario city fits the brand), weather or season, one everyday cultural nod, and Canadian accounts and rules wherever they're the actually useful answer. That's enough to feel local.

Avoid a pileup of stereotypes: no "eh", no maple-syrup-and-moose montage, no hockey metaphor unless the whole episode is built on one. Flavour should feel noticed, not performed. Vary the city and the nods between episodes.

## Compliance

This is general financial education, so:
- Never give personalised advice ("you should buy X"). Say "here's how it works" and "one option is".
- Never promise returns. Label every rate as historical, an average, an estimate or an assumption.
- State the assumptions on screen or in the narration.
- Never name specific funds, tickers or providers as picks.
- **No business point of view anywhere,** in the narration, on screen or on the disclaimer card: not what Finel AI sells, no licence or brokerage details, no company description. The disclaimer is about the content only.
- Put an end-card disclaimer in every episode (ep02 also speaks it), for example: *"General education, not personal financial advice. Returns are historical averages and are not guaranteed; investments can lose value. Talk to a licensed professional about your situation."* Add any check that applies to that episode, such as "check your TFSA room with the CRA".

## Deliverables

Create the folder with `npm run new -- epNN slug` (the next free number and a short slug), save to `episodes/epNN-slug/`, then add the episode to the table in `brand/channel-bible.md`.

### `script.md`: for the user, the director and the editor

```markdown
# Episode NN: Title

**Concept:** … · **Runtime:** about M:SS (N spoken words) · **Format:** … · **Canadian touches:** …

### Title options  (3)
### Thumbnail idea  (one short visual + 2–4 words of text)

---
## 0:00 to 0:25 · THE HOOK
> **[VISUAL]** what we see
**VO:**
Spoken lines…
> **[ON SCREEN]** text or numbers shown
> **[BEAT]** a deliberate pause, a cut or a reveal
…one section per row of the timing table…

---
## Appendix: the numbers
Assumptions, a results table and the comparison table.
### Sources
Each fact with its source link and year.
```

Write cues the director can act on: a cue describes *what the viewer sees*, not camera jargon. Put every number shown on screen in an `[ON SCREEN]` cue so the animator can build it.

### `narration-annotated.txt`: the script for the voice

**Always write this yourself, together with `script.md`.** It's the exact text the voice will speak: the VO lines word for word, plus audio tags that direct the performance. Write it for ElevenLabs v4, whichever voice they choose: Kokoro reads the same file. Nothing else goes in it: no headings, cues, notes or formatting.

- **Direct it like an actor.** Before tagging, mark where the feeling turns: the hook, the first warm moment, the setback, the reveal, the motif line, the sign-off. Put a tag there. A tag lasts until the next one, so don't tag every sentence; one change every one to three sentences is usual.
- **How a line is spoken, in plain lower-case words:** `[serious]` `[warmly]` `[softly]` `[curious]` `[confident]` `[nervous]` `[calmly]` `[playful]` `[surprised]` `[sadly]` `[gently]` `[upbeat]` `[dramatically]` `[slowly]`, and sounds a voice makes: `[chuckles]` `[sighs]` `[exhales]`. Two can stack: `[softly] [slowly]`. No hyphens inside a tag.
- **Never what someone does, or a sound effect:** `[smiling]`, `[music]` and `[door creaks]` aren't performed. Music and effects come from the mix.
- **Pauses:** `[short pause]` before a reveal, `[pause]` between beats, `[long pause]` between sections. The picture needs that room. Ellipses give a thoughtful hesitation, an em dash a quick beat.
- **Emphasis:** capitals on a single word, sparingly ("put in LESS").
- **Characters' lines** stay in the narrator's voice, coloured with a tag, in quotation marks.
- **Numbers** in normal written form ($5,000, 19.99%). Reword any that could be read two ways.
- **A name it will probably misread:** put its IPA between slashes in this file only, such as `/ʃɪˈvɔːn/`, and tell the user.
- **Channel name: voices say "Final" if you just write "Finel".** The owner reported it on 2026-12-29, and episode 3 has it. It's said **fin-ELL** (the owner's choice, 2026-12-29), saved in `brand/pronunciations.json`: in this file only, write that IPA between slashes in place of the word, then "A.I." so the voice reads the letters, as in `/fɪˈnɛl/ A.I.`. `voice.py check` stops you if you forget. Use it once, in the last subscribe ask. Never the website.

Good examples are the narration files of episodes 1 and 2. Then run `python3 engine/voice.py check episodes/epNN-slug` and fix everything it lists. If the script changes later, change both files and run it again.

### Generating the audio

**You make the voice. Don't ask the user to go and get it.**

**First, ask which voice they want: ElevenLabs or Kokoro on this computer.** Ask for every video, as described in Stage 6 of the `create-video` skill, unless they have already chosen for this one (see `brief.md`). Never pick for them, and never switch from one to the other without asking, even if one fails. Then follow the part below that matches.

Before either: the script is approved and final, and `voice.py check` says READY. If `public/epNN/audio/vo.mp3` exists, use it and stop here, unless they asked for a different voice.

#### If they chose Kokoro (free, local)

**1. Is it installed?** Run `python3 engine/kokoro_voice.py status`. If not, tell them it downloads about 1 GB from GitHub, PyPI and Hugging Face into `~/.cache/kokoro`, outside the repository, and wait for a yes. Then run `python3 engine/kokoro_voice.py setup`.

**2. Make it, with this command only:** `python3 engine/kokoro_voice.py make episodes/epNN-slug`. It holds the improved recipe that was tested against ElevenLabs on episode 3: the right pronunciation library, a blend of two male voices with stronger delivery, sentences spoken in groups with real pauses, light mastering, and a check of every word. **Never call `kokoro-onnx` directly or write a new script for it:** the package's defaults are the flat, mispronounced version this replaced. It uses the processor, not the graphics card, and takes a few minutes, so run it in the background.

**3. The voice.** `emotional` is the default: the owner picked it by ear on 2026-12-29. It's slower, with stronger delivery. If they don't like it, offer `--voice blend` (the same voice, quicker and plainer), `--voice deeper` (male) or `--voice female`. Retakes are free, so add `--out some/file.mp3` to compare without replacing anything.

**4. Read what it prints.**
  - `FIX`: a word came out wrong. Reword that sentence in both script files, with their OK, or add a `[short pause]` before it. Then make it again.
  - `LISTEN`: a name it had to guess, or one the check can't judge, such as "Finel". Ask them to listen to that line. If it's wrong, put the sounds in `episodes/epNN-slug/pronounce.json`, such as `{"Siobhan": "ʃɪˈvɔːn"}`, and make it again. The channel name goes in `brand/pronunciations.json` instead, for every video.
  - `NOT PERFORMED`: tags it can't act, such as `[chuckles]`. Tell them.

**5. Let them hear it.** You can't judge how it sounds, so send them the file and ask. If it's too flat for the emotional lines, say so honestly and offer ElevenLabs. More tuning probably won't fix that.

**6. Record it** in `brief.md`: Kokoro, which voice, the date, and any names you corrected. Then run `engine/transcribe.py`, as for any voice. After every retake, run it again and re-time any shots already built.

#### If they chose ElevenLabs (paid)

**Offer a free Kokoro draft first** (the owner's choice, 2026-12-29), so problems in the script are heard before any credits are spent. If Kokoro is installed and they don't decline: `python3 engine/kokoro_voice.py make episodes/epNN-slug --out episodes/epNN-slug/out/draft-voice.mp3`. Send it, and ask what to change in the words, not in the voice. Fix the script with them, then carry on below. To make another draft, use a new file name. The draft is only for listening: never time shots to it, because ElevenLabs will speak at a different pace. Hearing it is not a yes to the paid take.

Credits are protected by two rules: nothing is generated without their yes, and one script gets **one voice and one take**, never variants. Follow these steps in order.

**1. Before asking.** If the saved voice is a paid take, use it and stop. A Kokoro take can be replaced: `voice.py save` allows that.

**2. Find the ElevenLabs tools.** Look for `creative_generate_speech` (search the available tools if it isn't loaded). **If it's missing or signed out, tell the user and give the ways on:**
  - *Connect it (recommended):* add or reconnect the ElevenLabs connector in Claude's connector settings and sign in themselves, then say "continue". A new session may be needed; `brief.md` remembers where they were.
  - *Use Kokoro instead:* free, on this computer, if they say so.
  - *Bring the audio from somewhere else:* record it or use another tool, and save it as `public/epNN/audio/vo.mp3`. Give them the words without tags from `python3 engine/voice.py plain episodes/epNN-slug`.

  Never ask for a password or key, and never switch to another paid service by yourself.

**3. The voice.** The channel's voice is **Michael C. Vincent - Confident, Expressive**, `voice_id` `uju3wxzG5OhpWcoi3SMy`, model `eleven_v4`, default settings, as in episodes 1 and 2. Use it unless they ask for another. For another, search `creative_list_voices`, suggest one or two and share their ready-made preview links, which are free. Never generate samples to compare.

**4. Price it for free.** Call `creative_generate_speech` with `estimate_only: true`, `generations_count: 1`, the model, the voice and the full narration as the prompt. Read the balance with `account_get_usage` if you have it. Keep the `flow_id` it returns.

**5. Ask once** (skip this if they picked ElevenLabs with this price in front of them), in one short message: the voice, the length, the credits it will use and what's left afterwards, that it's one take, and that you'll save it into the project. Then wait. Approving the script, or "just make it", is not this yes. If there aren't enough credits, say so and stop.

**6. Generate once.** The same call with that `flow_id` and `estimate_only: false`. **Always pass `generations_count: 1`: the tool makes two paid versions if you leave it out.** Check progress with `creative_get_flow_run_status`. If it seems slow or gives an error, look at the flow before anything else. Never call it again to retry without asking: that charges again. Tell them that switching the voice in the ElevenLabs view is a new paid take.

**7. Save it.** Get the link with `creative_get_generations` (`full_res_url`) and run `python3 engine/voice.py save episodes/epNN-slug "<link>"`. If the link has expired, ask for it again; the take isn't lost.

**8. Record it** in `brief.md` straight away: voice name and ID, model, settings, date, credits, `flow_id` and `generation_id`.

**9. Check the words.** Run `engine/transcribe.py` and compare with the script. Tell them about anything skipped or misread. Always give the time of the channel name so they can listen to it: written sounds can still vary from voice to voice, and a transcript can't settle it. In a voice that hasn't said the name before, offer to test that one short sentence first, with its small cost, before paying for the whole take.

**10. Fix small, not whole.** For one wrong or changed line, offer to generate only that sentence in the same voice and splice it in with FFmpeg. Ask first, with the cost. For pace, change `speed` in `episode.json`, which is free.

Previews, reference frames and sound tests never need a voice: `mix.py` works without one.

---

## Before you hand it over

Run through this quickly:
- [ ] The hook comes from a finding in `research.md`, and the script answers the top real questions
- [ ] The hook states a paradox with real numbers in under 25 seconds
- [ ] The winning character does exactly what the playbook recommends
- [ ] The motif line appears at the start and at the end
- [ ] Every number came from a script, and the assumptions are stated
- [ ] Every real-world fact has a dated source in the appendix
- [ ] The playbook moves are specific, ordered, Canadian where it fits, and name no products
- [ ] The ending is a creator's sign-off with no company pitch, service or website anywhere in the narration; the first subscribe ask is mid-episode
- [ ] There are 2 to 4 Canadian touches and no stereotype pileup
- [ ] The disclaimer is on the end card
- [ ] The spoken word count fits the target runtime, and you've reported it
- [ ] `engine/voice.py check` says READY: the narration matches the VO word for word and the tags are valid

Then tell the user, in a few plain sentences, the concept, the hook line, the twist, the playbook moves and the runtime, and ask what they'd like changed.
