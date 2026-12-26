#!/bin/bash
# check_all.sh (added 2026-12-07, video 020) — every mandatory pre-scheduling gate for BOTH cuts in one command.
# Why: the gates (PLAYBOOK "WORDS COMPLETE" 2026-12-06, "EQUAL VOICE LEVELS", "Platform flags to avoid", TWO LENGTHS) grew
# into 6 separate commands per cut; a run that forgets one (017's crane, 015's lost "Follow") posts a broken video.
# usage: bash check_all.sh <full_workdir> <short_workdir> <full.mp4> <short.mp4> <script_NNN.json>
# One cut (from 024): bash check_all.sh <wd> <wd> <video.mp4> <video.mp4> <script_NNN.json> [whatif]
# Prints one PASS/FAIL line per gate and exits 1 if any gate FAILs (WARN lines from check_final still need a listen).
P="$(cd "$(dirname "$0")" && pwd)"; FW="$1"; SW="$2"; FV="$(realpath "$3")"; SV="$(realpath "$4")"; SC="$(realpath "$5")"; bad=0
gate() {   # name, dir, command...
  local name="$1" dir="$2"; shift 2
  out=$(cd "$dir" && "$@" 2>&1); rc=$?
  res=$(echo "$out" | grep -E "RESULT" | tail -1)
  if [ $rc -ne 0 ] || echo "$res" | grep -q FAIL; then echo "FAIL  $name  $res"; echo "$out" | grep -E "FAIL|missing|OFF" | head -8; bad=1
  else echo "PASS  $name  $res"; fi
}
dur() { ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"; }
DF=$(dur "$FV"); DS=$(dur "$SV")
# 2026-12-11 (ONE VIDEO EVERYWHERE): the same file passed as both cuts = one 30-45 s video -> no 50-60 s gate
if [ "$FV" != "$SV" ]; then
python3 -c "import sys; sys.exit(0 if 50.0 <= $DF <= 60.0 else 1)" && echo "PASS  full length $DF s (50-60)" || { echo "FAIL  full length $DF s (50-60)"; bad=1; }
else echo "INFO  one cut (same file twice): only the 44-66 s length gate applies"; fi
# 2026-12-14 (027, WHAT IF series, Bidhan 2026-12-12: what-ifs may run up to ~110 s): 6th arg "whatif" -> 30-110 s gate
if [ "$6" = "whatif" ]; then LMAX=110.0; else LMAX=66.0; fi   # 2026-12-27 (Bidhan: ~39 s ends too early, try 1-minute videos): 44-66 s, was 30-45
python3 -c "import sys; sys.exit(0 if 44.0 <= $DS <= $LMAX else 1)" && echo "PASS  short length $DS s (44-$LMAX)" || { echo "FAIL  short length $DS s (44-$LMAX)"; bad=1; }
gate "full words-vs-voice" "$FW" python3 "$P/check_words.py"
gate "full line edges"     "$FW" python3 "$P/check_cuts.py"
gate "short line edges+joins" "$SW" python3 "$P/check_cuts.py" --short
gate "speakers match energy" "$FW" python3 "$P/check_energy.py" --script "$SC"
gate "full voice levels"   "$FW" python3 "$P/check_levels.py"
gate "short voice levels"  "$SW" python3 "$P/check_levels.py"
gate "full edge band"      "$FW" python3 "$P/check_edges.py" "$FV"
gate "short edge band"     "$SW" python3 "$P/check_edges.py" "$SV"
gate "full every word heard"  "$FW" python3 "$P/check_final.py" "$FV" "$SC"
gate "short every word heard" "$SW" python3 "$P/check_final.py" "$SV" "$SC" --short
[ $bad -eq 0 ] && echo "ALL GATES PASS" || echo "SOME GATES FAILED — fix before scheduling"
exit $bad
