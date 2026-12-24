"""Word timings from the voiceover:  python3 engine/transcribe.py episodes/ep03-slug
Reads public/<id>/audio/vo.mp3 (the original take, not sped up) and writes words.json: [[start, end, "word"], ...] in story seconds.
Needs one of:  pip install faster-whisper   or   pip install openai-whisper
"""
import json, os, subprocess, sys
import numpy as np
ep = json.load(open(os.path.join(sys.argv[1], "episode.json"))); A = f"public/{ep['id']}/audio"; vo = f"{A}/vo.mp3"
audio = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", vo, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout, "<f4").copy()
model = os.environ.get("WHISPER_MODEL", "small.en")
try:
    from faster_whisper import WhisperModel
    segs, _ = WhisperModel(model, device="cpu", compute_type="int8").transcribe(audio, word_timestamps=True)
    words = [[round(w.start, 2), round(w.end, 2), w.word.strip()] for s in segs for w in s.words]
except ImportError:
    try: import whisper
    except ImportError: sys.exit("Install faster-whisper or openai-whisper first (see the README).")
    words = [[round(w["start"], 2), round(w["end"], 2), w["word"].strip()] for s in whisper.load_model(model).transcribe(audio, word_timestamps=True)["segments"] for w in s["words"]]
json.dump(words, open(f"{A}/words.json", "w")); print(len(words), "words, ends at", words[-1][1] if words else 0)
