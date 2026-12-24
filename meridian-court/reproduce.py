"""Recompute metrics from reviewed files in runs/ without modifying recorded scores."""
from pathlib import Path
import sys, subprocess, hashlib, json, shutil
ROOT=Path(__file__).resolve().parent
work=ROOT/'replay'
work.mkdir(exist_ok=True)
record=json.loads((ROOT/'scores.json').read_text())
def py(name,*args):
    subprocess.run([sys.executable,str(ROOT/name),*args],cwd=work,check=True,timeout=180)
for k,r in record.items():
    source=ROOT/'runs'/(k+'.py')
    if hashlib.sha256(source.read_bytes()).hexdigest()!=r['sha256']:
        raise ValueError('Different source bytes for '+k+' (check Git line endings)')
    shutil.copyfile(source,work/source.name)
    (work/(k+'-time.json')).write_text(json.dumps({a:r[a] for a in ('level','seconds','start_ms','end_ms','sha256')}))
py('target.py')
py('generate.py',*[k+'.py' for k in record])
py('render.py','target.json',*[k+'.json' for k in record])
py('scores.py')
scores=json.loads((work/'scores.json').read_text())
assert sorted(scores)==sorted(record)
for k in record:
    assert scores[k]['parts']==record[k]['parts']
    delta=max(abs(scores[k][p]-record[k][p]) for p in ('macroDice','silhouette','depth25','openings'))
    print(k,'largest change in percentage points:',round(delta,4))
print('Recorded timings are reused. This replay does not contact the model.')

