#!/bin/bash
# The play seat's order battery (battery.py) on one DLL build from one snapshot.
# usage: battery.sh <build dir from build_dll.sh> <run dir> <seed> <records.json> <snapshot prefix>...
#   The seed picks one of the snapshot prefixes (<prefix>.init and <prefix>.game, written by HARNESS_SNAPSHOT) and the
#   cases; the run dir gets the game folder, run.log and battery.json (read by the run variable orders_consistent).
#   Seat 6 (BATTERY_SEAT for another) with the mod's Python, as the play games are run. Needs env.sh's Wine and the HARNESS_* inputs of mkroot.sh.
set -e
build=$1; run=$2; seed=$3; rec=$4; shift 4
snaps=("$@")
H=$(cd "$(dirname "$0")" && pwd)
snap=${snaps[$((seed % ${#snaps[@]}))]}
rm -rf "$run"; mkdir -p "$run"
bash "$H/mkroot.sh" "$run" "$build" "${HARNESS_MOD:-/root/src/rom}" python >/dev/null
cp "$snap.init" "$run/start.init"; cp "$snap.game" "$run/start.game"
echo "snapshot $snap" > "$run/battery.log"
seat=${BATTERY_SEAT:-6}
( cd "$run" && HARNESS_PYTHON=1 HARNESS_ACTIVE=$seat HARNESS_PLAY=$seat HARNESS_PLAY_DIR=play \
    wine harness.exe save start.init start.game 1 run.jsonl 10 20000 > run.log 2>&1 ) &
for i in $(seq 1 600); do [ -e "$run/play/state.0.json" ] && break; sleep 1; done
python3 "$H/battery.py" "$run/play" "$seed" "$rec" "$run/battery.json" >> "$run/battery.log" 2>&1 || echo "battery failed" >> "$run/battery.log"
pkill -f "harness.exe save start.init start.game 1 run.jsonl" 2>/dev/null || true
wait 2>/dev/null || true
tail -1 "$run/battery.log"
