#!/bin/bash
# The play seat's client (README.md, "The play seat"). usage: PLAYDIR=<root>/play play.sh [orders...]   (each argument one order line; with none, orders from stdin if not a tty)
# Writes cmd.<n>.txt for the pending view.<n>.txt, then waits for reply.<n>.txt and the next view, and prints both.
D=${PLAYDIR:?the play folder: <game root>/play}
n=$(ls $D/view.*.txt 2>/dev/null | sed 's/.*view\.\([0-9]*\)\.txt/\1/' | sort -n | tail -1)
[ -z "$n" ] && { echo "no view yet"; exit 1; }
if [ $# -eq 0 ] && [ -t 0 ]; then cat $D/view.$n.txt; exit 0; fi
[ -e $D/cmd.$n.txt ] && { echo "view $n already answered"; exit 1; }
if [ $# -gt 0 ]; then printf '%s\n' "$@" > $D/cmd.$n.tmp; else cat > $D/cmd.$n.tmp; fi
mv $D/cmd.$n.tmp $D/cmd.$n.txt
m=$((n+1))
for i in $(seq 1 3000); do
  [ -e $D/view.$m.txt ] && break
  if ! pgrep -f 'harness.exe scenario' >/dev/null; then echo "HARNESS EXITED"; tail -5 $D/../run.log; break; fi
  sleep 0.5
done
echo "=== replies"; cat $D/reply.$n.txt 2>/dev/null
echo "=== view $m"; cat $D/view.$m.txt 2>/dev/null
