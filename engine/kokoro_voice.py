"""The free local voice: Kokoro, with the improved recipe tested on episode 3's opening (2026-12-29).

  python3 engine/kokoro_voice.py status                        is it installed? Downloads nothing
  python3 engine/kokoro_voice.py setup                         install it once, outside the repository (about 1 GB). Ask the person first
  python3 engine/kokoro_voice.py make episodes/ep03-slug       voice narration-annotated.txt, check every word, save public/<id>/audio/vo.mp3
      --voice emotional | blend | deeper | female              emotional is the default: the owner's pick (2026-12-29). blend is the same voice, quicker and less expressive
      --out some/file.mp3                                      write there instead and leave the episode's voice alone. Use it for a free draft before a paid take

Don't call kokoro-onnx directly: its defaults are the flat "before" version. What makes this one better:
  1. misaki, the pronunciation library Kokoro was trained with, instead of the package's default eSpeak
  2. two voices blended, with the delivery half of the style vector pushed past the average male reader
  3. related sentences spoken together, so short lines don't sound cut off, then real pauses set between them
  4. tags turned into speed and pauses, the only direction Kokoro can follow
  5. light mastering: warmth, clearer consonants, de-essing, gentle compression, a touch of room, -16.5 LUFS
  6. every group transcribed before and after cutting, and spoken again in smaller groups if a word came out wrong
It runs on the processor and never uses the graphics card. It never replaces a voice it didn't make.
Names it gets wrong: put {"Name": "IPA"} in the episode's pronounce.json, or in brand/pronunciations.json if every video needs it.
"""
import argparse, datetime, difflib, hashlib, json, os, re, shutil, subprocess, sys, tempfile, threading, urllib.request
from concurrent.futures import ThreadPoolExecutor
HOME = os.path.expanduser(os.environ.get("KOKORO_HOME", "~/.cache/kokoro")); PY = os.path.join(HOME, "venv/bin/python"); ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SR = 24000; HOP = 120
URL = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
FILES = {"kokoro-v1.0.onnx": "7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5", "voices-v1.0.bin": "bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d"}
PACKAGES = ["kokoro-onnx==0.7.0", "soundfile==0.14.0", "scipy", "faster-whisper==1.2.1", "spacy==3.8.21", "num2words==0.5.14", "regex", "addict", "en_core_web_sm @ https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.8.0/en_core_web_sm-3.8.0-py3-none-any.whl"]
IMPORTS = "import kokoro_onnx, misaki.en, misaki.espeak, faster_whisper, scipy, soundfile, en_core_web_sm; from faster_whisper.utils import download_model as d; d('small.en', local_files_only=True)"

# The tested voices: blend of voices, how far the delivery is pushed, overall speed
VOICES = {"emotional": ({"am_michael": .5, "am_fenrir": .5}, 2.0, 1.0), "blend": ({"am_michael": .5, "am_fenrir": .5}, 1.4, 1.09), "deeper": ({"am_michael": .6, "am_puck": .4}, 1.3, 1.06), "female": ({"af_heart": 1}, 1.0, 1.0)}
SPEED = {"slowly": .92, "softly": .9, "gently": .92, "sadly": .92, "dramatically": .92, "serious": .95, "calmly": .96, "curious": .97, "warmly": .975, "nervous": .98, "confident": 1., "playful": 1., "surprised": 1., "upbeat": 1.02, "excited": 1.03}
PLAIN = .98; SENTENCE, PARAGRAPH, PARAGRAPH_PAUSE = .58, .85, 1.15; PAUSE = {"short pause": .7, "pause": .75, "long pause": 1.7}
NAMES = {"Marcus": "mˈɑɹkəs", "Walt": "wˈɔlt", "Ellie": "ˈɛli", "Ontario": "ɑntˈɛɹiO"}
MASTER = "aresample=48000,highpass=f=65,equalizer=f=140:t=q:w=0.9:g=1.5,equalizer=f=380:t=q:w=1.1:g=-2,equalizer=f=3400:t=q:w=1:g=1.5,aexciter=amount=1.2:drive=4:freq=6500:ceil=15000,deesser=i=0.25,acompressor=threshold=-22dB:ratio=2.5:attack=12:release=160:makeup=2,aecho=1:1:11|19|29:0.045|0.03|0.02"
LOUD = "loudnorm=I=-16.5:TP=-1.5:LRA=9"

sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
def missing():
    out = [f for f in FILES if not os.path.exists(os.path.join(HOME, f))]
    if not os.path.exists(PY) or subprocess.run([PY, "-c", IMPORTS], capture_output=True).returncode: out.append("its Python packages or the Whisper word checker")
    return out

def setup():
    os.makedirs(HOME, exist_ok=True)
    for f, want in FILES.items():
        p = os.path.join(HOME, f)
        if os.path.exists(p) and sha(p) == want: continue
        print("Downloading", f, flush=True)
        with urllib.request.urlopen(URL + f, timeout=60) as r, open(p + ".part", "wb") as o: shutil.copyfileobj(r, o)
        if sha(p + ".part") != want: os.remove(p + ".part"); sys.exit(f"{f} isn't the file that was tested, so it was deleted. Try again, and stop if it happens twice")
        os.replace(p + ".part", p)
    uv = shutil.which("uv")
    if not os.path.exists(PY):
        if not uv and not (3, 10) <= sys.version_info[:2] <= (3, 13): sys.exit("Needs Python 3.10 to 3.13, or uv (https://docs.astral.sh/uv)")
        subprocess.run([uv, "venv", "-q", "--python", "3.12", os.path.join(HOME, "venv")] if uv else [sys.executable, "-m", "venv", os.path.join(HOME, "venv")], check=True)
    pip = [uv, "pip", "install", "-q", "--python", PY] if uv else [PY, "-m", "pip", "install", "-q"]
    subprocess.run(pip + PACKAGES, check=True); subprocess.run(pip + ["--no-deps", "misaki==0.9.4"], check=True)  # its full install pulls in gigabytes of graphics-card packages
    subprocess.run([PY, "-c", "from faster_whisper.utils import download_model as d; d('small.en')"], check=True)

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("cmd", choices=["status", "setup", "make"]); ap.add_argument("episode", nargs="?"); ap.add_argument("--voice", choices=VOICES, default="emotional"); ap.add_argument("--out"); a = ap.parse_args()
if a.cmd != "make":
    if a.cmd == "setup": setup()
    m = missing(); print(f"NOT INSTALLED: missing {', '.join(m)}. Ask before running setup: it downloads about 1 GB into {HOME}" if m else f"READY: Kokoro is installed in {HOME}"); sys.exit(1 if m else 0)
if not a.episode: sys.exit("make needs the episode folder")
if os.path.realpath(sys.prefix) != os.path.realpath(os.path.join(HOME, "venv")):
    if not all(os.path.exists(os.path.join(HOME, f)) for f in [*FILES, "venv/bin/python"]): sys.exit("Kokoro isn't installed. Run: python3 engine/kokoro_voice.py status")
    os.execv(PY, [PY, os.path.abspath(__file__), *sys.argv[1:]])

ID = json.load(open(os.path.join(a.episode, "episode.json")))["id"]; VO = os.path.join(ROOT, "public", ID, "audio", "vo.mp3"); CARD = os.path.join(os.path.dirname(VO), "voice.json"); OUT = os.path.abspath(a.out or VO)
def ours():
    try: c = json.load(open(CARD)); return c["engine"] == "kokoro" and c["sha256"] == sha(VO)
    except (OSError, KeyError, ValueError): return False
if os.path.exists(VO) and OUT == VO and not ours(): sys.exit(f"{os.path.relpath(VO, ROOT)} wasn't made by Kokoro, so it may be a paid take. Nothing changed. Use --out to write somewhere else")
if a.out and os.path.exists(OUT): sys.exit(f"{a.out} already exists. Nothing changed")

sys.path.pop(0)  # so engine/ files can't shadow a library
import numpy as np, onnxruntime as ort, soundfile as sf
from faster_whisper import WhisperModel
from kokoro_onnx.config import DEFAULT_VOCAB as VOCAB
from misaki import en, espeak
from num2words import num2words
from scipy.signal import resample_poly

# --- words to sounds
guessed = set(); LOCK = threading.RLock(); _fb = espeak.EspeakFallback(british=False)
def fallback(tok): guessed.add(tok.text); return _fb(tok)
G2P = en.G2P(trf=False, british=False, fallback=fallback)
def ipa(s):
    for x, y in (("eɪ", "A"), ("aɪ", "I"), ("aʊ", "W"), ("oʊ", "O"), ("ɔɪ", "Y"), ("tʃ", "ʧ"), ("dʒ", "ʤ"), ("ɚ", "əɹ"), ("ɝ", "ɜɹ"), ("r", "ɹ"), ("g", "ɡ"), ("ː", ""), (".", "")): s = s.replace(x, y)
    v = "aeiouæɑɐəɛɜɪɔʊʌᵻᵊAIOWYQ"; s = re.sub(rf"([ˈˌ])([^{v}ˈˌ ]+)(?=[{v}])", r"\2\1", s)  # Kokoro marks stress on the vowel: fɪˈnɛl is fɪnˈɛl
    bad = [c for c in s if c not in VOCAB]
    if bad: sys.exit(f"Kokoro doesn't know the sound {bad} in /{s}/")
    return s
own = {}
for p in (os.path.join(ROOT, "brand/pronunciations.json"), os.path.join(a.episode, "pronounce.json")):
    if os.path.exists(p): own.update(json.load(open(p, encoding="utf-8")))
names = {**NAMES, **{k: ipa(v.strip("/")) for k, v in own.items()}}
for k, v in list(names.items()): names[k + "'s"] = v + ("ᵻz" if v[-1] in "szʃʒʧʤ" else "s" if v[-1] in "ptkfθ" else "z")
def sounds(t):
    t = re.sub(r"(?<!\S)/([^/\s]+)/", lambda m: f"[name](/{ipa(m[1])}/)", t)  # IPA written straight into the narration
    for k in sorted(names, key=len, reverse=True): t = re.sub(r"(?<![\[\w])" + re.escape(k) + r"(?![\w'\]])", lambda m: f"[{k}](/{names[k]}/)", t)
    with LOCK: s = G2P(t)[0]
    if "❓" in s: sys.exit(f"Can't pronounce something in: {t}")
    return "".join(c for c in s if c in VOCAB)

# --- the annotated narration, as [sentence, speed, pause before it]
note = open(os.path.join(a.episode, "narration-annotated.txt"), encoding="utf-8").read().strip().replace("’", "'").replace("‘", "'"); lost = {}; script = []; speed = PLAIN; fresh = False
for para in re.split(r"\n\s*\n", note):
    gap, first = 0., True; block = []
    for x in re.findall(r"\[[^\]]*\]|[^\[]+", para):
        if x[0] == "[":
            tag = x[1:-1].strip().lower()
            if tag in PAUSE: gap = max(gap, PAUSE[tag])
            elif tag in SPEED: speed = min(speed, SPEED[tag]) if fresh else SPEED[tag]; fresh = True
            else: lost[tag] = lost.get(tag, 0) + 1
            continue
        text = re.sub(r"\s+", " ", re.sub(r'["“”]', "", x)).strip()
        if not re.search(r"\w", text): continue
        for s in re.split(r"(?<=[.!?…])(?<!\b[A-Z]\.)(?<!\bMr\.)(?<!\bMs\.)(?<!\bDr\.)(?<!\bSt\.)(?<!\bMrs\.)\s+(?=[A-Z0-9$'/])", text):
            if first and script: gap = 1.7 if gap >= 1.7 else PARAGRAPH_PAUSE if gap else PARAGRAPH
            block.append([s if s[-1] in ".!?…,:;—" else s + ",", speed, gap or SENTENCE]); gap = 0.; first = False
        fresh = False
    if block: script.append(block)
if not script: sys.exit("narration-annotated.txt has no words")

# --- comparing what was heard with what was written
def words(t):
    t = re.sub(r"(?<!\S)/[^/\s]+/", "name", t)
    t = re.sub(r"\b([A-Za-z])\.(?=[A-Za-z]\b)", r"\1", t.lower().replace("’", "'")); num = lambda s: num2words(float(s) if "." in s else int(s)).replace("-", " ").replace(",", "")
    def money(m):
        d, _, c = m[1].replace(",", "").partition("."); return f" {num(d)} dollars " + (f"{num(c)} cents " if c and int(c) else "")
    t = re.sub(r"\$(\d[\d,]*(?:\.\d\d)?)", money, t).replace("%", " percent "); t = re.sub(r"\d[\d,]*(?:\.\d+)?", lambda m: f" {num(m[0].replace(',', '').rstrip('.'))} ", t)
    return [w for w in re.findall(r"[a-z]+", t.replace("'", "")) if w != "and"]
def same_sound(x, y):
    f = lambda w: re.sub(r"[ˈˌ ]", "", G2P(" ".join(w))[0])
    with LOCK: keep = set(guessed); r = f(x) == f(y); guessed.clear(); guessed.update(keep); return r
def differences(ref, hyp):
    out = [(ref[i:j], hyp[k:l]) for o, i, j, k, l in difflib.SequenceMatcher(None, ref, hyp, autojunk=False).get_opcodes() if o != "equal"]
    return [(x, y) for x, y in out if "".join(x) != "".join(y) and not (x and y and same_sound(x, y))]
unsure = lambda x: bool(x) and all(w in {q for n in [*guessed, *names, "name"] for q in words(n)} for w in x)  # a name Whisper can't be expected to spell

WORKERS = max(1, min(3, (os.cpu_count() or 4) // 4)); opt = ort.SessionOptions(); opt.intra_op_num_threads = 3; MODEL = ort.InferenceSession(os.path.join(HOME, "kokoro-v1.0.onnx"), opt, providers=["CPUExecutionProvider"])
bank = np.load(os.path.join(HOME, "voices-v1.0.bin")); mix, push, fast = VOICES[a.voice]; style = sum(w * bank[k] for k, w in mix.items()) / sum(mix.values()); mean = np.mean([bank[k] for k in bank.files if k[:2] in ("am", "bm")], 0)
style = style.copy(); style[..., 128:] = mean[..., 128:] + push * (style[..., 128:] - mean[..., 128:])  # 0-127 is the timbre, 128-255 the delivery
EARS = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=3, num_workers=WORKERS, local_files_only=True)
def level(x): n = len(x) // HOP; return np.sqrt((x[:n * HOP].reshape(n, HOP) ** 2).mean(1))
def fade(x, n=120): x = x.copy(); r = np.linspace(0, 1, n); x[:n] *= r; x[-n:] *= r[::-1]; return x

def speak(group, nudge=1.):
    """One breath of related sentences -> (a clip for each sentence, the words that came out wrong)."""
    tk = [VOCAB[c] for c in sounds(" ".join(s for s, _, _ in group))]
    if len(tk) > 500: sys.exit(f"Too long for one breath. Split this sentence, or add a [short pause]: {group[0][0]}")
    x = MODEL.run(None, {"tokens": np.array([[0, *tk, 0]], np.int64), "style": style[len(tk) - 1].astype(np.float32), "speed": np.array([np.mean([v for _, v, _ in group]) * fast * nudge], np.float32)})[0].ravel().astype(np.float32)
    heard = []
    for s in EARS.transcribe(resample_poly(x, 2, 3).astype(np.float32), word_timestamps=True, beam_size=1)[0]:
        for w in s.words:
            if heard and not w.word.startswith(" "): heard[-1][1] = w.end; heard[-1][2] += w.word  # "$5" + ",000"
            else: heard.append([w.start, w.end, w.word])
    ref = [words(s) for s, _, _ in group]; hyp = [words(w[2]) for w in heard]; wrong = differences(sum(ref, []), sum(hyp, []))
    r = level(x); quiet = r < r.max() * .006; lo = max(0, np.argmax(~quiet) - 4) * HOP; hi = min(len(x), (len(quiet) - np.argmax(~quiet[::-1]) + 8) * HOP); cuts = []
    if len(group) > 1:
        R, H = "".join(sum(ref, [])), "".join(sum(hyp, [])); blocks = difflib.SequenceMatcher(None, R, H, autojunk=False).get_matching_blocks(); ends = np.cumsum([len("".join(h)) for h in hyp]) if hyp else np.array([0]); at = 0
        for s in ref[:-1]:
            at += len("".join(s)); b = max((b for b in blocks if b.a < at), key=lambda b: b.a, default=blocks[-1]); i = int(abs(ends - (b.b + min(at - b.a, b.size))).argmin())
            if i >= len(heard) - 1: return None, [(["?"], ["?"])] * 9  # couldn't find where one sentence ends
            f, t = max(0, int((heard[i][1] - .18) * SR / HOP)), min(len(quiet), int((heard[i + 1][0] + .22) * SR / HOP)); best, st = (0, 0, 0), None
            for k in range(f, t + 1):
                if k < t and quiet[k]: st = k if st is None else st
                elif st is not None: best = max(best, (k - st, st, k)); st = None
            if best[0] < 4: return None, [(["?"], ["?"])] * 9  # the sentences run together, and a cut would clip a word ("six. She" became "sick")
            cuts.append((best[1] * HOP, best[2] * HOP))
    clips, b = [], lo
    for j in range(len(group)):
        e, nxt = cuts[j] if j < len(cuts) else (hi, 0); tail = min(480, max(0, nxt - e) // 2) if j < len(cuts) else 0
        if e + tail - b < 480: return None, [(["?"], ["?"])] * 9
        clips.append(fade(x[b:e + tail])); b = max(nxt - tail // 2, e)
    if len(clips) > 1 and not bad(wrong):  # listen again after cutting, because that's what viewers hear
        y = np.concatenate([q for (_, _, gap), c in zip(group, clips) for q in (np.zeros(int(gap * SR), np.float32), c)])
        wrong = differences(sum(ref, []), words("".join(s.text for s in EARS.transcribe(resample_poly(y, 2, 3).astype(np.float32), beam_size=1)[0])))
    return clips, wrong

bad = lambda wrong: sum(max(len(x), len(y)) for x, y in wrong if not unsure(x))
def best(group):
    """Speak it together; if a word came out wrong, try smaller groups, then a slightly different speed, and keep the cleanest."""
    clips, wrong = speak(group)
    if clips and not bad(wrong): return clips, wrong
    if len(group) > 1: tries = ((c1 + c2, w1 + w2) for i in range(1, len(group)) for (c1, w1), (c2, w2) in [(best(group[:i]), best(group[i:]))])
    else: tries = (speak(group, n) for n in (.95, 1.05, .9))
    for c, w in tries:
        if c and (not clips or bad(w) < bad(wrong)): clips, wrong = c, w
        if clips and not bad(wrong): break
    return clips, wrong

groups = []
for block in script:
    g = []
    for s in block:
        if g and (len(g) == 3 or abs(s[1] - np.mean([q[1] for q in g])) > .051 or len(sounds(" ".join(q[0] for q in g) + " " + s[0])) > 260): groups.append(g); g = []
        g.append(s)
    groups.append(g)
audio, problems, unspelled = [np.zeros(int(.25 * SR), np.float32)], [], []
pool = ThreadPoolExecutor(WORKERS)
for i, (g, (clips, wrong)) in enumerate(zip(groups, pool.map(best, groups))):
    for (_, _, gap), c in zip(g, clips): audio += [np.zeros(int(gap * SR), np.float32) if len(audio) > 1 else audio[0][:0], c]
    for x, y in wrong: (unspelled if unsure(x) else problems).append(f'"{" ".join(x)}" was heard as "{" ".join(y)}" in: {" ".join(s for s, _, _ in g)}')
    if (i + 1) % 10 == 0 or i + 1 == len(groups): print(f"{i + 1} of {len(groups)} groups", flush=True)

# --- master, then save
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with tempfile.TemporaryDirectory(dir=os.path.dirname(OUT)) as tmp:
    raw, done = os.path.join(tmp, "raw.wav"), os.path.join(tmp, "vo.mp3"); sf.write(raw, np.concatenate(audio + [np.zeros(int(.5 * SR), np.float32)]), SR)
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", f"{MASTER},{LOUD}:print_format=json", "-f", "null", "-"], capture_output=True, text=True, check=True).stderr; j = json.loads(log[log.rindex("{"):log.rindex("}") + 1])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", f"{MASTER},{LOUD}:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true", "-ar", "48000", "-b:a", "192k", done], check=True)
    os.chmod(done, 0o644); os.replace(done, OUT)
if OUT == VO:
    json.dump({"engine": "kokoro", "voice": a.voice, "date": str(datetime.date.today()), "sha256": sha(VO)}, open(CARD, "w"), indent=2)
    if os.path.exists(os.path.join(os.path.dirname(VO), "words.json")): print("NOTE: words.json is older than this take. Run engine/transcribe.py again, and re-time any shots already built")
d = sum(map(len, audio)) / SR; n = len(re.findall(r"\S+", " ".join(s for b in script for s, _, _ in b)))
print(f"WROTE {os.path.relpath(OUT)}: {int(d // 60)}:{int(d % 60):02d}, {n} words, {n / d * 60:.0f} words a minute, voice \"{a.voice}\"")
if guessed: print("LISTEN: pronunciation guessed for", ", ".join(sorted(guessed)) + ". If one is wrong, add it to pronounce.json")
for x in unspelled: print("LISTEN:", x)
if lost: print("NOT PERFORMED: Kokoro can't do", ", ".join(f"[{t}]" for t in sorted(lost)))
for x in problems: print("FIX:", x)
print("CHECK THE LINES ABOVE" if problems else "WORDS OK"); sys.exit(1 if problems else 0)
