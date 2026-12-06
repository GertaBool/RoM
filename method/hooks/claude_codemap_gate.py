#!/usr/bin/env python3
"""Claude Code PreToolUse hook (Read, Grep, Bash, Write, Edit): DLL source is read through the code map.

- Read of a DLL source file (Cv*.cpp, .h, .inl of the map, in any tree): allowed only for lines of functions
  in a recorded closure (codemap/tool/requires.py) or lines outside every function. A whole-file read is
  such a range too. Another tree's file counts only when it has as many lines as the map tree's file.
- Grep over DLL source (a source file, or a folder holding, below or above source), unless a glob or type
  limits it to other files: refused; codemap/tool/locate.py finds the functions instead.
- Bash, by default refused: a command segment that touches DLL source (a path into or above a source tree,
  a source file named in a source folder, a glob over one) is allowed only with a verb that does not print
  file contents (ls, wc, cp into a source tree, git apply/status/diff..., the build scripts, the code map's
  tools). Wrappers are unpacked and checked as commands too: bash -c, $(...), backticks, xargs, find -exec,
  loops over source names, interpreter code (python -c, heredocs, script files outside the repo's tools).
  Interpreter code that names source may edit it (it writes and prints nothing); otherwise it is refused.
  Variables assigned in the command are expanded. Diffs between trees are allowed; a diff against nothing
  (/dev/null, -N, the empty tree) prints whole files and is refused.
- The game's rule XML (any file or folder under an Assets/XML or Assets/Modules tree, any .xml under /root/, and
  the folders above such a tree) is read only through the resolved records: research/ai-warfare/tools/xmlread.py
  writes records.json (load order and module merges as the DLL does them; run it on the base game's Assets for the
  kinds the mod does not ship), toolchain/harness/pedia.py reads it. Read, Grep (unless its glob or type names
  other files) and Bash verbs that print file contents are refused on it, as is interpreter code that opens it and
  copying it outside a game tree; the repo's own tools run. A retry that narrows the path, glob or tool to slip
  past a refusal is the same read: the rule is the source of the facts, not the wording of the command.
- Write/Edit, and Bash writes, to codemap/queries/ (the records the gate trusts): refused; only requires.py
  writes them.
Refusals say what to run. If the hook itself fails, it allows the call and says so (a broken gate must not
stop the session). Rules and reasons: method/codegate.py, method/README.md.
"""
import glob, json, os, re, shlex, sys

ROOT = os.environ.get('CLAUDE_PROJECT_DIR') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'method'))

SOURCE_GLOBS = ('/root/src/*/Assets/CvGameCoreDLL', '/root/src/*/CvGameCoreDLL', '/root/src/*/*/CvGameCoreDLL',
                '/root/build/*', '/root/harness-work/dllsrc.*', '/tmp/*/CvGameCoreDLL')
# verbs that, given a source path, do not print its contents
SAFE = {'ls', 'wc', 'stat', 'sha256sum', 'sha1sum', 'md5sum', 'cksum', 'rm', 'rmdir', 'mkdir', 'touch', 'chmod', 'chown',
        'du', 'realpath', 'readlink', 'basename', 'dirname', 'test', '[', '[[', 'echo', 'printf', 'true', 'false', 'file',
        'wine', 'make', 'export', 'read', 'patch', 'cd', 'pushd', 'popd', 'unset', 'sleep', 'wait', 'kill', 'pkill'}
COPY = {'cp', 'mv', 'ln', 'rsync', 'install'}
INTERP = re.compile(r'^(python[\d.]*|node|nodejs|perl|ruby|php|lua|Rscript|julia|deno|bun)$')
SHELLS = {'bash', 'sh', 'zsh', 'dash', 'ksh'}
WRAPPERS = {'time', 'sudo', 'nice', 'nohup', 'command', 'builtin', 'exec', 'stdbuf', 'ionice', 'chronic', 'unbuffer'}
KEYWORDS = {'do', 'then', 'else', 'elif', 'if', 'while', 'until', '!', '{', '}', '(', ')', 'done', 'fi', 'esac'}
TRUSTED = ('codemap/tool/', 'toolchain/', 'method/')     # the repo's own tools: run, not scanned
PATTERN_SOURCEISH = r'CvGameCoreDLL|[.](cpp|h|inl)[^a-z]|/root/src|/root/build|dllsrc|codemap/queries'
XML_RX = re.compile(r'/assets/(xml|modules)(/|$)', re.I)
XML_TRUSTED = TRUSTED + ('research/ai-warfare/tools/',)   # the repo's tools that read XML as the DLL loads it
GAME_TREES = ('/root/src/', '/root/play/', '/root/harness-work/', '/root/build/')
HINT_XML = ('Game rule XML is read through the resolved records, not as raw files: research/ai-warfare/tools/xmlread.py '
            '<Assets dir> <out dir> writes records.json (Assets/XML and the loaded modules, merged as the DLL loads them; '
            'run it on the base game\'s Assets for kinds the mod does not ship), and toolchain/harness/pedia.py <records.json> '
            '<TYPE> | find <regex> | unlocks <TECH> reads it. Narrowing the path, glob or tool to slip past this refusal is '
            'the same read and is refused.')
EMPTY_TREE = '4b825dc642cb6eb9a060e54bf8d69288fbee4904'
HINT = ('Read functions, not lines: find them with codemap/tool/locate.py <regex>, record the question\'s closure with '
        'codemap/tool/requires.py "<question>" --from <functions>, read its listing, then read inside those functions with '
        'the Read tool.')


def is_xml_data(path):
    """A file or folder of the game's rule XML: inside an Assets/XML or Assets/Modules tree, or an .xml under /root/."""
    p = os.path.realpath(path)
    return bool(XML_RX.search(p + '/')) or (p.lower().endswith('.xml') and p.startswith('/root/'))


def above_xml(path):
    """A folder under /root/ that holds a rule XML tree below it (a mod's Assets, the mod, the folder of mods)."""
    p = os.path.realpath(path)
    if not p.startswith('/root/') or not os.path.isdir(p): return False
    for pat in ('XML', 'Modules', 'Assets/XML', '*/Assets/XML', '*/*/Assets/XML', 'Mods/*/Assets/XML', '*/Mods/*/Assets/XML'):
        if any(os.path.isdir(d) and XML_RX.search(os.path.realpath(d) + '/') for d in glob.glob(os.path.join(p, pat))):
            return True
    return False


def deny(reason):
    print(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'deny',
                                             'permissionDecisionReason': 'code map gate: ' + reason}}))
    sys.exit(0)


class Gate:
    def __init__(self, g):
        self.g = g
        self.qdir = os.path.realpath(g.QDIR)
        self.known = {os.path.realpath(g.SRC)}
        for pat in SOURCE_GLOBS:
            for d in glob.glob(pat):
                if os.path.isdir(d) and self.holds_source(d): self.known.add(os.path.realpath(d))

    def holds_source(self, d):
        try: return sum(1 for f in os.listdir(d) if f in self.g.by_file()) >= 3
        except OSError: return False

    def overlaps(self, path):
        """True when reading or searching `path` would reach DLL source."""
        p = os.path.realpath(path)
        if os.path.isfile(p): return self.g.is_source(p)
        if not os.path.isdir(p):
            return '/cvgamecoredll/' in p.lower() + '/' and p.lower().endswith(self.g.SRC_SUFFIX)
        pre = p.rstrip('/') + '/'
        if any(d == p or d.startswith(pre) or p.startswith(d + '/') for d in self.known): return True
        if self.holds_source(p): return True
        for pat in ('CvGameCoreDLL', '*/CvGameCoreDLL', '*/*/CvGameCoreDLL', '*/*/*/CvGameCoreDLL'):
            if any(self.holds_source(d) for d in glob.glob(os.path.join(p, pat))): return True
        return '/cvgamecoredll' in p.lower() and self.holds_source(p)

    def is_source_place(self, path):
        """A destination where a copy of source stays source (a source tree, a build folder)."""
        p = os.path.realpath(path)
        return (self.overlaps(p) or '/cvgamecoredll' in p.lower() or p.startswith(('/root/build/', '/root/src/', '/root/harness-work/')))


# ---------- the command parser ----------

def split_unquoted(l):
    """l split at &&, ||, ;, & and | outside quotes; each part with the separator before it."""
    parts, cur, q, i, sep = [], '', None, 0, ';'
    while i < len(l):
        c = l[i]
        if q:
            if c == '\\' and q == '"' and i + 1 < len(l): cur += l[i:i + 2]; i += 2; continue
            if c == q: q = None
            cur += c
        elif c in ('"', "'"): q = c; cur += c
        elif c == '\\' and i + 1 < len(l): cur += l[i:i + 2]; i += 2; continue
        elif l.startswith(('&&', '||'), i): parts.append((sep, cur)); cur, sep = '', ';'; i += 2; continue
        elif c == '|' : parts.append((sep, cur)); cur, sep = '', '|'
        elif c in ';&' and not (c == '&' and (cur.rstrip().endswith(('>', '<')) or l[i + 1:i + 2] == '>')): parts.append((sep, cur)); cur, sep = '', ';'
        else: cur += c
        i += 1
    parts.append((sep, cur))
    return parts


def substitutions(s):
    """The bodies of $(...), `...` and <(...) / >(...) in s, outermost first."""
    out, i = [], 0
    while i < len(s):
        if s.startswith(('$(', '<(', '>('), i) and not s.startswith('$((', i):
            depth, j = 1, i + 2
            while j < len(s) and depth:
                depth += {'(': 1, ')': -1}.get(s[j], 0); j += 1
            out.append(s[i + 2:j - 1]); i = j
        elif s[i] == '`':
            j = s.find('`', i + 1)
            if j < 0: break
            out.append(s[i + 1:j]); i = j + 1
        else: i += 1
    return out


def segments(cmd):
    """[(separator, segment text, heredoc body or None)]: heredoc bodies go with the segment that opened them."""
    out, lines, k = [], cmd.split('\n'), 0
    while k < len(lines):
        l = lines[k]; k += 1
        parts = split_unquoted(l)
        for sep, seg in parts:
            m = re.search(r"<<-?\s*(['\"]?)(\w+)\1", seg)
            body = None
            if m:
                end, b = m.group(2), []
                while k < len(lines) and lines[k].strip() != end: b.append(lines[k]); k += 1
                k += 1; body = '\n'.join(b)
                seg = seg[:m.start()] + seg[m.end():]
            out.append((sep, seg, body))
    return out


def expand(tok, env):
    def rep(m):
        n = m.group(1) or m.group(2)
        return env.get(n, m.group(0))
    return re.sub(r'\$\{(\w+)\}|\$(\w+)', rep, tok)


# ---------- the checks ----------

class Bash:
    def __init__(self, gate, cwd, env=None, depth=0):
        self.G, self.g, self.cwd, self.env, self.depth = gate, gate.g, cwd, dict(env or {}), depth
        self.src_seen = False      # a segment so far named source (for xargs, $var and loops later)

    def path(self, v):
        return os.path.normpath(os.path.join(self.cwd, os.path.expanduser(v)))

    def touches(self, v):
        """True when the argument v names DLL source (a file, a folder holding it, a glob over it)."""
        if not v or v in ('-', '--'): return False
        if '=' in v and not v.startswith('/'): v = v.split('=', 1)[1]
        if not v: return False
        if '$' in v:   # unknown variable: judged by the file name it ends with
            return os.path.basename(v) in self.g.by_file() or bool(re.search(r'CvGameCoreDLL(/|$)', v))
        p = self.path(v)
        if any(c in v for c in '*?['):
            hits = glob.glob(p)[:200]
            return any(self.G.overlaps(h) for h in hits) or (not hits and self.G.overlaps(os.path.dirname(p)))
        if os.path.exists(p): return self.G.overlaps(p)
        for e in re.findall(r'[\w./~-]+\.(?:cpp|h|inl)\b', v):   # a file named inside an argument
            if os.path.basename(e) in self.g.by_file() and self.G.overlaps(os.path.dirname(self.path(e)) or self.cwd): return True
        return False

    def touches_xml(self, v):
        """True when the argument v names rule XML (a file, a folder holding it, a glob over it)."""
        if not v or v in ('-', '--') or v.startswith('-'): return False
        if '=' in v and not v.startswith('/'): v = v.split('=', 1)[1]
        if not v: return False
        if '$' in v: return bool(XML_RX.search(v + '/')) or v.lower().endswith('.xml')
        p = self.path(v)
        if any(c in v for c in '*?['):
            hits = glob.glob(p)[:200]
            return any(is_xml_data(h) or above_xml(h) for h in hits) or (not hits and (is_xml_data(p) or XML_RX.search(p + '/') is not None))
        if not os.path.exists(p) and '/' not in v and not v.lower().endswith('.xml'): return False   # a word, not a path
        return is_xml_data(p) or above_xml(p)

    def xml_trusted(self, a):
        return bool(a) and (a.startswith(XML_TRUSTED) or os.path.realpath(self.path(a)).startswith(
            tuple(os.path.join(ROOT, t) for t in XML_TRUSTED)))

    def check_xml(self, verb, rest, named, seg):
        """Refuse a verb that would print rule XML given to it; the records are the route."""
        if verb in SAFE or verb in ('cd', 'for', 'case'): return
        if verb in SHELLS or verb in ('xargs', 'parallel', 'watch', 'eval'): return   # their inner commands are checked
        if INTERP.match(verb):
            script = next((a for a in rest if not a.startswith('-')), None)
            if script and self.xml_trusted(script) and not any(f in rest for f in ('-c', '-e', '-E', '-r')): return
            deny(f'{verb} given rule XML ({named[0]}). ' + HINT_XML)
        if verb in COPY:
            ops = [a for a in rest if not a.startswith('-')]
            if len(ops) >= 2 and not (is_xml_data(self.path(ops[-1])) or self.path(ops[-1]).startswith(GAME_TREES)):
                deny(f'`{verb}` would copy rule XML ({named[0]}) to {ops[-1]}, outside every game tree, where it could be read '
                     f'as raw text. ' + HINT_XML)
            return
        if verb == 'find':
            for flag in ('-exec', '-execdir', '-ok', '-okdir'):
                if flag in rest:
                    k = rest.index(flag) + 1
                    if k < len(rest) and os.path.basename(rest[k]) not in SAFE:
                        deny(f'`find {flag} {rest[k]}` would read rule XML. ' + HINT_XML)
            return
        if verb == 'git':   # diffs between revisions are allowed, as for source; these print the files themselves
            if not (any(a in rest for a in ('show', 'blame', 'grep', 'cat-file')) or
                    ('log' in rest and any(a in ('-p', '--patch', '-L') or a.startswith('-L') for a in rest))): return
        if verb == 'sed' and any(a.startswith('-i') for a in rest) and '-n' not in rest: return   # an edit, prints nothing
        deny(f'`{verb}` would read rule XML ({named[0]}) as raw text. ' + HINT_XML)

    def code_names_xml(self, text):
        for e in re.findall(r'["\'](/[^"\'\s]+)["\']', text):
            if self.touches_xml(expand(e, self.env)): return True
        return bool(re.search(r'/assets/(xml|modules)\b|/root/[\w./-]*\.xml\b', text, re.I))

    def code_names_source(self, text):
        for e in re.findall(r'[\w./~${}-]*(?:\.(?:cpp|h|inl)\b|CvGameCoreDLL(?=[/\'"]))', text):
            if self.touches(expand(e, self.env)): return True
            if os.path.basename(e) in self.g.by_file() and re.search(r'\b(SRC|CODEMAP_SRC|CvGameCoreDLL|/root/src|/root/build|dllsrc)\b', text):
                return True
        for e in re.findall(r'["\'](/[^"\'\s]+)["\']', text):
            if self.touches(e): return True
        return bool(re.search(r'\b(codegate\.SRC|CODEMAP_SRC)\b', text) and re.search(r'open\(|read|listdir|glob|walk', text))

    def check_code(self, verb, text, origin):
        if text and not self.xml_trusted(origin) and self.code_names_xml(text) and re.search(
                r'open\(|read|listdir|glob|walk|parse|ElementTree|minidom|lxml|cat |grep|sed ', text):
            deny(f'{verb} code ({origin}) opens rule XML. ' + HINT_XML)
        if not text or not self.code_names_source(text): return
        writes = re.search(r'\.write\(|write_text\(|writeFileSync|os\.replace|shutil\.(copy|move)', text)
        # what the code does, its string literals removed (text it writes into files may mention print)
        bare = re.sub(r'(?s)(\'\'\'|""").*?\1', '', text)
        bare = re.sub(r'(?<!\\)"(?:\\.|[^"\\\n])*"|(?<!\\)\'(?:\\.|[^\'\\\n])*\'', '', bare)
        prints = re.search(r'\bprint\b|sys\.stdout|sys\.stderr|console\.log|\bputs\b|\bsay\b|pprint|logging\.|\bexec\b|\beval\b', bare)
        if writes and not prints: return
        deny(f'{verb} code ({origin}) names DLL source and {"prints" if prints else "does not write it"}. Code may edit source '
             f'(write, print nothing); it may not read it out. ' + HINT)

    def qdir_write(self, toks, redirs):
        q = self.G.qdir
        for t in redirs:
            if os.path.realpath(self.path(t)).startswith(q): return True
        verb = toks[0] if toks else ''
        if verb in ('rm', 'mv', 'cp', 'tee', 'truncate', 'ln', 'touch', 'dd', 'chmod', 'install', 'rsync') or (verb == 'sed' and any(a.startswith('-i') for a in toks)) \
                or (verb == 'perl' and any(a.startswith('-i') for a in toks)):
            return any(os.path.realpath(self.path(t)).startswith(q) for t in toks[1:] if not t.startswith('-'))
        return False

    def run(self, cmd):
        if self.depth > 6: deny('the command nests too deep to check')
        pipeline_src = False
        for sep, seg, body in segments(cmd):
            if sep != '|': pipeline_src = False
            for sub in substitutions(seg):
                Bash(self.G, self.cwd, self.env, self.depth + 1).run(sub)
            seg_clean = re.sub(r'\$\([^()]*\)|`[^`]*`', ' SUBST ', seg)
            try: toks = shlex.split(seg_clean, posix=True)
            except ValueError: toks = seg_clean.split()
            # redirections: inputs are read by the verb, outputs are written
            redirs_out, args = [], []
            i = 0
            while i < len(toks):
                t = toks[i]
                m = re.match(r'^(\d*)(>>?|<|&>|>&|<<<)(.*)$', t)
                if m and not t.startswith('<<<'):
                    target = m.group(3) or (toks[i + 1] if i + 1 < len(toks) else '')
                    if not m.group(3): i += 1
                    if m.group(2) == '<': args.append(target)
                    elif not target.startswith('&') and not target.isdigit(): redirs_out.append(expand(target, self.env))
                    i += 1; continue
                args.append(t); i += 1
            toks = [expand(t, self.env) for t in args]
            # assignments, wrappers, keywords
            while toks:
                t = toks[0]
                if re.match(r'^[A-Za-z_]\w*=', t):
                    n, v = t.split('=', 1); self.env[n] = v; toks = toks[1:]; continue
                if t in KEYWORDS or t in WRAPPERS: toks = toks[1:]; continue
                if t == 'env': toks = toks[1:]; continue
                if t == 'timeout': toks = toks[2:] if len(toks) > 1 and toks[1][:1].isdigit() else toks[1:]; continue
                if t == 'nice' and len(toks) > 2 and toks[1] == '-n': toks = toks[3:]; continue
                break
            if not toks: continue
            if self.qdir_write(toks, redirs_out):
                deny('codemap/queries/ holds the records the gate trusts; only codemap/tool/requires.py writes them.')
            verb, rest = os.path.basename(toks[0]), toks[1:]
            if '/' in toks[0] and os.path.realpath(self.path(toks[0])).startswith(tuple(os.path.join(ROOT, t) for t in TRUSTED)):
                continue   # one of the repo's own tools, run by its path
            if '/' in toks[0] and self.xml_trusted(toks[0]) and not any(self.touches(a) for a in toks[1:]):
                continue   # a tool that reads XML as the DLL loads it, run by its path
            if verb == 'cd':
                if rest: self.cwd = self.path(rest[0])
                continue
            if verb == 'for':
                lst = rest[rest.index('in') + 1:] if 'in' in rest else []
                if any(self.touches(a) for a in lst): self.src_seen = True
                continue
            if verb == 'case': continue
            named = [a for a in rest if self.touches(a)]
            if not named and self.G.overlaps(self.cwd) and (verb in ('rg', 'ag', 'ack') or (
                    verb in ('grep', 'egrep', 'fgrep') and any(re.match(r'^-\w*[rR]', a) for a in rest))):
                named = ['.']   # a recursive search of the source folder it stands in
            if named: self.src_seen = True; pipeline_src_now = True
            else: pipeline_src_now = False
            named_xml = [a for a in rest if self.touches_xml(a)]
            if not named_xml and (is_xml_data(self.cwd) or above_xml(self.cwd)) and (verb in ('rg', 'ag', 'ack') or (
                    verb in ('grep', 'egrep', 'fgrep') and any(re.match(r'^-\w*[rR]', a) for a in rest))):
                named_xml = ['.']   # a recursive search of the XML folder it stands in
            if named_xml: self.check_xml(verb, rest, named_xml, seg)
            self.verb(verb, rest, named, body, pipeline_src, seg)
            pipeline_src = pipeline_src or pipeline_src_now

    def verb(self, verb, rest, named, body, pipeline_src, seg):
        g = self.g
        if verb in SHELLS:
            if '-c' in rest and rest.index('-c') + 1 < len(rest):
                return Bash(self.G, self.cwd, self.env, self.depth + 1).run(rest[rest.index('-c') + 1])
            script = next((a for a in rest if not a.startswith('-')), None)
            if script and os.path.isfile(self.path(script)):
                if os.path.realpath(self.path(script)).startswith(tuple(os.path.join(ROOT, t) for t in TRUSTED)): return
                return Bash(self.G, self.cwd, self.env, self.depth + 1).run(open(self.path(script), errors='replace').read())
            if body is not None: return Bash(self.G, self.cwd, self.env, self.depth + 1).run(body)
            return
        if verb == 'eval': return Bash(self.G, self.cwd, self.env, self.depth + 1).run(' '.join(rest))
        if verb in ('xargs', 'parallel', 'watch'):
            k = 0
            while k < len(rest) and rest[k].startswith('-'):
                k += 2 if rest[k] in ('-I', '-n', '-P', '-L', '-d', '-s', '-E', '-a') else 1
            inner = rest[k:]
            if not inner: return
            if pipeline_src and os.path.basename(inner[0]) not in SAFE:
                deny(f'`{verb} {inner[0]}` runs on names that come from DLL source. ' + HINT)
            return self.verb(os.path.basename(inner[0]), inner[1:], [a for a in inner[1:] if self.touches(a)], body, pipeline_src, seg)
        if INTERP.match(verb):
            if rest and rest[0].startswith(TRUSTED) or (rest and os.path.realpath(self.path(rest[0])).startswith(
                    tuple(os.path.join(ROOT, t) for t in TRUSTED))):
                return
            for flag in ('-c', '-e', '-E', '-r'):
                if flag in rest and rest.index(flag) + 1 < len(rest):
                    return self.check_code(verb, rest[rest.index(flag) + 1], flag)
            if body is not None: return self.check_code(verb, body, 'heredoc')
            script = next((a for a in rest if not a.startswith('-')), None)
            if script and os.path.isfile(self.path(script)):
                return self.check_code(verb, open(self.path(script), errors='replace').read(), script)
            if named: deny(f'{verb} given DLL source ({named[0]}). ' + HINT)
            return
        if verb == 'git': return self.git(rest)
        if verb == 'find': return self.find(rest, named)
        if verb in ('diff', 'colordiff'): return self.diff(rest, named)
        if verb in COPY:
            if named:
                ops = [a for a in rest if not a.startswith('-')]
                if len(ops) >= 2 and not self.G.is_source_place(self.path(ops[-1])):
                    deny(f'`{verb}` would copy DLL source ({named[0]}) to {ops[-1]}, outside every source tree, where it could be '
                         f'read freely. Copy source only into a source tree or build folder. ' + HINT)
            return
        if verb == 'sed' and any(a.startswith('-i') for a in rest) and '-n' not in rest and not re.search(r"(^|[;/'\s])w\s", seg):
            return
        if verb == 'cmp' and named and any(a in ('-l', '-b', '--verbose', '--print-bytes') for a in rest):
            deny('`cmp -l/-b` prints bytes of DLL source. Compare trees with diff or git diff.')
        if verb in SAFE or verb == 'cmp' or verb == 'tee': return
        if named:
            deny(f'`{verb}` would read DLL source ({named[0]}). ' + HINT)
        if (self.src_seen or pipeline_src) and any('$' in a or a == '{}' for a in rest):
            deny(f'`{verb}` runs on a variable after the command named DLL source. ' + HINT)

    def git(self, rest):
        g, cwd = self.g, self.cwd
        while rest and rest[0] in ('-C', '-c', '--git-dir', '--work-tree'):
            if rest[0] == '-C' and len(rest) > 1: cwd = os.path.join(cwd, rest[1])
            rest = rest[2:]
        while rest and rest[0].startswith('-'): rest = rest[1:]
        if not rest: return
        sub, args = rest[0], rest[1:]
        top = cwd
        while top != '/' and not os.path.exists(os.path.join(top, '.git')): top = os.path.dirname(top)
        src_repo = self.G.overlaps(top) if top != '/' else False
        def names_src(a):
            pth = a.split(':', 1)[1] if ':' in a and not a.startswith(('/', '.')) else a
            return os.path.basename(pth) in g.by_file() or pth.endswith(g.SRC_SUFFIX) or 'CvGameCoreDLL' in pth
        if sub in ('show', 'cat-file', 'blame', 'annotate', 'archive', 'grep'):
            if sub == 'show' and not any(':' in a and names_src(a) for a in args):
                return   # a commit shown as a diff, like git diff
            if sub == 'cat-file' and any(a in ('-t', '-s', '-e') for a in args): return
            if sub == 'grep' and not src_repo: return
            if src_repo or any(names_src(a) for a in args):
                deny(f'`git {sub}` would print DLL source. Use the code map (codemap/tool/requires.py, locate.py); compare trees with git diff.')
            return
        if sub == 'log' and any(a in ('-p', '--patch', '-u') or a.startswith('-L') for a in args) and (src_repo or any(names_src(a) for a in args)):
            if any(a.startswith('-L') for a in args): deny('`git log -L` prints a function\'s source. Use the code map.')
        if sub in ('diff', 'diff-tree', 'diff-index', 'format-patch', 'log', 'show'):
            if EMPTY_TREE in ' '.join(args) or ('--no-index' in args and '/dev/null' in args):
                deny('a diff against nothing prints whole source files; read functions through the code map instead.')

    def find(self, rest, named):
        for flag in ('-exec', '-execdir', '-ok', '-okdir'):
            if flag in rest:
                k = rest.index(flag) + 1
                inner = []
                while k < len(rest) and rest[k] not in (';', '+', '\\;'): inner.append(rest[k]); k += 1
                if inner and named and os.path.basename(inner[0]) not in SAFE:
                    deny(f'`find {flag} {inner[0]}` would read DLL source. ' + HINT)
        if named and any(a in ('-fprint', '-fls', '-printf', '-fprintf') for a in rest) and any('%' in a for a in rest):
            return

    def diff(self, rest, named):
        if not named: return
        ops = [a for a in rest if not a.startswith('-')]
        flags = [a for a in rest if a.startswith('-')]
        if '/dev/null' in ops or any(f in ('-N', '--new-file', '--unidirectional-new-file') or (f.startswith('-') and not f.startswith('--') and 'N' in f) for f in flags):
            deny('a diff against nothing (/dev/null, -N) prints whole source files; read functions through the code map instead.')
        if len(ops) >= 2:
            a, b = self.path(ops[-2]), self.path(ops[-1])
            if os.path.isfile(a) and os.path.isfile(b) and os.path.basename(a) != os.path.basename(b):
                deny('diff between a source file and a differently named file prints the source; diff the same file of two trees.')
            for x in (a, b):
                if os.path.isfile(x) and os.path.getsize(x) == 0:
                    deny('diff against an empty file prints the whole source file.')


def check_read(g, ti):
    path = ti.get('file_path', '')
    if path and is_xml_data(path):
        deny(f'{path} is rule XML. ' + HINT_XML)
    if not g.is_source(path): return
    base = os.path.basename(path)
    if base not in g.by_file(): return
    if not g.same_lines_as_map(path):
        deny(f'{path} has not the same lines as the map tree\'s {os.path.join(g.SRC, base)} (the map\'s commit {g.map_commit()}). '
             f'Read the map tree\'s file inside a recorded closure, and compare the two with diff.')
    first = int(ti.get('offset') or 1)
    last = first + int(ti.get('limit') or 2000) - 1
    bad = g.check_lines(base, first, last)
    if bad:
        names = [n for _, n, _, _ in bad]
        lst = '; '.join(f'{n} [{i}] {base}:{a}-{b}' for i, n, a, b in bad[:8]) + (f' and {len(bad) - 8} more' if len(bad) > 8 else '')
        deny(f'lines {first}-{last} of {base} lie in functions no recorded query covers: {lst}. '
             f'Record the closure of the question first, read its listing, then read inside those functions:\n  {g.query_hint(names)}\n'
             f'(codemap/tool/locate.py <regex> finds the functions that hold a text.)')


def limited_to_other_files(globs):
    """True when every include pattern given names files that are not source (*.py, *.xml, ...)."""
    pats = [x for x in globs if x]
    return bool(pats) and not any(re.search(r'(\.(cpp|h|inl|c|hpp)\b|\*$|\*\.\*|\{.*(cpp|h)\b)', x) for x in pats)


def check_grep(G, ti):
    path = ti.get('path') or os.getcwd()
    gl, ty = ti.get('glob', '') or '', ti.get('type', '') or ''
    others = (gl and not re.search(r'xml|\*$|\*\.\*|\{', gl, re.I)) or (ty and ty != 'xml')
    if not others and (is_xml_data(path) or above_xml(path)):
        deny(f'a search of {path} reads rule XML as raw text. ' + HINT_XML)
    if limited_to_other_files([ti.get('glob', '')]) or (ti.get('type') and ti['type'] not in ('cpp', 'c', 'h')): return
    if G.overlaps(path):
        deny(f'a search of {path} reaches DLL source. Find the functions with\n  python3 codemap/tool/locate.py \'{ti.get("pattern", "")}\'\n'
             f'and record their closure with codemap/tool/requires.py before reading them. (A glob or type limited to files that are '
             f'neither source nor rule XML, e.g. *.py, is not refused; rule XML is read through the records.)')


def check_write(G, ti):
    p = ti.get('file_path') or ti.get('notebook_path') or ''
    if p and os.path.realpath(p).startswith(G.qdir):
        deny('codemap/queries/ holds the records the gate trusts; only codemap/tool/requires.py writes them.')


def main():
    try:
        d = json.load(sys.stdin)
        import codegate as g
        tool, ti = d.get('tool_name', ''), d.get('tool_input', {}) or {}
        if d.get('cwd'): os.chdir(d['cwd'])
        if tool == 'Read': check_read(g, ti)
        elif tool == 'Grep': check_grep(Gate(g), ti)
        elif tool == 'Bash': Bash(Gate(g), os.getcwd()).run(ti.get('command', ''))
        elif tool in ('Write', 'Edit', 'NotebookEdit'): check_write(Gate(g), ti)
    except SystemExit:
        raise
    except Exception as e:
        # A broken gate must not stop the session, nor open the source: a call that looks like it reaches source is
        # refused, any other is allowed, and the failure is shown either way.
        raw = json.dumps(d.get('tool_input', {})) if isinstance(locals().get('d'), dict) else ''
        if re.search(PATTERN_SOURCEISH, raw):
            deny(f'the gate failed ({type(e).__name__}: {e}) on a call that may reach DLL source; refused until the gate '
                 f'(method/hooks/claude_codemap_gate.py) is fixed.')
        sys.stderr.write(f'code map gate failed ({type(e).__name__}: {e}); call allowed\n')
    sys.exit(0)


if __name__ == '__main__':
    main()
