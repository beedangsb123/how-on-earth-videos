"""check_final.py (added 2026-12-05 after Bidhan: "girl missed one word" on 015 Kariba) — listen to the FINISHED mp4
and make sure every scripted word of every kept line is actually spoken.
Why: all earlier checks (cut_asr --verify, check_words) run on the line wavs BEFORE the short cut is assembled. On 015 the
short cut's sign-off was cropped by hand to start at "Follow", the crop landed late, and the posted short said
"...please stop digging. For more... next..." — "Follow How On Earth" was lost and no check saw it.
Method: faster-whisper small.en on the final mix (whole file), script words of the kept lines (tags removed, numbers
compared loosely), difflib alignment; prints every script word that is not heard. FAIL if any non-trivial word is missing.
usage:  python check_final.py video.mp4 script_NNN.json [--short] [--start=L:word]
  --short drops the script's "short_drop" lines; script "short_start": {"13": "follow"} (or --start=13:follow) = the
  short cut's cropped line begins at that word."""
import sys, re, json, subprocess, difflib, numpy as np, soundfile as sf, tempfile, os

NUM = {"zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen",
       "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen", "twenty", "thirty", "forty", "fifty", "sixty",
       "seventy", "eighty", "ninety", "hundred", "thousand", "million", "and", "a"}
SMALL = {"a", "the", "and", "of", "to", "in", "it", "is", "so", "for", "on", "at", "by", "s"}


def toks(s):
    s = re.sub(r"\[[^\]]*\]", " ", s).lower().replace("-", " ")
    return [w for w in re.findall(r"[a-z0-9']+", s)]


def norm(w):
    w = w.strip("'")
    if w.isdigit() or re.fullmatch(r"\d+(st|nd|rd|th)", w): return "#"
    if w in NUM - {"and", "a"}: return "#"
    return w[:-2] if w.endswith("'s") else w


def main():
    vid, script = sys.argv[1], sys.argv[2]
    S = json.load(open(script)); drop = set(S.get("short_drop", [])) if "--short" in sys.argv else set()
    drop |= set(S.get("drop", []))   # 2026-12-21 (034): lines generated but cut from the edit (trim_words --drop) are never expected
    want = []; PAUSED = set(); LASTW = set()
    for i, l in enumerate(S["lines"]):
        if i in drop: continue
        ws_ = toks(l[0])
        st = S.get("short_start", {}).get(str(i)) if drop else None   # short cut's last line may start at a word
        for arg in sys.argv:
            if arg.startswith("--start=") and arg[8:].split(":")[0] == str(i): st = arg[8:].split(":")[1]
        if st and st.lower() in ws_: ws_ = ws_[ws_.index(st.lower()):]
        raw = re.sub(r"\[[^\]]*\]", " ", l[0]).split()   # words followed by a pause (punctuation) or ending the line
        pz = {re.sub(r"[^a-z0-9']", "", r.lower()) for r in raw[:-1] if re.search(r"[.,!?;:\u2026-]$", r)} | {re.sub(r"[^a-z0-9']", "", raw[-1].lower())}
        want += [(i, w) for w in ws_]; PAUSED.update((i, w) for w in ws_ if w in pz)
        if ws_: LASTW.add((i, ws_[-1]))   # line-final word = an edit point (where our crops can clip a hiss)
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", vid, "-ac", "1", "-ar", "16000", tmp])
    a, sr = sf.read(tmp); os.remove(tmp)
    from faster_whisper import WhisperModel
    m = WhisperModel("small.en", device="cpu", compute_type="int8")
    segs, _ = m.transcribe(a.astype(np.float32), beam_size=5, word_timestamps=True, condition_on_previous_text=False)  # stops whisper skipping a line
    heard = [(w.word, w.start, w.end) for s in segs for w in s.words]
    # word-level DP alignment (2026-12-05): a script word matches one heard token or two joined ones ("floodwater" /
    # "flood water"), fuzzy (>= 0.7 letter similarity, so "metre"/"meter" pass); numbers ("#") match any number token.
    def sp(w): return norm(w).replace("metre", "meter").replace("colour", "color").replace("centre", "center")
    Wn = [sp(w) for _, w in want]; Hn = [sp(t) for w, _, _ in heard for t in toks(w)]
    Hend = [e for w, _, e in heard for t in toks(w)]
    MON = {"january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"}
    for k in range(1, len(Wn)):   # 2027-01-01 (045): "January second" is written "January 2" by the recogniser -> a date ordinal is a number
        if Wn[k - 1] in MON and Wn[k] in {"first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth"}: Wn[k] = "#"
    for k in range(len(Wn)):   # "a hundred and twenty" -> all number words ("a"/"and" next to a number count as number)
        if Wn[k] in ("a", "and") and ((k + 1 < len(Wn) and Wn[k + 1] == "#") or (k and Wn[k - 1] == "#")): Wn[k] = "#"
        # 2026-12-24 (037): "one point eight billion" is heard as "1.8" -> "point" between two number words is part of the number
        if Wn[k] == "point" and k and Wn[k - 1] == "#" and k + 1 < len(Wn) and Wn[k + 1] == "#": Wn[k] = "#"
    def sim(x, y): return 1.0 if x == y else difflib.SequenceMatcher(None, x, y).ratio()
    n, m_ = len(Wn), len(Hn); INF = 1e9
    D = np.full((n + 1, m_ + 1), INF); D[0, :] = 0.0; D[:, 0] = np.arange(n + 1)   # heard extras before start are free
    B = {}
    for i in range(1, n + 1):
        for j in range(0, m_ + 1):
            best = (D[i - 1, j] + 1.0, (i - 1, j, 0))                      # script word not heard
            if j >= 1:
                best = min(best, (D[i, j - 1] + 0.3, (i, j - 1, -1)))     # extra heard token
                ok1 = Wn[i - 1] == "#" and Hn[j - 1] == "#" or sim(Wn[i - 1], Hn[j - 1]) >= 0.7
                if ok1: best = min(best, (D[i - 1, j - 1], (i - 1, j - 1, 1)))
            if j >= 2 and sim(Wn[i - 1], Hn[j - 2] + Hn[j - 1]) >= 0.8: best = min(best, (D[i - 1, j - 2], (i - 1, j - 2, 1)))
            # 2026-12-18 (031): the reverse — two script tokens heard as ONE word ("air-con" -> "aircon")
            if i >= 2 and j >= 1 and sim(Wn[i - 2] + Wn[i - 1], Hn[j - 1]) >= 0.85: best = min(best, (D[i - 2, j - 1], (i - 2, j - 1, 2)))
            D[i, j] = best[0]; B[(i, j)] = best[1]
    ok = [False] * n; at = [None] * n; i, j = n, int(np.argmin(D[n]))
    while i > 0:
        pi, pj, mt = B[(i, j)]
        if mt == 1: ok[i - 1] = True; at[i - 1] = Hend[j - 1]
        if mt == 2: ok[i - 1] = ok[i - 2] = True; at[i - 1] = at[i - 2] = Hend[j - 1]
        i, j = pi, pj
    missing = [(want[k][0], want[k][1]) for k in range(len(Wn)) if not ok[k] and Wn[k] != "#"]   # numbers are said as digits by ASR
    # 2026-12-19 (032): whisper on the WHOLE mix dropped "How on Earth?" right before "Follow How On Earth" (it collapses a
    # repeated phrase), although a 5 s window of the same mix hears it clearly. Second chance: re-transcribe a window
    # around each line that has unheard words (line times from meta.json + events.json voice_offset in the work dir) and
    # accept a word only if that window really contains it.
    if missing and os.path.exists("meta.json") and os.path.exists("events.json") and not drop:
        MT = json.load(open("meta.json")); off = json.load(open("events.json")).get("voice_offset", 0.0)
        st0 = [off + sum(x["dur"] for x in MT[:q]) for q in range(len(MT))]
        regained = []
        for li in sorted({i for i, _ in missing}):
            if li >= len(MT): continue
            a0, a1 = max(0.0, st0[li] - 0.6), st0[li] + MT[li]["dur"] + 0.4
            sg, _ = m.transcribe(a[int(a0 * sr):int(a1 * sr)].astype(np.float32), beam_size=5, condition_on_previous_text=False)
            hw = [sp(t) for s_ in sg for t in toks(s_.text)]
            for i_, w_ in [x for x in missing if x[0] == li]:   # the window must hold the word as often as the script line says it
                need = sum(1 for q, w2 in want if q == li and sp(w2) == sp(w_))
                if sum(1 for h in hw if sim(sp(w_), h) >= 0.8) >= need: regained.append((i_, w_))
        if regained:
            print("re-heard in a window of the mix (whole-file ASR skipped them):", ", ".join(f"L{i}:{w}" for i, w in regained))
            for k in range(len(Wn)):
                if (want[k][0], want[k][1]) in regained: ok[k] = True
            missing = [x for x in missing if x not in regained]
    # FAIL = a clipped phrase: 2+ consecutive script words (not numbers) unheard. Single unheard words are often ASR
    # mishearings ("crane" -> "crepe") -> WARN: listen to those spots.
    serious = []; run = []
    for k in range(len(Wn) + 1):
        if k < len(Wn) and not ok[k] and Wn[k] != "#": run.append(want[k]); continue
        if len(run) >= 2: serious += run
        if k < len(Wn) and ok[k]: run = []
    # 2026-12-05 (Bidhan: "sideway or sideways? crab or crabs?"): every scripted word ending in an s/z sound must have
    # its hiss in the final mix (whisper writes "crab" when the s is gone, so the check uses the SCRIPT word + its time).
    from tails import has_sib
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", vid, "-ac", "1", "-ar", "44100", tmp])
    b44, sr44 = sf.read(tmp); os.remove(tmp)
    nos = [want[k] for k in range(n) if ok[k] and at[k] is not None and re.sub(r"[^a-z]", "", want[k][1].lower())[-1:] in ("s", "z", "x")
           and len(want[k][1]) >= 3 and "'" not in want[k][1] and want[k] in PAUSED and not has_sib(b44, sr44, at[k])]
    # 2026-12-06 (019): only a LINE-FINAL word is a FAIL — that is where our crops cut (016's clipped s were all line ends).
    # Mid-line words are never edited; a voiced "z" running into the next word ("Seven Wonders, number one") has little
    # hiss and was flagged although nothing was cut -> WARN only (listen to it).
    warn_s = [(i, w) for i, w in nos if (i, w) not in LASTW]; nos = [(i, w) for i, w in nos if (i, w) in LASTW]
    # 2026-12-21 (034): whole-file whisper put Jess's line-final "crabs." ~0.25 s too EARLY (it ran "just for crabs. A bridge
    # for crabs" together), so the hiss, there in the mix 0.14-0.35 s after the real word end, fell outside every window
    # -> second chance at the word end from the work dir's meta.json (cut_asr/realign word times) + events.json voice_offset.
    if nos and os.path.exists("meta.json") and os.path.exists("events.json"):
        mt_ = json.load(open("meta.json")); vo = json.load(open("events.json")).get("voice_offset", 0.0)
        kept = [i for i in range(len(S["lines"])) if i not in drop]
        starts = np.cumsum([0.0] + [x["dur"] for x in mt_]) + vo
        def meta_end(i):
            for j, x in enumerate(mt_):
                if x.get("orig", kept[j] if j < len(kept) else None) == i and x.get("words"): return starts[j] + x["words"][-1][2]
        back_ = [(i, w) for i, w in nos if meta_end(i) is not None and has_sib(b44, sr44, meta_end(i))]
        if back_: print("final s found at the meta.json word end (whisper's time was early):", ", ".join(f"L{i}:{w}" for i, w in back_))
        nos = [x for x in nos if x not in back_]
    serious += [(i, w + " (final s clipped)") for i, w in nos]
    # 2026-12-06 (Bidhan: "more and more signs of incompleteness with words"): the posted 017 said "A crepe lowers me"
    # instead of "A crane" and the check only WARNed. A single missing CONTENT word (4+ letters, not a number word or a
    # symbol whisper writes instead: $ / % / No.) is now a FAIL -> regenerate that line (add_line.py) before posting.
    SOFT = {"dollars", "dollar", "number", "percent", "okay", "mister", "doctor", "versus", "degrees", "feet", "foot", "inches"}
    serious += [(i, w + " (word not heard)") for i, w in missing
                if (i, w) not in serious and len(re.sub(r"[^a-z]", "", w.lower())) >= 4 and re.sub(r"[^a-z]", "", w.lower()) not in SOFT]
    print("final s/z missing:", ", ".join(f"L{i}:{w}" for i, w in nos) or "none")
    if warn_s: print("WARN weak mid-line s/z (not an edit point, listen):", ", ".join(f"L{i}:{w}" for i, w in warn_s))
    print("heard:", " ".join(w.strip() for w, _, _ in heard))
    print(f"script words {len(Wn)}, not heard {len(missing)}: " + ", ".join(f"L{i}:{w}" for i, w in missing))
    print("clipped phrases:", ", ".join(f"L{i}:{w}" for i, w in serious) or "none")
    print("RESULT:", "FAIL" if serious else ("WARN (listen to the single words above)" if missing else "PASS"))
    sys.exit(1 if serious else 0)


if __name__ == "__main__":
    main()
