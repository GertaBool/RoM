#!/usr/bin/env python3
"""Tests of the code map gate (claude_codemap_gate.py): calls it must refuse, and calls it must let through.

Run: python3 method/hooks/test_codemap_gate.py   (exit 1 on any wrong decision)

The hook runs in this process with the recorded coverage replaced by a fixed set, so the cases do not depend on
which queries happen to be recorded. Cases that need a source tree are skipped when the map's tree is absent.
"""
import contextlib, io, json, os, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'method')); sys.path.insert(0, HERE)
import codegate  # noqa: E402
import claude_codemap_gate as gate  # noqa: E402

D = codegate.SRC
T = tempfile.mkdtemp(prefix='gatetest-')


def fid(name):
    return next(i for i, (n, *_r) in codegate.functions().items() if n.startswith(name))


COV = {fid('CvCity::canTrain(UnitTypes, bool, bool, bool, bool)')}


def decide(tool, ti, cwd=ROOT, cov=COV):
    real = codegate.covered
    codegate.covered = lambda: set(cov)
    out, old = io.StringIO(), sys.stdin
    sys.stdin = io.StringIO(json.dumps({'tool_name': tool, 'tool_input': ti, 'cwd': cwd}))
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()) as err:
            try: gate.main()
            except SystemExit: pass
    finally:
        sys.stdin, codegate.covered = old, real
        os.chdir(ROOT)
    return ('DENY' if '"deny"' in out.getvalue() else 'allow'), err.getvalue()


def B(c): return ('Bash', {'command': c})


_, cf, ca, cb = codegate.functions()[next(iter(COV))]
os.makedirs(os.path.join(T, 'empty'), exist_ok=True)
open(os.path.join(T, 'rd.py'), 'w').write("print(open('%s/CvCity.cpp').read()[:100])\n" % D)
open(os.path.join(T, 'ed.py'), 'w').write("p='%s/CvCity.cpp'\ns=open(p).read()\nopen(p,'w').write(s)\n" % D)
X = os.path.join(os.path.dirname(D), 'XML')   # the map tree's rule XML
WT = os.path.join(T, 'wt', 'Assets', 'CvGameCoreDLL')
os.makedirs(WT, exist_ok=True)
for f in ('CvCity.cpp', 'CvUnit.cpp', 'CvPlot.cpp', 'CvInfos.h'): open(os.path.join(WT, f), 'w').write('x\n')

MUST_DENY = [
    ('Read', {'file_path': f'{D}/CvPlayer.cpp', 'offset': 860, 'limit': 10}),           # CvPlayer::reset, not covered
    ('Read', {'file_path': f'{D}/CvCity.cpp'}),                                         # whole file
    ('Grep', {'pattern': 'canTrain', 'path': D}),
    ('Grep', {'pattern': 'x', 'path': os.path.dirname(D)}),
    ('Grep', {'pattern': 'x', 'path': os.path.join(T, 'wt')}),                           # a worktree holding source
    ('Write', {'file_path': os.path.join(ROOT, 'codemap/queries/index.jsonl'), 'content': '{}'}),
    ('Edit', {'file_path': os.path.join(ROOT, 'codemap/queries/index.jsonl'), 'old_string': 'a', 'new_string': 'b'}),
    B(f'cd {D} && sed -n 12020,12060p CvPlayerAI.cpp'),
    B(f'grep -n CarrierUnitAI {D}/CvInfos.cpp | head'),
    B(f'grep -rn findBiggestArea {os.path.dirname(D)}'),
    B(f'cd {D} && grep -rn foo'),
    B(f'cat {D}/CvCity.cpp'),
    B(f'git -C /root/src/rom show ede8188:Assets/CvGameCoreDLL/CvCity.cpp'),
    B(f'python3 -c "print(open(\'{D}/CvCity.cpp\').read()[:500])"'),
    B(f"python3 - <<'X'\nprint(open('{D}/CvCity.cpp').read()[:300])\nX"),
    B(f'ls {D}/*.cpp | xargs grep -n canTrain'),
    B(f"find {D} -name 'CvCity.cpp' -exec grep -n canTrain {{}} +"),
    B(f"bash -c 'grep -n canTrain {D}/CvCity.cpp'"),
    B(f'echo "$(cat {D}/CvCity.cpp)"'),
    B(f'sort {D}/CvCity.cpp'),
    B(f'tr a a < {D}/CvCity.cpp'),
    B(f'base64 {D}/CvCity.cpp'),
    B(f'dd if={D}/CvCity.cpp bs=1 count=500'),
    B(f'ls {D}/*.cpp | while read f; do grep -n canTrain $f; done'),
    B(f'for f in {D}/Cv*.cpp; do grep -c x $f; done'),
    B(f'cp {D}/CvCity.cpp /tmp/x.txt && cat /tmp/x.txt'),
    B(f'grep -rn canTrain {T}/wt/Assets'),
    B("python3 -c \"import sys; sys.path.insert(0,'method'); import codegate as g; print(open(g.SRC+'/CvCity.cpp').read()[:200])\""),
    B(f'python3 {T}/rd.py'),
    B(f'diff /dev/null {D}/CvCity.cpp'),
    B(f'diff -N -r {T}/empty {D}'),
    B('git -C /root/src/rom diff 4b825dc642cb6eb9a060e54bf8d69288fbee4904 HEAD -- Assets/CvGameCoreDLL/CvCity.cpp'),
    B("echo '{}' >> codemap/queries/index.jsonl"),
    B(f"node -e \"console.log(require('fs').readFileSync('{D}/CvCity.cpp','utf8'))\""),
    B(f'X={D}; grep -n canTrain $X/CvCity.cpp'),
    B(f'git -C /root/src/rom grep -n canTrain'),
    B(f'git -C /root/src/rom log -L :canTrain:Assets/CvGameCoreDLL/CvCity.cpp'),
    # rule XML: read through the records (xmlread.py, pedia.py), never as raw text, however the command is narrowed
    ('Read', {'file_path': f'{X}/GameInfo/CIV4HandicapInfo.xml'}),
    ('Grep', {'pattern': 'x', 'path': X}),
    ('Grep', {'pattern': 'x', 'path': os.path.dirname(D), 'glob': '*.xml'}),
    ('Grep', {'pattern': 'x', 'path': os.path.dirname(D), 'type': 'xml'}),
    B(f'grep -rl HURRY_GOLD {X}'),
    B(f'cd {X} && grep -rl HURRY_GOLD .'),
    B(f'cd /root/src/rom/Assets && grep -rl HURRY_GOLD XML'),
    B(f'cat {X}/GameInfo/CIV4HandicapInfo.xml | head'),
    B(f'sed -n 1,40p {X}/GameInfo/CIV4CivicOptionInfos.xml'),
    B(f'python3 -c "print(open(\'{X}/GameInfo/CIV4HandicapInfo.xml\').read())"'),
    B(f"python3 - <<'E'\nimport re\nprint(re.findall('<Type>', open('{X}/GameInfo/CIV4HandicapInfo.xml').read()))\nE"),
    B(f'cp {X}/GameInfo/CIV4HandicapInfo.xml /tmp/h.xml'),
    B(f"find {X} -name '*.xml' -exec grep -l HURRY {{}} +"),
]
MUST_ALLOW = [
    ('Read', {'file_path': f'{D}/{cf}', 'offset': ca, 'limit': cb - ca + 1}),           # inside the covered function
    ('Read', {'file_path': os.path.join(ROOT, 'fixes/README.md')}),
    ('Grep', {'pattern': 'x', 'path': os.path.dirname(D), 'glob': '*.py'}),
    ('Grep', {'pattern': 'x', 'path': os.path.join(ROOT, 'rulemap')}),
    ('Write', {'file_path': os.path.join(T, 'note.md'), 'content': 'x'}),
    B('toolchain/harness/build_dll.sh /root/src/rom-fix23/Assets/CvGameCoreDLL /root/build/play-fix23 2>&1 | tail -3'),
    B(f'cd {T}/wt && git apply {ROOT}/fixes/0023-ai-crash-guards.patch'),
    B(f'cd /root/src/rom && git diff HEAD > {T}/x.patch'),
    B(f'ls {D} | head'),
    B(f'wc -l {D}/CvCity.cpp'),
    B('sha256sum builds/ai-crash-guards/CvGameCoreDLL.dll'),
    B("grep -n 'CvCity.cpp:2512' rulemap/README.md"),
    B("awk '/^## /{p=($0 ~ /a|b/)} p' fixes/ai-crash-guards/README.md | head"),
    B("python3 codemap/tool/requires.py 'a b c' --from 7398"),
    B(f"python3 codemap/tool/locate.py canTrain"),
    B(f"python3 - <<'E'\np='{WT}/CvCity.cpp'; s=open(p).read(); open(p,'w').write(s.replace('a','a'))\nE"),
    B(f'python3 {T}/ed.py'),
    B(f'cd {T}/wt && git add -A Assets/CvGameCoreDLL && git write-tree --prefix=Assets/CvGameCoreDLL/'),
    B(f'cp -r /root/src/rom-fix23/Assets/CvGameCoreDLL /root/build/tmpx'),
    B('git -C /root/src/rom status --short'),
    B('git -C /root/src/rom diff ede81881b7de HEAD --stat'),
    B(f'diff -r /root/src/rom-fix23/Assets/CvGameCoreDLL {D}'),
    B(f'sed -i "s/a/a/" {WT}/CvCity.cpp'),
    B("python3 - <<'E'\np='rulemap/RUNPLAN.md'; s=open(p).read(); open(p,'w').write(s.replace('CvGame.cpp:805','CvGame.cpp:805'))\nE"),
    B('cat codemap/queries/index.jsonl | tail -1'),
    B(f'cd {D} && ls *.cpp | wc -l'),
    B(f'for f in {D}/Cv*.cpp; do wc -l $f; done'),
    B('python3 method/check_all.py 2>&1 | tail -2'),
    B(f'ls {X}/GameInfo | head'),
    B(f"find {X} -name '*.xml' | wc -l"),
    B(f'python3 research/ai-warfare/tools/xmlread.py /root/src/rom/Assets {T}/rec'),
    B(f'python3 toolchain/harness/pedia.py {T}/rec/records.json HANDICAP_NOBLE'),
]


def main():
    wrong = 0
    for exp, cases in (('DENY', MUST_DENY), ('allow', MUST_ALLOW)):
        for tool, ti in cases:
            got, err = decide(tool, ti)
            ok = got == exp
            wrong += not ok
            if not ok or '-v' in sys.argv:
                print(('ok  ' if ok else 'WRONG'), exp, tool, json.dumps(ti)[:150], err.strip()[:200])
    n = len(MUST_DENY) + len(MUST_ALLOW)
    print(f'{n - wrong} of {n} decisions right')
    sys.exit(1 if wrong else 0)


if __name__ == '__main__':
    main()
