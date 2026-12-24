"""Three controls for gate visibility, including an obstruction hidden behind the facade."""
from pathlib import Path
import json
import tempfile
import os
from render import render
from scores import score,gates
raw=Path('target.json').read_text() if Path('target.json').exists() else Path('replay/target.json').read_text()
source=json.loads(raw)
start=Path.cwd()
with tempfile.TemporaryDirectory() as d:
    try:
        os.chdir(d)
        for k,extra in [('target',[]),('closed',[[0,-6,3,18,.1,6,'glass',0,0,0]]),('pin',[[0,-6,2,.18,.18,4,'iron',0,0,0]])]:
            path=Path(k+'.json')
            path.write_text(json.dumps(source+extra))
            render(path)
        r=score('target')
        assert r['passages']==3 and all(abs(r[key]-100)<1e-6 for key in ('silhouette','depth25','macroDice','openings'))
        assert [g['clear'] for g in gates('closed')]==[False,False,False]
        assert [g['clear'] for g in gates('pin')]==[True,False,True]
        print('PASS: reference, three gates blocked behind facade, central gate obstructed')
    finally:
        os.chdir(start)
