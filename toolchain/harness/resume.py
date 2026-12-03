#!/usr/bin/env python3
"""Resume a game whose harness stopped (the machine restarted, the process died): start it again from its latest snapshot,
feed the orders it had already processed since that snapshot, check that the seat's state is the one the game last wrote,
and leave the harness running for play.

usage: resume.py <game root>
  (run with the toolchain environment, as newgame.sh)

The old play folder is moved to play.prev<N>; the new play folder numbers its views from 0 again. The DLL of the build
game.json names is copied into the game folder first when it differs (a game moved to a newer build). An order file the old
harness never answered (no reply file) is dropped: give that order again. memory.json and journal.json stay as they are.
The seat's state after the replay must equal the state of the last answered view (all of it but the events since the
last view, and fields a newer build exports that the old state lacks); if not, the harness is stopped and nothing is left running.
"""
import json, os, re, shutil, subprocess, sys, time

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import fork as F


def main():
    root = os.path.abspath(sys.argv[1])
    old = os.path.join(root, 'play')
    game = json.load(open(os.path.join(root, 'game.json')))
    if subprocess.run(['pgrep', '-f', f'harness.exe .*'], capture_output=True).stdout and \
       any(root.replace('/', '\\\\') in l or os.path.basename(root) in l for l in subprocess.run(['pgrep', '-af', 'harness.exe'], capture_output=True, text=True).stdout.splitlines()):
        raise SystemExit(f'a harness for {root} is running')
    # the game's build (game.json) may have changed since the folder was made: its DLL goes in before the harness starts
    dll = os.path.join(game['build'], 'release', 'CvGameCoreDLL.dll')
    here = os.path.join(root, 'CvGameCoreDLL.dll')
    if os.path.exists(dll) and (not os.path.exists(here) or open(dll, 'rb').read() != open(here, 'rb').read()):
        shutil.copy2(dll, here); print(f"DLL of build {game['build']} copied in")
    vs = F.views(old)
    answered = [k for k in vs if os.path.exists(os.path.join(old, f'reply.{k}.txt'))]
    if answered:
        last = max(answered)                 # the state of view last+1 is what the game holds after its orders
        target = last + 1 if os.path.exists(os.path.join(old, f'state.{last + 1}.json')) else last
    else:
        # nothing answered since the folder began (a resume, then a stop): the first view's state is the game's
        if not os.path.exists(os.path.join(old, 'state.0.json')): raise SystemExit('no view with a state to resume from')
        last, target = -1, 0
    T = F.state_turn(old, target)
    snaps = sorted(int(m.group(1)) for f in os.listdir(root) for m in [re.match(r'run\.jsonl\.t(\d+)\.game$', f)] if m)
    snaps = [t for t in snaps if t <= T and os.path.exists(os.path.join(root, f'run.jsonl.t{t}.init'))]
    if not snaps: raise SystemExit(f'no snapshot at or before turn {T}')
    Ts = snaps[-1]
    k0 = min(k for k in vs if F.state_turn(old, k) == Ts)
    n = 1
    while os.path.exists(os.path.join(root, f'play.prev{n}')): n += 1
    prev = os.path.join(root, f'play.prev{n}')
    os.rename(old, prev)
    os.makedirs(old)
    for f in os.listdir(prev):           # an unanswered order file is dropped
        pass
    env = dict(os.environ, **game.get('env', {}))
    seat = str(game['seat'])
    env.update(HARNESS_ACTIVE=seat, HARNESS_PLAY=seat, HARNESS_PLAY_DIR='play', HARNESS_PYTHON='1',
               HARNESS_SNAPSHOT=','.join(str(t) for t in range(Ts, 1401)))
    for ext in ('init', 'game'):
        shutil.copy(os.path.join(root, f'run.jsonl.t{Ts}.{ext}'), os.path.join(root, f'resume.{ext}'))
    cmd = f'source "{H}/env.sh"; cd "{root}" && exec wine harness.exe save resume.init resume.game {1400 - Ts} run.jsonl 10 > run.resume{n}.log 2>&1'
    subprocess.Popen(['bash', '-c', cmd], env=env, start_new_session=True)
    j = 0
    def wait(j, timeout=1800):
        t0 = time.time()
        while not os.path.exists(os.path.join(old, f'view.{j}.txt')):
            if time.time() - t0 > timeout: raise SystemExit(f'no view {j} after {timeout} s')
            time.sleep(0.3)
        time.sleep(0.2)
    for k in range(k0, last + 1):
        wait(j)
        shutil.copy(os.path.join(prev, f'cmd.{k}.txt'), os.path.join(old, f'cmd.{j}.txt'))
        j += 1
    wait(j)
    a = json.load(open(os.path.join(prev, f'state.{target}.json'), encoding='latin-1'))
    b = json.load(open(os.path.join(old, f'state.{j}.json'), encoding='latin-1'))
    a.pop('events', None); b.pop('events', None)
    def common(x, y):
        # a newer build may export more fields than the states written before it: compare what both carry
        if isinstance(x, dict) and isinstance(y, dict): return {k: common(x[k], y[k]) for k in x if k in y}
        if isinstance(x, list) and isinstance(y, list) and len(x) == len(y): return [common(i, j) for i, j in zip(x, y)]
        # a row of mixed fields (a map plot) that gained fields at its end
        if isinstance(x, list) and isinstance(y, list) and len(y) > len(x) and x \
           and any(isinstance(i, str) for i in x) and any(isinstance(i, int) for i in x): return y[:len(x)]
        return y
    b = common(a, b)
    diff = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
    if diff:
        subprocess.run(['pkill', '-f', 'harness.exe save resume.init'])
        raise SystemExit(f'the resumed state differs from the game\'s last state in {diff}; stopped (old play folder kept as {prev})')
    dropped = [k for k in vs if k > last and os.path.exists(os.path.join(prev, f'cmd.{k}.txt'))]
    print(f'resumed {root} at turn {T} from the turn {Ts} snapshot: {last - k0 + 1} order file(s) replayed, the state equals the game\'s last; '
          f'old play folder {prev}' + (f'; unanswered order file(s) {dropped} dropped: give those orders again' if dropped else ''))


if __name__ == '__main__':
    main()
