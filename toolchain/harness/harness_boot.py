# Boot script of the harness's real Python (HARNESS_PYTHON), run by HH_pyInit in the interpreter the
# harness DLL started, after the DLL published its classes into CvPythonExtensions.
#
# 1. The module path, as the game builds it: every folder under the mod's Assets/Python, then under
#    Beyond the Sword's, then under Civilization IV's (whose System folder holds the standard library),
#    then the full Python 2.4 library for anything the game does not ship.
# 2. Stand-ins for the names only the game executable defines (interface, screens, popups, camera,
#    audio, translator, user profile; the list is every such name the mod's and the base game's Python
#    use). They do nothing and return a stand-in or an empty value, so screens and messages run without
#    a window. Game rules and data come from the DLL's classes, never from these.
# 3. CvAppInterface.init(), as the executable calls it; Python's output and errors then go to the log.
import sys, os

# Import names match files whatever their case, as the game's do on Windows (CvUnVictoryScreen is
# CvUNVictoryScreen.py in Civilization IV's Screens).
os.environ['PYTHONCASEOK'] = '1'

ROOT = os.environ.get('HARNESS_PY_ROOT', os.getcwd())
LOG = os.environ.get('HARNESS_PY_LOG', os.path.join(ROOT, 'python.log'))
TREES = [os.path.join(ROOT, 'Mods', 'Rise of Mankind', 'Assets', 'Python'),
         os.path.join(ROOT, 'BTS', 'Assets', 'Python'),
         os.path.join(ROOT, 'Civ4', 'Assets', 'Python')]
LIB = os.path.join(ROOT, 'PythonLib')

path = []
for tree in TREES:
    for d, subdirs, files in os.walk(tree):
        subdirs.sort()
        path.append(d)
path += [LIB, os.path.join(LIB, 'lib-tk')]
sys.path[:0] = path

import CvPythonExtensions as _ext


class _StubMeta(type):
    """Class-level attributes of an executable-only class (CyFractal.FracVals...) are stubs too."""
    def __getattr__(cls, name):
        if name.startswith('__'): raise AttributeError(name)
        return _Stub()


class _Stub(object):
    """An executable-only object: any attribute is a stub, any call returns a stub."""
    __metaclass__ = _StubMeta
    def __init__(self, *args, **kw): pass
    def __call__(self, *args, **kw): return _Stub()
    def __getattr__(self, name):
        if name.startswith('__'): raise AttributeError(name)
        return _Stub()
    def __int__(self): return 0
    def __long__(self): return 0L
    def __float__(self): return 0.0
    def __nonzero__(self): return False
    def __len__(self): return 0
    def __iter__(self): return iter(())
    def __str__(self): return ''
    def __unicode__(self): return u''
    def __eq__(self, other): return isinstance(other, _Stub) or other == 0
    def __ne__(self, other): return not self.__eq__(other)
    def __hash__(self): return 0
    def __add__(self, other): return other
    __radd__ = __add__
    def __sub__(self, other): return 0
    __rsub__ = __mul__ = __rmul__ = __div__ = __rdiv__ = __mod__ = __rmod__ = __sub__
    def __lt__(self, other): return False
    __gt__ = __le__ = __ge__ = __lt__


# Text, as the executable's CyTranslator gives it: the English entry of every <TEXT> record of the mod's
# XML (and its modules) and of the base game's, the mod's winning; %s1, %d1, %f1 (optionally with a
# _Name suffix) filled from the arguments when there are any, left as written when there are none.
import re as _re
_TEXT = {}
def _load_text():
    tag = _re.compile(r'<TEXT>\s*<Tag>([^<]+)</Tag>\s*<English>(.*?)</English>', _re.S)
    inner = _re.compile(r'<Text>(.*?)</Text>', _re.S)
    roots = [os.path.join(ROOT, 'Civ4', 'Assets', 'XML'), os.path.join(ROOT, 'BTS', 'Assets', 'XML'),
             os.path.join(ROOT, 'Mods', 'Rise of Mankind', 'Assets')]
    for r in roots:   # later roots replace earlier ones: the mod wins
        for d, subdirs, files in os.walk(r):
            subdirs.sort()
            for f in sorted(files):
                if not f.lower().endswith('.xml'): continue
                try: t = open(os.path.join(d, f), 'rb').read()
                except IOError: continue
                if '<TEXT>' not in t: continue
                for m in tag.finditer(t):
                    v = m.group(2)
                    mi = inner.search(v)
                    if mi: v = mi.group(1)
                    try: v = v.decode('utf-8')
                    except UnicodeDecodeError: v = v.decode('latin-1')
                    _TEXT[m.group(1).strip()] = v.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>')
_load_text()
_TOKEN = _re.compile(r'%([sdfF])(\d+)(?:_[A-Za-z]+)?')
def _fill(text, args):
    if not args: return text
    def rep(m):
        i = int(m.group(2)) - 1
        if i < 0 or i >= len(args): return m.group(0)
        a = args[i]
        if m.group(1) == 'd': return unicode(int(a))
        if m.group(1) in 'fF': return unicode('%.1f' % float(a))
        return unicode(a)
    return _TOKEN.sub(rep, text)


class CyTranslator(_Stub):
    def getText(self, szKey, args=()):
        return _fill(_TEXT.get(szKey, unicode(szKey)), tuple(args or ()))
    def getObjectText(self, szKey, iForm=0):
        return _TEXT.get(szKey, unicode(szKey)).split(':')[0]
    def changeTextColor(self, szText, iColor):
        return szText
    def getColorText(self, szKey, args, iColor):
        return self.getText(szKey, args)


EXE_ONLY = ['CyAudioGame', 'CyCamera', 'CyDiplomacy', 'CyEngine', 'CyFractal', 'CyGFlyoutMenu',
            'CyGInterfaceScreen', 'CyGTabCtrl', 'CyGameInstance', 'CyGlobeLayerManager', 'CyInterface',
            'CyInterfaceScreen', 'CyPitboss', 'CyPopup', 'CyPopupInfo', 'CyPythonMgr', 'CyStatistics',
            'CyUnitEntity', 'CyUserProfile']
for _name in EXE_ONLY:
    if not hasattr(_ext, _name):
        setattr(_ext, _name, type(_name, (_Stub,), {}))
for _name in ['InputTypes', 'PyInfoTypes', 'FontTypes', 'PanelStyles', 'TableStyles', 'ButtonStyles',
              'PopupStates', 'PopupEventTypes', 'NotifyCode', 'GenericButtonSizes', 'MouseFlags',
              'CameraLookAtTypes', 'CameraMovementSpeeds', 'CameraAnimationTypes', 'FlyoutTypes',
              'AttachTypes', 'ZoomLevelTypes', 'ActivationTypes', 'DirectionTypes']:
    if not hasattr(_ext, _name):
        setattr(_ext, _name, type(_name, (_Stub,), {}))
# the executable's module also defines lowercase true and false, which the mod's Python uses
_ext.true = True
_ext.false = False
class _IntEnumMeta(type):
    """InputTypes and the like: every constant a distinct int, so key tables (BUG's shortcuts) can be built."""
    _next = [1000]
    def __getattr__(cls, name):
        if name.startswith('__'): raise AttributeError(name)
        v = cls._next[0]; cls._next[0] += 1
        setattr(cls, name, v)
        return v
for _name in ['InputTypes', 'MouseFlags', 'NotifyCode']:
    setattr(_ext, _name, _IntEnumMeta(_name, (object,), {}))
if not hasattr(_ext, 'CyTranslator'):
    _ext.CyTranslator = CyTranslator
for _name in ['NiTextOut', 'NiSetSquareAlpha', 'CyGameInstance']:
    if not hasattr(_ext, _name):
        setattr(_ext, _name, lambda *a, **k: None)

_log = open(LOG, 'a', 0)
sys.stdout = _log
sys.stderr = _log
print 'harness python: %d folders on the path, %d text entries' % (len(path), len(_TEXT))

# BUG InputUtil snapshots InputTypes.__dict__ on first import.
for _key in list('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789') + ['F%d' % i for i in range(1,13)] + ['LALT','RALT','LCONTROL','RCONTROL','LSHIFT','RSHIFT']:
    getattr(_ext.InputTypes, 'KB_' + _key)

import CvAppInterface
CvAppInterface.init()
# init redirects output to the game's debug window; send it to the log instead
sys.stdout = _log
sys.stderr = _log
print 'harness python: CvAppInterface.init done'

# The entry points the DLL and the executable call, imported once here: an error stops the boot with
# its traceback instead of repeating on every event.
import traceback
for _mod in ['CvEventInterface', 'CvGameInterface', 'CvScreensInterface', 'CvRandomEventInterface']:
    try:
        __import__(_mod)
        print 'harness python: imported %s' % _mod
    except:
        traceback.print_exc()
        raise SystemExit('harness python: cannot import %s' % _mod)

# The play seat's revwatch order (HarnessPlay.cpp): the Revolution mod's breakdown of each of the active
# player's cities, as its Revolution Watch screen asks for it (Revolution.updateLocalRevIndices in watch mode).
def harness_rev_watch():
    import RevInstances
    gc = _ext.CyGlobalContext()
    if RevInstances.RevolutionInst is None: return 'the Revolution mod is not initialised'
    iPlayer = gc.getGame().getActivePlayer()
    pPlayer = gc.getPlayer(iPlayer)
    out = []
    (pCity, it) = pPlayer.firstCity(False)
    while pCity and not pCity.isNone():
        txt = RevInstances.RevolutionInst.updateLocalRevIndices(gc.getGame().getGameTurn(), iPlayer, [pCity], True)
        out.append('%s (%d,%d) index %d: %s' % (pCity.getName(), pCity.getX(), pCity.getY(), pCity.getRevolutionIndex(), txt))
        (pCity, it) = pPlayer.nextCity(it, False)
    text = u'\n'.join([unicode(x) for x in out])
    # The screen marks each factor's weight by its grey shade (brighter = stronger): keep the shade as a number
    def _weight(m):   # Python 2.4: no conditional expressions
        if m.group(1) == u'255': return m.group(2)
        return u'%s(weight %s)' % (m.group(2).strip(), m.group(1))
    text = _re.sub(u'<color=(\\d+),\\d+,\\d+,\\d+>([^<,\\n]*)', _weight, text)
    return text.encode('ascii', 'replace')
CvAppInterface.harness_rev_watch = harness_rev_watch

# HH_pyGameLoad (save mode): the OnLoad event of a loaded game, with the data onSave hands out now.
def harness_on_load():
    import CvEventInterface
    try:
        import cPickle as pickle
    except ImportError:
        import pickle
    data = CvAppInterface.onSave()
    CvAppInterface.onLoad([data])
    return 1
CvAppInterface.harness_on_load = harness_on_load

# HARNESS_PY_PROBE=<file>: run that file now (diagnostics: wrap mod functions, count events).
if os.environ.get('HARNESS_PY_PROBE'):
    execfile(os.environ['HARNESS_PY_PROBE'], {})

_probe_gc = _ext.CyGlobalContext()
_probe_file = open(os.path.join(ROOT, 'xml-bridge.tsv'), 'w')
try:
    _probe_file.write('FOOD_CONSUMPTION_PER_POPULATION\t%d\n' % _probe_gc.getFOOD_CONSUMPTION_PER_POPULATION())
    for _i in range(4):
        _info = _probe_gc.getCommerceInfo(_i)
        _probe_file.write('%s.AIWeightPercent\t%d\n' % (_info.getType(), _info.getAIWeightPercent()))
finally:
    _probe_file.close()

# The headless display has no glyph atlas. Use distinct private-use ordinals
# for BUG's display-only table, allowing signed XML offsets from HAPPY.
import FontUtil
def _harness_builtin(key, symbol):
    ordinal = FontUtil.gc.getGame().getSymbolID(symbol)
    if ordinal == 0:
        ordinal = 0xe100 + int(symbol)
    FontUtil.registerSymbol(key, symbol, ordinal)
FontUtil.addBuiltinSymbol = _harness_builtin

if os.environ.get('HARNESS_INPUTS'):
    def _record_modules():
        out = open(os.path.join(ROOT, 'python-imports.tsv'), 'w')
        try:
            for name in sorted(sys.modules):
                filename = getattr(sys.modules[name], '__file__', None)
                if filename:
                    out.write('%s\t%s\n' % (name, filename))
        finally:
            out.close()
    _record_modules()
