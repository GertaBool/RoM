from pathlib import Path
import json,time,sys
s=Path(sys.argv[1])
goal=int(sys.argv[2])
while True:
 if (s/'turns.jsonl').exists():
  with (s/'turns.jsonl').open('rb') as f:
   f.seek(max(0,(s/'turns.jsonl').stat().st_size-300000))
   lines=f.readlines()
   try:r=json.loads(lines[-1])
   except (ValueError,IndexError):r={}
   if r.get('t',-1)>=goal:
    print('turn',r['t'],'cities',sum(x['cities'] for x in r['p']))
    break
 if (s/'run.log').exists():
  l=(s/'run.log').read_text('latin1')
  if any(k in l for k in ['Unhandled page fault','boot failed','RESULT scenario','STUCK turn','cannot import']):print(l[-200:]);break
 time.sleep(8)
