#!/usr/bin/env python3
"""Check the plan folder (plan/*.json) against itself and the repository.

usage: check.py              validate; errors on stderr, exit 1 if any
       check.py --sync       first rewrite tools.json from the tools' own docstrings (purpose, usage, tracked),
                             keeping the hand-written fields (use_for, note), adding tools the scan finds and dropping
                             tools whose file is gone; then validate

What is checked:
- every file parses, and has the keys its readers (digest.py) use;
- statuses are from the declared sets; ids are unique; task references (depends_on, focus, stage items' task,
  superseded_by when it names a task) resolve; a 'blocked' task says what blocks it;
- every path named as an artifact, evidence, source or tool exists (paths outside the repository are checked only
  where they exist on this machine, and say so);
- every tool's purpose and usage equal its docstring now (so tools.json cannot drift from the code), and every file
  the scan globs match is listed.
"""
import ast, glob, json, os, subprocess, sys

H = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(H)
TASK_ST = {'pending', 'in_progress', 'blocked', 'done', 'superseded'}
STAGE_ST = {'open', 'in_progress', 'blocked', 'done'}
GOAL_ST = {'open', 'met'}


def load(name):
    with open(os.path.join(H, name)) as f:
        return json.load(f)


def doc_of(path):
    """(purpose, usage) from a tool's docstring or header comment: the first paragraph, and the usage block (the line
    starting 'usage' and the indented or continued lines after it, up to a blank line)."""
    src = open(os.path.join(REPO, path), encoding='utf-8', errors='replace').read()
    if path.endswith('.py'):
        try:
            d = ast.get_docstring(ast.parse(src)) or ''
        except SyntaxError:   # Python 2 sources (run by the game's Python): header comments or the first string
            i = src.find('"""'); j = src.find('"""', i + 3)
            d = src[i + 3:j] if 0 <= i < j else ''
            if not d.strip():
                d = '\n'.join(l.lstrip('#').strip() for l in src.splitlines()[:12] if l.startswith('#'))
    else:
        lines = src.splitlines()
        d = '\n'.join(l[1:].strip() for l in lines[1:12] if l.startswith('#'))
    lines = d.strip().split('\n')
    para = []
    for l in lines:
        if not l.strip(): break
        para.append(l.strip())
    purpose = ' '.join(para)
    usage, on = [], False
    for l in d.split('\n'):
        s = l.strip()
        if not on and s.lower().startswith('usage'):
            on = True; usage.append(s); continue
        if on:
            if not s: break
            usage.append(s)
    if not usage and 'usage:' in purpose:   # a one-line header carrying its usage
        usage = [purpose[purpose.index('usage:'):]]
    return purpose, '\n'.join(usage) or None


def tracked_files():
    r = subprocess.run(['git', '-C', REPO, 'ls-files'], capture_output=True, text=True)
    return set(r.stdout.split())


def scan(spec):
    out = []
    for g in spec['scan']:
        for pat in g['globs']:
            for f in sorted(glob.glob(os.path.join(REPO, pat))):
                rel = os.path.relpath(f, REPO)
                if os.path.basename(rel) in g.get('skip', []): continue
                out.append((rel, g['group']))
    return out


def sync(spec):
    tracked = tracked_files()
    old = {t['path']: t for t in spec['tools']}
    new = []
    for rel, group in scan(spec):
        t = dict(old.get(rel, {}))
        purpose, usage = doc_of(rel)
        t.update(path=rel, group=group, purpose=purpose, usage=usage, tracked=rel in tracked)
        if purpose.startswith('Moved to '): t['forwarder'] = True
        new.append({k: t[k] for k in ('path', 'group', 'purpose', 'usage', 'tracked', 'forwarder', 'use_for', 'note') if k in t})
    gone = sorted(set(old) - {t['path'] for t in new})
    spec['tools'] = new
    with open(os.path.join(H, 'tools.json'), 'w') as f:
        json.dump(spec, f, indent=1, ensure_ascii=False); f.write('\n')
    for g in gone: print(f'sync: {g} is gone; dropped from tools.json', file=sys.stderr)


def exists(p):
    """True, False, or None for a path outside the repository that is not on this machine."""
    p = os.path.expanduser(p)
    if os.path.isabs(p):
        return True if os.path.exists(p) else None
    return os.path.exists(os.path.join(REPO, p))


def main():
    errs, notes = [], []
    if '--sync' in sys.argv: sync(load('tools.json'))
    try:
        mission, stages, tasks, rules, tools, state = (load(n) for n in
            ('mission.json', 'stages.json', 'tasks.json', 'rules.json', 'tools.json', 'state.json'))
    except (OSError, ValueError) as e:
        print(f'plan: {e}', file=sys.stderr); sys.exit(1)

    def path_ok(where, p):
        e = exists(p)
        if e is False: errs.append(f'{where}: {p} does not exist')
        elif e is None: notes.append(f'{where}: {p} is outside the repository and not on this machine')

    # mission
    for k in ('mission', 'benchmark', 'goals', 'phases', 'decision_areas', 'source'):
        if k not in mission: errs.append(f'mission.json: missing {k}')
    path_ok('mission.json source', mission.get('source', ''))
    for g in mission.get('goals', []):
        if g.get('status') not in GOAL_ST: errs.append(f"mission.json: goal {g.get('id')} status {g.get('status')!r}")
    for sect in ('phases', 'decision_areas'):
        for x in mission.get(sect, []):
            if x.get('status') not in STAGE_ST: errs.append(f"mission.json: {x.get('id')} status {x.get('status')!r}")
            for p in x.get('evidence', []): path_ok(f"mission.json {x.get('id')}", p)
    ids_m = {x['id'] for s in ('goals', 'phases', 'decision_areas') for x in mission.get(s, [])}

    # tasks
    T = {}
    for t in tasks.get('tasks', []):
        if t['id'] in T: errs.append(f"tasks.json: id {t['id']} twice")
        T[t['id']] = t
        if t.get('status') not in TASK_ST: errs.append(f"tasks.json: task {t['id']} status {t.get('status')!r}")
        if t.get('status') == 'blocked' and not t.get('blocked_on'): errs.append(f"tasks.json: task {t['id']} blocked on nothing")
        if t.get('status') == 'superseded' and not t.get('superseded_by'): errs.append(f"tasks.json: task {t['id']} superseded by nothing")
        for p in t.get('artifacts', []): path_ok(f"tasks.json task {t['id']}", p)
        for s in t.get('serves', []):
            if s not in ids_m: errs.append(f"tasks.json: task {t['id']} serves unknown {s}")
    for t in T.values():
        for d in t.get('depends_on', []):
            if d not in T: errs.append(f"tasks.json: task {t['id']} depends on unknown task {d}")
    for f in tasks.get('focus', []):
        if f not in T: errs.append(f'tasks.json: focus names unknown task {f}')
        elif T[f]['status'] not in ('in_progress', 'pending'): errs.append(f"tasks.json: focus task {f} is {T[f]['status']}")

    # stages
    path_ok('stages.json source', stages.get('source', ''))
    for s in stages.get('stages', []):
        if s.get('status') not in STAGE_ST: errs.append(f"stages.json: stage {s.get('id')} status {s.get('status')!r}")
        for it in s.get('items', []):
            if it.get('status') not in STAGE_ST: errs.append(f"stages.json: {it.get('id')} status {it.get('status')!r}")
            if it.get('task') is not None and it['task'] not in T: errs.append(f"stages.json: {it['id']} names unknown task {it['task']}")
            if it.get('task') in T:
                ts, ss = T[it['task']]['status'], it['status']
                if (ss == 'done') != (ts in ('done', 'superseded')):
                    errs.append(f"stages.json: {it['id']} is {ss} but task {it['task']} is {ts}")

    # rules
    seen = set()
    for r in rules.get('rules', []):
        if r['id'] in seen: errs.append(f"rules.json: id {r['id']} twice")
        seen.add(r['id'])
        if not r.get('rule') or not r.get('source'): errs.append(f"rules.json: {r['id']} lacks rule or source")

    # tools
    listed = {t['path'] for t in tools.get('tools', [])}
    for rel, _ in scan(tools):
        if rel not in listed: errs.append(f'tools.json: {rel} is not listed (run plan/check.py --sync)')
    tracked = tracked_files()
    for t in tools.get('tools', []):
        if not exists(t['path']): errs.append(f"tools.json: {t['path']} does not exist"); continue
        purpose, usage = doc_of(t['path'])
        if t.get('purpose') != purpose: errs.append(f"tools.json: {t['path']}: purpose differs from its docstring (run --sync)")
        if t.get('usage') != usage: errs.append(f"tools.json: {t['path']}: usage differs from its docstring (run --sync)")
        if t.get('tracked') != (t['path'] in tracked): errs.append(f"tools.json: {t['path']}: tracked flag is stale (run --sync)")
        if not purpose: notes.append(f"tools.json: {t['path']} has no docstring")

    # state
    for k in ('focus', 'awaiting_user', 'working_tree', 'data', 'facts', 'updated'):
        if k not in state: errs.append(f'state.json: missing {k}')
    for f in state.get('facts', []):
        for k in ('fact', 'source'):
            if not f.get(k): errs.append(f"state.json: a fact lacks {k}: {str(f)[:60]}")
    for d in state.get('data', []):
        if d.get('path'): path_ok('state.json data', d['path'])
    for t in state.get('focus', {}).get('tasks', []):
        if t not in T: errs.append(f'state.json: focus names unknown task {t}')

    for n in notes: print('plan: note: ' + n, file=sys.stderr)
    for e in errs: print('plan: ' + e, file=sys.stderr)
    print(f'plan: {len(errs)} error(s)', file=sys.stderr)
    sys.exit(1 if errs else 0)


if __name__ == '__main__':
    main()
