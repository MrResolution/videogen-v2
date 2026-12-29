"""Guard the voice step, so ElevenLabs credits are spent once and on the right words. The free local voice is engine/kokoro_voice.py.

  python3 engine/voice.py check episodes/ep03-slug          before asking for the yes: compares narration-annotated.txt with script.md, checks the tags, estimates credits
  python3 engine/voice.py save  episodes/ep03-slug <url>    after generating: saves the take as public/<id>/audio/vo.mp3 and checks it. Never overwrites one, except a free Kokoro take
  python3 engine/voice.py plain episodes/ep03-slug          the words without tags, for someone recording it themselves or using another tool
"""
import difflib, hashlib, json, os, re, shutil, subprocess, sys, tempfile, urllib.parse, urllib.request
if len(sys.argv) < 3 or sys.argv[1] not in ("check", "save", "plain"): sys.exit(__doc__)
cmd, ep = sys.argv[1:3]
for f in ("episode.json", "narration-annotated.txt"):
    if not os.path.exists(os.path.join(ep, f)): sys.exit(f"{ep} has no {f}. Episodes 1 and 2 are finished and frozen; this is for new ones")
ID = json.load(open(os.path.join(ep, "episode.json")))["id"]; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); VO = os.path.join(ROOT, "public", ID, "audio", "vo.mp3"); CARD = os.path.join(os.path.dirname(VO), "voice.json")
note = open(os.path.join(ep, "narration-annotated.txt"), encoding="utf-8").read().strip(); TAG = re.compile(r"\[[^\]]*\]")
SAY = os.path.join(ROOT, "brand/pronunciations.json"); SAY = {k: v.strip("/") for k, v in json.load(open(SAY, encoding="utf-8")).items()} if os.path.exists(SAY) else {}
def spell(t):
    """/IPA/ back to the word it stands for, if it's one of the saved names."""
    return re.sub(r"(?<!\S)/([^/\s]+)/", lambda m: next((k for k, v in SAY.items() if v == m[1]), "ipaname"), t)
plain = "\n".join(re.sub(r"[ \t]+", " ", spell(TAG.sub("", l))).strip() for l in note.splitlines())
words = lambda t: re.findall(r"[a-z0-9$%]+(?:[.,][0-9]+)*", t.lower().replace("’", "'").replace("'", "").replace("a.i.", "ai"))

def free_take():
    """True if the saved voice is an unchanged Kokoro take, which costs nothing to make again."""
    try: c = json.load(open(CARD)); return c["engine"] == "kokoro" and c["sha256"] == hashlib.sha256(open(VO, "rb").read()).hexdigest()
    except (OSError, KeyError, ValueError): return False

def script_words():
    """Spoken lines of script.md: what follows a **VO:** marker, up to the next heading, rule or appendix. Quoted > cues are not spoken."""
    out, on = [], False
    for l in open(os.path.join(ep, "script.md"), encoding="utf-8"):
        s = l.strip()
        if s.startswith("**VO"): on = True; s = re.sub(r"^\*\*VO[^*]*\*\*:?", "", s)
        elif s.startswith("#") or s == "---": on = False
        if on and not s.startswith((">", "|", "```")): out.append(re.sub(r"[*_`]", "", s))
    return words(" ".join(out))

if cmd == "plain": print(plain)
elif cmd == "check":
    bad = []; a, b = script_words(), words(plain)
    if not a: bad.append("No **VO:** lines found in script.md, so the words can't be compared.")
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if a else []:
        if op == "replace" and i2 - i1 == j2 - j1 and all(w == "ipaname" for w in b[j1:j2]): continue  # a name written as sounds
        if op != "equal": bad.append(f"Words differ after \"{' '.join(b[max(0, j1 - 5):j1])}\": script has \"{' '.join(a[i1:i2])}\", narration has \"{' '.join(b[j1:j2])}\"")
    tags = [t[1:-1].strip() for t in TAG.findall(note)]
    for t in sorted(set(tags)):
        if "-" in t: bad.append(f"[{t}]: no hyphens inside a tag")
        if re.search(r"\b(music|visual|on screen|beat|cut to|smil\w*|grin\w*|nod\w*|walk\w*|stand\w*|sit\w*|sfx|sound\w*)\b", t.lower()): bad.append(f"[{t}]: a stage direction, which the voice can't perform. Describe how the line is spoken")
        if not t or len(t.split()) > 4 or t != t.lower(): bad.append(f"[{t}]: use one to four plain lower-case words")
    for k, v in SAY.items():
        if re.search(rf"\b{re.escape(k)}\b", TAG.sub("", note)): bad.append(f"\"{k}\" gets misread. In narration-annotated.txt only, write it as /{v}/")
    if note.count("[") != note.count("]"): bad.append("A [ or ] is missing its partner")
    if re.search(r"[*#_>]|https?://|\bfinel\.ai\b|\bFinel AI\b", note): bad.append("Formatting, a web address, or \"Finel AI\" without its dots is in the narration")
    if len(note) > 40000: bad.append("Over the 40,000-character limit of one take")
    print(f"{len(b)} spoken words, {len(tags)} tags, {len(note):,} characters. About {len(note) / 2:,.0f} credits at the half-credit-a-character rate seen in December 2026: confirm with a free estimate.")
    if free_take(): print("NOTE: the saved voice is a free Kokoro take. A new take replaces it, and the word timings must be made again")
    elif os.path.exists(VO): bad.append(f"A voice already exists: {os.path.relpath(VO, ROOT)}. Use it. Don't generate another")
    for x in bad: print("FIX:", x)
    print("NOT READY" if bad else "READY to ask for approval"); sys.exit(1 if bad else 0)
else:
    if len(sys.argv) < 4: sys.exit("save needs the audio link")
    if os.path.exists(VO) and not free_take(): sys.exit(f"Already there, nothing changed: {os.path.relpath(VO, ROOT)}")
    u = urllib.parse.urlparse(sys.argv[3]); host = u.hostname or ""
    if u.scheme != "https" or not any(host == h or host.endswith("." + h) for h in ("elevenlabsusercontent.com", "elevenlabs.io")): sys.exit("That isn't an ElevenLabs link")
    os.makedirs(os.path.dirname(VO), exist_ok=True); fd, tmp = tempfile.mkstemp(suffix=".mp3", dir=os.path.dirname(VO)); os.close(fd)
    try:
        with urllib.request.urlopen(sys.argv[3], timeout=60) as r, open(tmp, "wb") as f: shutil.copyfileobj(r, f)
        d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", tmp], capture_output=True, text=True).stdout.strip() or 0)
        if d < 1: sys.exit("The link didn't give playable audio. The take is still in ElevenLabs: ask for a fresh link, don't generate again")
        os.chmod(tmp, 0o644); os.replace(tmp, VO)
        if os.path.exists(CARD): os.remove(CARD)
    except OSError as e: sys.exit(f"Couldn't download it ({e}). The take is still in ElevenLabs: ask for a fresh link, don't generate again")
    finally:
        if os.path.exists(tmp): os.remove(tmp)
    n = len(words(plain)); wpm = n / d * 60; print(f"WROTE {os.path.relpath(VO, ROOT)}: {int(d // 60)}:{int(d % 60):02d}, {n} words, {wpm:.0f} words a minute")
    if not 110 <= wpm <= 210: print("CHECK: that pace is unusual. Listen for a cut-off or skipped part before going on")
