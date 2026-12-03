"""add_line.py (added 2026-12-03, video 016) — add ONE line to an already generated eleven_v3 dialogue without paying for
the whole dialogue again. Use when the cut lands under 50 s (016: fast Australian voices -> 44.9 s of voice) or a line is
missing. The line is generated alone (eleven_v3 TTS, same voice id + stability as the script), spliced into dialogue.wav
in the quietest frame of the pause before line `at` (the old dialogue.wav is kept as dialogue_orig.wav), and inserted into
the script JSON at index `at` (later "short_drop" indices are shifted). Then run cut_asr.py <script> as usual.
usage (work dir with dialogue.wav + script):  python add_line.py script.json AT SPEAKER "spoken text" "CAPTION TEXT" [gap_s]
Costs only that line's characters. Key: env ELEVENLABS_API_KEY or /home/claude/.elevenlabs_key (never commit it)."""
import json, os, sys, subprocess, urllib.request
import numpy as np, soundfile as sf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cut_asr import load16, model, norm
import re

API = "https://api.elevenlabs.io/v1"


def key():
    return os.environ.get("ELEVENLABS_API_KEY") or open("/home/claude/.elevenlabs_key").read().strip()


def tts(voice, text, stability):
    body = json.dumps({"text": text, "model_id": "eleven_v3", "voice_settings": {"stability": stability}}).encode()
    req = urllib.request.Request(f"{API}/text-to-speech/{voice}?output_format=mp3_44100_128", body,
                                 {"xi-api-key": key(), "Content-Type": "application/json"})
    open("add_line.mp3", "wb").write(urllib.request.urlopen(req, timeout=180).read())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "add_line.mp3", "-ar", "44100", "-ac", "1", "add_line.wav"], check=True)
    a, sr = sf.read("add_line.wav")
    w = int(0.01 * sr); n = len(a) // w; r = np.sqrt((a[:n * w].reshape(n, w) ** 2).mean(1)); on = np.where(r > 0.04 * r.max())[0]
    return a[max(0, (on[0] - 5) * w):min(len(a), (on[-1] + 15) * w)], sr   # crop lead/trail silence


if __name__ == "__main__":
    sp, at, spk, text, cap = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
    gap = float(sys.argv[6]) if len(sys.argv) > 6 else 0.3
    S = json.load(open(sp))
    voice = S["voices"][spk]["el"]; stab = S.get("settings", {}).get("stability", 0.0)
    if not os.path.exists("dialogue_orig.wav"): os.rename("dialogue.wav", "dialogue_orig.wav")
    a, sr, a16 = load16("dialogue_orig.wav")
    if a.ndim > 1: a = a.mean(1)
    # find the pause before the first word of line `at` (old numbering) via the recogniser
    segs, _ = model().transcribe(a16, word_timestamps=True)
    asr = [(norm(w.word), w.start, w.end) for s in segs for w in s.words]
    first = norm(re.sub(r"\[[^\]]*\]", "", S["lines"][at][0]).split()[0]); prev_last = norm(re.sub(r"\[[^\]]*\]", "", S["lines"][at - 1][0]).split()[-1])
    cand = [k for k in range(1, len(asr)) if asr[k][0] == first and asr[k - 1][0] == prev_last]
    if not cand: sys.exit(f"could not find the pause between '{prev_last}' and '{first}' in the dialogue")
    g0, g1 = asr[cand[0] - 1][2], asr[cand[0]][1]
    w = int(0.01 * sr); n = len(a) // w; r = np.sqrt((a[:n * w].reshape(n, w) ** 2).mean(1))
    f0, f1 = int(g0 * 100), max(int(g0 * 100) + 1, int(g1 * 100)); cut = (f0 + int(np.argmin(r[f0:f1]))) * w
    line, sr2 = tts(voice, text, stab); assert sr2 == sr, (sr2, sr)
    sil = np.zeros(int(gap * sr))
    sf.write("dialogue.wav", np.concatenate([a[:cut], sil, line, sil, a[cut:]]), sr)
    S["lines"].insert(at, [text, cap, spk, "neutral"])
    if "short_drop" in S: S["short_drop"] = [d + (d >= at) for d in S["short_drop"]]
    json.dump(S, open(sp, "w"), indent=1)
    print(f"inserted {len(line) / sr:.2f} s at {cut / sr:.2f} s; script now {len(S['lines'])} lines; chars {len(text)}")
