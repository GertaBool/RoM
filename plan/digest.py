#!/usr/bin/env python3
"""The plan's overview, as the hooks print it (.claude/settings.json: SessionStart and UserPromptSubmit).

usage: digest.py --full              mission, goals, phases, decision areas, stages, focus, open tasks, what waits on the
                                     user, the rules, the uncommitted work, the plan's own check (session start)
       digest.py --brief             focus, open tasks, what waits on the user, the rules' ids, the check (every prompt)
       digest.py tools [word...]     the tools whose path, purpose or use_for holds every word (all tools without words)
       digest.py task <id>           one task with everything recorded for it
       digest.py facts               the rule facts gathered for the focus, with their sources

Prints nothing once every goal in mission.json is 'met': the plan has then done its job.
"""
import json, os, subprocess, sys

H = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(H)


def load(n):
    with open(os.path.join(H, n)) as f:
        return json.load(f)


def check_line():
    r = subprocess.run([sys.executable, os.path.join(H, 'check.py')], capture_output=True, text=True)
    errs = [l for l in r.stderr.splitlines() if l.startswith('plan: ') and not l.startswith('plan: note') and 'error(s)' not in l]
    if not errs: return 'plan check: ok'
    return f'plan check: {len(errs)} error(s), fix them first (python3 plan/check.py; --sync for tool drift):\n  ' + '\n  '.join(errs[:8])


def working_tree():
    sys.path.insert(0, os.path.join(REPO, 'method'))
    try:
        import ledger
        kind = lambda p: ledger.kind_of(p.rstrip('/')) or 'free'
    except Exception:
        kind = lambda p: '?'
    r = subprocess.run(['git', '-C', REPO, 'status', '--porcelain'], capture_output=True, text=True)
    groups = {}
    for l in r.stdout.splitlines():
        groups.setdefault(kind(l[3:]), []).append(l[3:])
    return groups


def open_tasks(tasks):
    return [t for t in tasks['tasks'] if t['status'] in ('in_progress', 'pending', 'blocked')]


def line(t):
    s = f"  #{t['id']} [{t['status']}] {t['title']}"
    if t.get('blocked_on'): s += f" -- blocked on {t['blocked_on']}"
    if t.get('depends_on'): s += f" -- after #{', #'.join(map(str, t['depends_on']))}"
    return s


def main():
    a = sys.argv[1:] or ['--brief']
    mission, stages, tasks, rules, tools, state = (load(n) for n in
        ('mission.json', 'stages.json', 'tasks.json', 'rules.json', 'tools.json', 'state.json'))
    if a[0] in ('--full', '--brief') and all(g['status'] == 'met' for g in mission['goals']):
        return
    T = {t['id']: t for t in tasks['tasks']}
    out = []
    if a[0] == 'tools':
        words = [w.lower() for w in a[1:]]
        for t in tools['tools']:
            text = ' '.join(str(t.get(k) or '') for k in ('path', 'purpose', 'use_for', 'note')).lower()
            if all(w in text for w in words):
                out.append(f"{t['path']}  ({t['group']}{'' if t['tracked'] else ', untracked'})\n  {t['purpose']}")
                if t.get('usage'): out.append('  ' + t['usage'].replace('\n', '\n  '))
                if t.get('use_for'): out.append('  use for: ' + t['use_for'])
                if t.get('note'): out.append('  note: ' + t['note'])
        print('\n'.join(out) or 'no tool matches'); return
    if a[0] == 'task':
        print(json.dumps(T.get(int(a[1]), 'no such task'), indent=1)); return
    if a[0] == 'facts':
        for f in state['facts']: print(f"- {f['fact']}\n  ({f['source']})")
        print('open:'); [print('- ' + o) for o in state['open']]; return

    full = a[0] == '--full'
    out.append('PLAN (plan/: mission.json, stages.json, tasks.json, tools.json, rules.json, state.json; '
               'python3 plan/digest.py tools <word> | task <id> | facts)')
    if full:
        out.append('MISSION: ' + mission['mission'])
        out.append('BENCHMARK: ' + mission['benchmark'])
        out.append('GOALS: ' + '; '.join(f"{g['id']} {g['name']} [{g['status']}]" for g in mission['goals']))
        out.append('PHASES: ' + '; '.join(f"{p['id']} {p['name']} [{p['status']}]" for p in mission['phases']))
        out.append('DECISION AREAS: ' + '; '.join(f"{d['id']} {d['name']} [{d['status']}]" for d in mission['decision_areas']))
        out.append('RULE MAP STAGES: ' + '; '.join(f"{s['id']} {s['name']} [{s['status']}]: " + ', '.join(
            f"{i['id']} [{i['status']}]" for i in s['items']) for s in stages['stages']))
    out.append('FOCUS: ' + ', '.join(f'#{i}' for i in state['focus']['tasks']) + ' -- ' + state['focus']['what'])
    if full:
        out.append('NEXT:\n' + '\n'.join('  - ' + n for n in state['focus']['next']))
    out.append('OPEN TASKS:\n' + '\n'.join(line(t) for t in open_tasks(tasks)))
    out.append('WAITS ON THE USER:\n' + '\n'.join(f"  - {w['what']} ({w['where']})" for w in state['awaiting_user']))
    if full:
        out.append('RULES:\n' + '\n'.join(f"  {r['id']}: {r['rule']}" for r in rules['rules']))
        wt = working_tree()
        tr = state['working_tree']['trailers']
        out.append('UNCOMMITTED (commit only when the user asks):\n' + '\n'.join(
            f"  {k} ({len(v)}; {tr.get(k, '')}): " + ', '.join(v) for k, v in sorted(wt.items())))
    else:
        out.append('RULES (plan/rules.json): ' + ', '.join(r['id'] for r in rules['rules']) +
                   ' -- above all: no handpicking (U3), existing tools first (U4), derive analytically (U5), '
                   'keep the frame and tasks.json current (U6), commit only when asked (U1).')
    out.append(check_line())
    print('\n'.join(out))


if __name__ == '__main__':
    main()
