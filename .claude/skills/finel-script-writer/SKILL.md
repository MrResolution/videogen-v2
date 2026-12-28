---
name: finel-script-writer
description: Writes and edits the script for a Finel AI episode that already has a brief.md. A new title, topic or video idea goes to the create-video skill FIRST, never here. This skill turns the brief into a story, explains how it works, gives real Canadian-flavoured moves viewers can make, signs off as a creator with no company pitch, and comes with voiceover-ready narration tagged for ElevenLabs. Use it when create-video reaches the script stage, or when the user asks to rewrite, tighten or fix an existing episode's script, hook, narration or title options. Also holds the rules for generating a voiceover with as few credits as possible.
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

### `narration-annotated.txt`: for the voiceover

This holds the spoken lines only, word for word the same as the VO in `script.md`, with ElevenLabs v4 audio tags:

- **Tag where the delivery changes, not on every sentence.** A tag lasts until the next one. Typical moves: `[serious] [slowly]` for the hook, `[warmly]` when the story starts, `[playful]` or `[chuckles]` for a character's flaw, `[nervous]` for setbacks, `[calmly]` for the right response, `[dramatically]` for reveals, `[surprised]` for the shocking stat, `[softly]` for the motif line, `[upbeat]` for the subscribe ask.
- **Tags describe how a line is spoken**, never actions or sound effects (`[smiling]` and `[music]` aren't performed).
- **Pauses:** `[short pause]` before a reveal, `[pause]` between beats and `[long pause]` between sections, so the editor has room to cut. Ellipses give a thoughtful hesitation, and an em dash gives a quick beat.
- **Emphasis:** capitalise a single word, sparingly ("put in LESS").
- **Numbers:** digits and $ are fine on v4. Spell out ones that read ambiguously.
- **Channel name:** write "Finel A.I." so the voice reads the letters. Use it once, in the last subscribe ask. Never the website.

### Generating the audio: spend as few ElevenLabs credits as possible

**Never generate a voice without the person's clear yes to that exact generation.** Approving the script is not approval for the voice. One script gets **one voice and one take**.

1. **Check first.** If `public/epNN/audio/vo.mp3` exists, or `brief.md` says a voice was made, don't generate again. Use it.
2. **Finish the words first.** The script must be approved and final. Every later wording change costs credits.
3. **Choose the voice for free.** Suggest one fitting voice (the last one used, if `brief.md` or an earlier episode names it) and point to the voice library's ready-made samples. Never generate the script, or part of it, in several voices to compare.
4. **Ask once,** with everything in one message: the voice, the number of characters, the estimated credits, and the balance if you can see it. An estimate must be a free one. Then wait for the yes.
5. **Generate once.** If a call fails or seems slow, check whether the audio was made before doing anything else. Never repeat a call to retry without asking, because it charges again. Tell them that switching voice in the result is a new paid take.
6. **Record it** in `brief.md` straight away: voice name and ID, model, settings, date and credits used. Earlier episodes lost this.
7. **Fix small, not whole.** For a wrong word or a changed line, offer to generate only that sentence in the same voice and splice it in with FFmpeg. Ask first, with the cost. For pace, change `speed` in `episode.json`, which is free.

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
- [ ] `narration-annotated.txt` matches the VO word for word

Then tell the user, in a few plain sentences, the concept, the hook line, the twist, the playbook moves and the runtime, and ask what they'd like changed.
