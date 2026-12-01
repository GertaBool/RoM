#!/bin/bash
# Start a game for the play seat, after checking that the mod knows every type the scenario names, and write the game's guide.
# usage: newgame.sh <game root> <scenario.scn> <seat> [seed] [speed] [handicap] [turns]
#   defaults: seed 20261201, GAMESPEED_MARATHON, HANDICAP_NOBLE, 1400 turns.
# Run with the toolchain environment of toolchain/README.md (VCTOOLKIT_DIR, PSDK_DIR, BTS_SDK_DIR, WINEPREFIX). Needs: PLAYBUILD (a build dir from build_dll.sh), and the inputs of mkroot.sh's python layout (HARNESS_PY24,
# HARNESS_BASE_PYTHON, BTS_SDK_DIR) and of env.sh. PLAYRECORDS (default /root/play/records.json): the mod's records.
# The game root gets game.json (what fork.py needs to start the same game from a snapshot), a snapshot every turn
# (play.sh keeps the last two turns and every 25th), play/ (the seat's files) and GUIDE.md (guide.py).
set -e
root=$1; scn=$2; seat=$3; seed=${4:-20261201}; speed=${5:-GAMESPEED_MARATHON}; handicap=${6:-HANDICAP_NOBLE}; turns=${7:-1400}
[ -n "$root" ] && [ -n "$scn" ] && [ -n "$seat" ] || { sed -n '2,8p' "$0"; exit 2; }
H=$(cd "$(dirname "$0")" && pwd)
: "${PLAYBUILD:?a build dir from build_dll.sh}"
REC=${PLAYRECORDS:-/root/play/records.json}
MOD=${HARNESS_MOD:-/root/src/rom}
python3 "$H/check_scenario.py" "$scn" "$REC" || { echo "newgame: the scenario does not fit the mod; not started"; exit 1; }
pgrep -f "harness.exe (scenario|save) .*$(basename "$root")" >/dev/null && { echo "newgame: a harness for $root is running"; exit 1; }
rm -rf "$root"; mkdir -p "$root"; root=$(cd "$root" && pwd)
bash "$H/mkroot.sh" "$root" "$PLAYBUILD" "$MOD" python >/dev/null
cp "$scn" "$root/scenario.scn"
python3 - "$root" "$PLAYBUILD" "$MOD" "$seat" "$scn" "$seed" "$speed" "$handicap" <<'EOF'
import json, os, sys
root, build, mod, seat, scn, seed, speed, handicap = sys.argv[1:]
env = {k: os.environ[k] for k in ('HARNESS_PY24', 'HARNESS_BASE_PYTHON', 'BTS_SDK_DIR', 'HARNESS_WORK') if k in os.environ}
json.dump(dict(build=os.path.abspath(build), mod=os.path.abspath(mod), seat=int(seat), python=True, scenario=os.path.abspath(scn),
               seed=int(seed), speed=speed, handicap=handicap, env=env), open(os.path.join(root, 'game.json'), 'w'), indent=1)
EOF
win=$(echo "Z:$root/scenario.scn" | tr / '\\')
(
  source "$H/env.sh"
  cd "$root"
  export HARNESS_SNAPSHOT=$(seq -s, 0 1 "$turns") HARNESS_PYTHON=1 HARNESS_PLAY=$seat HARNESS_ACTIVE=$seat HARNESS_PLAY_DIR=play
  setsid nohup wine harness.exe scenario "$win" "$speed" "$handicap" "$seed" "$turns" run.jsonl 10 > run.log 2>&1 &
)
for i in $(seq 1 600); do [ -e "$root/play/view.0.txt" ] && break; sleep 1; done
[ -e "$root/play/view.0.txt" ] || { echo "newgame: no first view after 600 s"; tail -5 "$root/run.log"; exit 1; }
python3 "$H/memory.py" "$root/play" 0
python3 "$H/journal.py" update "$root/play" 0
python3 "$H/guide.py" "$root" "$REC"
echo "newgame: $root started, seat $seat; guide $root/GUIDE.md; play with PLAYDIR=$root/play $H/play.sh"
