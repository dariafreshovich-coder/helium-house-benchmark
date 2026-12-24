from geometry import *
import sys

def load(key,i):
    with np.load(f'{key}-{i}.npz') as f:
        return f['id'],f['depth']

def gates(key):
    # Crop x +/- 8.15 and z 0.15..6.08. Rays travel north through the front range.
    def through(k):
        ids,depth=load(k,6)
        return ((ids==0)|(depth>-3.5))
    ref,test=through('target'),through(key)
    yy,xx=np.indices(test.shape)
    x=(2*xx+.5)/48-9
    z=3.35+4-(2*yy+.5)/48
    roi=(abs(x)<8.15)&(z>.15)&(z<6.08)
    details=[]
    for cx,lo,hi in [(-5.55,-8.15,-2.9),(0,-2.9,2.9),(5.55,2.9,8.15)]:
        r=roi&(x>=lo)&(x<hi)
        a,b=ref&r,test&r
        clear=r&(abs(x-cx)<1.2)&(z<3.35)
        def width(h):
            lane=(x[0]>=lo)&(x[0]<hi)
            free=test[(z[:,0]>.15)&(z[:,0]<h)].all(axis=0)&lane
            edges=np.diff(np.r_[0,free.astype(int),0])
            lengths=np.where(edges==-1)[0]-np.where(edges==1)[0]
            return round(float(lengths.max(initial=0))/24,3)
        details.append(dict(iou=100*(a&b).sum()/(a|b).sum(),clear=bool(test[clear].all()),
            width2m=width(2.0),width335m=width(3.35)))
    return details

def score(key):
    counts=np.zeros((10,3))
    views=[]
    for i in range(6):
        a,da=load('target',i)
        b,db=load(key,i)
        union=((a>0)|(b>0)).sum()
        inter=(a>0)&(b>0)
        overlap=100*inter.sum()/union
        close=100*(inter&(np.abs(da-db)<=.25)).sum()/union
        match=100*((a==b)&inter).sum()/union
        views.append(dict(silhouette=overlap,depth25=close,material=match))
        for j in range(10):
            r,t=a==j+1,b==j+1
            counts[j]+=[r.sum(),t.sum(),(r&t).sum()]
    nr,nt,over=counts.T
    dice=200*over/np.maximum(1,nr+nt)
    data=json.loads(Path(key+'.json').read_text())
    coords=np.concatenate([geo(p)[0] for p in data])
    tunnels=gates(key)
    return dict(parts=len(data),extent=np.round(np.ptp(coords,axis=0),3).tolist(),base=float(coords[:,2].min()),
        silhouette=np.mean([v['silhouette'] for v in views]),depth25=np.mean([v['depth25'] for v in views]),
        heldDepth=np.mean([v['depth25'] for v in views[4:]]),macroDice=dice.mean(),
        openings=np.mean([v['iou'] for v in tunnels]),passages=sum(v['clear'] for v in tunnels),
        gates=tunnels,views=views,materials=dict(zip(palette,dice)))
if __name__=='__main__':
    rows={}
    keys=[Path(x).stem for x in sys.argv[1:]] or sorted(p.stem for p in Path('.').glob('court0?.json'))
    for k in keys:
        data=score(k)
        if k=='target':
            print(data['passages'],data['extent'])
            assert all(abs(data[x]-100)<1e-6 for x in ['macroDice','depth25','silhouette','openings'])
            continue
        rows[k]={**json.loads(Path(k+'-time.json').read_text()),**data}
        print(k,rows[k]['level'],rows[k]['seconds'],data['parts'],*[round(data[x],2) for x in ['silhouette','depth25','heldDepth','macroDice','openings','passages']])
    if rows:Path('scores.json').write_text(json.dumps(rows,indent=2))

