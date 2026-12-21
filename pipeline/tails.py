"""tails.py (added 2026-12-05 after Bidhan: "sideway or sideways? crab or crabs? the voices miss the s") — sibilant-aware
line ends. Whisper marks a word's end at the end of its vowel; a final "s"/"z"/"sh" hiss is quiet in plain RMS, so tools
that cropped lines at "last word end + 0.18 s" (trim_words.py) or treated quiet frames as silence cut it off: 016 lost the
s in "For crabs.", "sideways!", "claws.", "stars." (all line ends). sib_end() extends an end time while the 4-11 kHz band
is still clearly above the line's noise floor, so the hiss is kept.
  from tails import sib_end;  t_end = sib_end(mono, sr, t_end)
  python tails.py l3.wav 0.82        -> prints the extended end"""
import numpy as np


def hf_env(mono, sr, fr=0.01):
    from scipy.signal import butter, sosfiltfilt
    hi = min(11000, sr / 2 * 0.95)
    sos = butter(4, [4000, hi], btype="band", fs=sr, output="sos")
    h = sosfiltfilt(sos, mono); n = int(fr * sr); m = len(h) // n
    return 20 * np.log10(np.sqrt((h[:m * n].reshape(m, n) ** 2).mean(1)) + 1e-9)


def sib_end(mono, sr, t_end, max_ext=0.45, pad=0.06):
    """extend t_end (s) while high-band energy stays > floor + 12 dB; returns the new end incl. a small pad"""
    e = hf_env(mono, sr); floor = np.percentile(e, 10)
    k = int(t_end / 0.01); k_max = min(len(e), int((t_end + max_ext) / 0.01)); last = k
    while k < k_max:
        if e[k] > floor + 12: last = k
        elif k - last > 4: break   # 50 ms below the floor -> the hiss is over
        k += 1
    return min(len(mono) / sr, max(t_end, (last + 1) * 0.01 + pad))


def has_sib(mono, sr, t_end, win=0.25, _cache={}):
    """True if a hiss follows t_end (check_final flags a clipped final s). Calibrated on 016 (2026-12-05): a kept s rises
    >= 14 dB above the file's median high-band level AND above the word's own vowel just before it; clipped ones
    ("crab.", "claws.", "sideways!", "stars.") stayed 2-9 dB above the median or fell below the vowel."""
    key = (id(mono), len(mono))
    if key not in _cache: _cache.clear(); e = hf_env(mono, sr); _cache[key] = (e, np.percentile(e, 50))
    e, med = _cache[key]; k = int(t_end / 0.01)
    after = e[max(0, k - 3):k + int(win / 0.01)]; pre = e[max(0, k - 20):max(1, k - 3)]
    if not len(after): return True
    if after.max() - med >= 14 and after.max() >= pre.max(): return True
    # 2026-12-07 (020): words with a strong MID-word sibilant and a softer voiced final z ("terraces", "questions") were false
    # FAILs — the earlier "s" sat in the vowel window. Accept a distinct new burst: >= 18 dB above the median that rises
    # >= 12 dB out of a dip inside the window (a clipped s leaves no burst after the word at all).
    j = int(np.argmax(after))
    if after.max() - med >= 18 and j > 0 and after.max() - after[:j].min() >= 12: return True
    # 2026-12-09 (022): Eric (premade) releases a line-final "z" LATE — "sailors." = vowel ends at whisper's word end, ~0.2 s
    # of near-silence, then a short 2-8 kHz burst 0.25-0.35 s later. Whisper on a crop that stops before the burst hears
    # "sale", with it "sailors" -> the s is there, just outside the 0.25 s window. Accept a SHORT isolated burst up to 0.45 s
    # after the word end: >= 5 dB above the file median for >= 60 ms (not a click), rising >= 25 dB out of a near-silent dip
    # and falling >= 25 dB again within 0.15 s (022 l0: +7.6 dB, 45 dB rise, 50 dB fall)
    # (so the next line's first word — a sustained sound — can't pass for it).
    late = e[k:k + 45]
    if len(late) > 5:
        j = int(np.argmax(late)); tail_ = late[j:j + 16]
        rise = late.max() - late[:j].min() if j > 0 else 0
        # 2026-12-21 (034): Liam's deadpan "For crabs." = 58 dB rise out of silence, +25.8 dB burst 0.17 s after whisper's
        # word end, but its 0.16 s tail only fell 24.3 dB (a long drawn-out "sss") -> a very sharp rise (>= 40 dB) needs
        # only a 20 dB fall. Verified by ear-proxy: whisper small.en hears "crabs." on that line.
        if (j > 3 and late.max() - med >= 5 and rise >= 25 and len(tail_) > 3
                and late.max() - tail_.min() >= (20 if rise >= 40 else 25) and int((late >= med).sum()) >= 6): return True
    return False


if __name__ == "__main__":
    import sys, soundfile as sf
    a, sr = sf.read(sys.argv[1]); a = a.mean(1) if a.ndim > 1 else a
    print(round(sib_end(a, sr, float(sys.argv[2])), 3))
