"""check_script.py (added 2027-01-01) — run on the script BEFORE any voice credits are spent.
Bidhan 2027-01-01 on 044: the voice sounds "overly fake excited", it should follow the situation; and dating jokes every time are worn out.
Measured: [excited] was on 0-1 lines a video in 030-041, then 9 of 15 in 043 and 12 of 15 in 044, because check_energy was "fixed" by tagging everything.
FAIL: more than 2 [excited]/[surprised]/[amazed] lines · more than 3 "!" · the same loud tag twice in a row · no per-line "energy" list ·
      a dating joke when one of the last 5 scripts already had one · the same joke world as one of the last 3 scripts ("joke_world").
usage: python check_script.py script_NNN.json"""
import glob, json, os, re, sys
LOUD = ("excited", "surprised", "amazed", "shouting", "shouts", "gasps", "dramatic")
DATE = re.compile(r"\b(my ex|her ex|his ex|exes|dating|first date|on a date|boyfriend|girlfriend|situationship|ghosted|swipe|break-?up|broke up|rebound|red flag|stayed together|tinder)\b", re.I)


def dating(S): return [l[1] for l in S["lines"] if DATE.search(l[1])]


def main():
    p = sys.argv[1]; S = json.load(open(p)); L = S["lines"]; bad = []
    tags = [re.findall(r"\[([^\]]+)\]", l[0]) for l in L]; loud = [i for i, t in enumerate(tags) if any(x.split()[0] in LOUD for x in t)]; ex = sum(l[0].count("!") for l in L)
    if len(loud) > 2: bad.append(f"{len(loud)} loud tags at lines {loud} (max 2: the hook or the ONE big reveal)")
    if any(b - a == 1 for a, b in zip(loud, loud[1:])): bad.append("two loud tags in a row")
    if ex > 3: bad.append(f'{ex} "!" (max 3): punctuation makes the voice shout too')
    if len(S.get("energy", [])) != len(L): bad.append('"energy" missing: one number per line, 1 calm / 2 lively / 3 big')
    n = re.search(r"(\d+)", os.path.basename(p)); n = int(n.group(1)) if n else 10 ** 6; prev = []
    for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "script_*.json")):
        m = re.fullmatch(r"script_(\d+)\.json", os.path.basename(f))
        if m and int(m.group(1)) < n: prev.append((int(m.group(1)), json.load(open(f))))
    prev.sort(key=lambda x: x[0]); mine = dating(S)
    if len(mine) > 1: bad.append(f"{len(mine)} dating lines (max 1)")
    if mine: bad += [f"dating joke again (also in {k}): {mine}" for k, v in prev[-5:] if dating(v)][:1]
    w = S.get("joke_world")
    if not w: bad.append('"joke_world" missing (work, family, money, food, school, home, phone, travel, body, pets, sport, dating ...)')
    else: bad += [f'joke_world "{w}" was used in {k}' for k, v in prev[-3:] if v.get("joke_world") == w]
    for b in bad: print("FAIL", b)
    print("RESULT:", "FAIL" if bad else "PASS"); sys.exit(1 if bad else 0)


if __name__ == "__main__": main()
