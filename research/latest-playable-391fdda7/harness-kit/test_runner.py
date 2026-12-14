from pathlib import Path
import tempfile,unittest,shutil,json
from launch import check
import contextlib,io
class Test(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory()
  self.addCleanup(self.tmp.cleanup)
  self.root=Path(self.tmp.name)
  for n in ('run.log','turns.jsonl','python.log.boot','python.log','xml-bridge.tsv'):shutil.copyfile(Path('../live')/n,self.root/n)
 def test_good(self):
  with contextlib.redirect_stdout(io.StringIO()):check(self.root,'live',3,False)
 def test_missing_turn(self):
  f=self.root/'turns.jsonl';lines=f.read_bytes().splitlines(True)
  f.write_bytes(b''.join(lines[:2]+lines[3:]))
  with self.assertRaises(RuntimeError):check(self.root,'live',3,False)
 def test_wrong_mode(self):
  with self.assertRaises(RuntimeError):check(self.root,'inert',3,False)
 def test_wrong_dll(self):
  with self.assertRaises(RuntimeError):check(self.root,'live',3,True)
 def test_bad_governor(self):
  f=self.root/'turns.jsonl';lines=f.read_bytes().splitlines(True)
  last=json.loads(lines[-1]);last['p'][0]['gov'][0]+=1
  f.write_bytes(b''.join(lines[:-1])+json.dumps(last).encode())
  with self.assertRaises(RuntimeError):check(self.root,'live',3,False)
 def test_bad_xml(self):
  with (self.root/'run.log').open('a') as f:f.write('XML missing: anotherFile.xml\n')
  with self.assertRaises(RuntimeError):check(self.root,'live',3,False)
 def test_exception(self):
  with (self.root/'python.log').open('a') as f:f.write('Traceback (most recent call last):\n')
  with self.assertRaises(RuntimeError):check(self.root,'live',3,False)
 def test_wrong_weight(self):
  f=self.root/'xml-bridge.tsv';f.write_bytes(f.read_bytes().replace(b'125',b'110'))
  with self.assertRaises(RuntimeError):check(self.root,'live',3,False)
if __name__=='__main__':unittest.main()
