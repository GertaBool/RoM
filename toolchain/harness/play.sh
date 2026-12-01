#!/bin/bash
# The play seat's client (README.md, "The play seat"). usage: PLAYDIR=<root>/play play.sh [orders...]   (each argument one order line; with none, orders from stdin if not a tty)
# Writes cmd.<n>.txt for the pending view.<n>.txt, then waits for reply.<n>.txt and the next view, and prints the replies and the
# overview screen (play_screens.py; PLAYSCREENS="diplomacy military ..." prints more screens each turn).
#   play.sh [show]          the current overview
#   play.sh - < orders      orders from stdin, one per line
#   play.sh screen <name>   one screen: overview digest diplomacy civics tiles sites plans tech cities military world
# After each view: per-turn snapshots (newgame.sh writes one every turn, for fork.py) are kept only for the last two turns and every
# 25th; the revealed map is kept only in the last three states (the screens read it from the current one).
D=${PLAYDIR:?the play folder: <game root>/play}
n=$(ls $D/view.*.txt 2>/dev/null | sed 's/.*view\.\([0-9]*\)\.txt/\1/' | sort -n | tail -1)
[ -z "$n" ] && { echo "no view yet"; exit 1; }
H=$(cd "$(dirname "$0")" && pwd)
RECORDS=${PLAYRECORDS:-/root/play/records.json}
show() {   # the overview (screens of state.<k>.json) when the DLL writes the state, else the raw view
  if [ -e $D/state.$1.json ]; then python3 "$H/play_screens.py" "$RECORDS" "$D" $1; for s in ${PLAYSCREENS:-}; do echo; cat $D/screens.$1/$s.txt; done
  else cat $D/view.$1.txt; fi
}
if [ "${1:-}" = screen ]; then cat $D/screens.$n/$2.txt 2>/dev/null || { show $n >/dev/null; cat $D/screens.$n/$2.txt; }; exit 0; fi
if [ $# -eq 0 ] || [ "${1:-}" = show ]; then show $n; exit 0; fi
if [ "${1:-}" = - ]; then shift; fi   # play.sh - : orders from stdin
[ -e $D/cmd.$n.txt ] && { echo "view $n already answered"; exit 1; }
if [ $# -gt 0 ] && [ "${STDIN_ORDERS:-}" != 1 ]; then printf '%s\n' "$@" > $D/cmd.$n.tmp; else cat > $D/cmd.$n.tmp; fi
mv $D/cmd.$n.tmp $D/cmd.$n.txt
m=$((n+1))
for i in $(seq 1 3000); do
  [ -e $D/view.$m.txt ] && break
  if ! pgrep -f 'harness.exe (scenario|save)' >/dev/null; then echo "HARNESS EXITED"; tail -5 $D/../run.log; break; fi
  sleep 0.5
done
echo "=== replies"; cat $D/reply.$n.txt 2>/dev/null
echo "=== turn view $m"; [ -e $D/view.$m.txt ] && show $m
python3 - "$D" $m <<'PRUNE' 2>/dev/null || true
import json, os, re, sys
d, m = sys.argv[1], int(sys.argv[2])
root = os.path.dirname(os.path.abspath(d))
st = os.path.join(d, f'state.{m}.json')
if os.path.exists(st):
    T = int(re.search(r'"turn":(\d+)', open(st, encoding='latin-1').read(400)).group(1))
    for f in os.listdir(root):
        x = re.match(r'run\.jsonl\.t(\d+)\.(init|game|game\.idx)$', f)
        if x and int(x.group(1)) % 25 and int(x.group(1)) < T - 1: os.remove(os.path.join(root, f))
for k in range(max(0, m - 12), m - 2):
    p = os.path.join(d, f'state.{k}.json')
    if not os.path.exists(p): continue
    S = json.load(open(p, encoding='latin-1'))
    if 'map' in S:
        del S['map']; json.dump(S, open(p, 'w'))
PRUNE
[ -e $D/state.$m.json ] && python3 "$H/memory.py" "$D" $m 2>/dev/null || true
[ -e $D/state.$m.json ] && python3 "$H/journal.py" update "$D" $m 2>/dev/null || true
[ -e $D/state.$m.json ] && python3 - "$H" "$D" $m "$RECORDS" <<'SWEEP' 2>/dev/null || true
import sys; sys.path.insert(0, sys.argv[1])
import journal, play_screens as P
t = journal.sweep(P.Rules(sys.argv[4]), sys.argv[2], int(sys.argv[3]))
if t: print('\n' + t)
SWEEP
