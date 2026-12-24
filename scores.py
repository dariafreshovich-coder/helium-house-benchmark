from geometry import *
from PIL import Image
from scipy.ndimage import maximum_filter
def masks(key):
    return [np.asarray(Image.open(f'{key}-mask{i}.png')) for i in range(4)]
def score(key,ref):
    m=masks(key)
    byview=[];counts=np.zeros((10,5))
    for i,(a,b) in enumerate(zip(ref,m)):
        union=np.count_nonzero((a>0)|(b>0))
        iou=np.count_nonzero((a>0)&(b>0))/union
        exact=np.count_nonzero((a==b)&(a>0))/union
        byview.append(dict(silhouette=100*iou,matched=100*exact))
        for j in range(10):
            r=a==j+1; t=b==j+1
            counts[j]+=[r.sum(),t.sum(),(r&t).sum(),(maximum_filter(r,11)&t).sum(),(maximum_filter(t,11)&r).sum()]
    nr,nt,over,mt,mr=counts.T
    dice=200*over/(nr+nt)
    prec=mt/np.maximum(1,nt); rec=mr/nr
    approx=200*prec*rec/np.maximum(1e-9,prec+rec)
    data=json.loads(Path(key+'.json').read_text())
    coords=np.concatenate([geo(p)[0] for p in data])
    return dict(parts=len(data),extent=np.round(np.ptp(coords,axis=0),3).tolist(),base=float(coords[:,2].min()),
        silhouette=np.mean([v['silhouette'] for v in byview]),matched=np.mean([v['matched'] for v in byview]),
        macroDice=dice.mean(),nearF1=approx.mean(),views=byview,materials=dict(zip(palette,dice)))
if __name__=='__main__':
    ref=masks('target')
    rows={}
    for p in sorted(Path('.').glob('arc0?-mask0.png')):
        k=p.stem[:5]
        data=score(k,ref)
        rows[k]={**json.loads(Path(k+'-time.json').read_text()),**data}
        print(k,rows[k]['level'],rows[k]['seconds'],data['parts'],*[round(data[x],2) for x in ['silhouette','matched','macroDice','nearF1']])
    Path('scores.json').write_text(json.dumps(rows,indent=2))
