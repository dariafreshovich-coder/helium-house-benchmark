import numpy as np, math, json
from pathlib import Path
palette=dict(brick='B75439',ivory='F7E4B2',stone='978982',slate='344359',glass='20465C',iron='22303A',wood='743926',copper='42917F',gold='E6A033',red='A4312A')
parts=[]
def box(x,y,z,w,d,h,m,rx=0,ry=0,rz=0):
    assert m in palette and 0<min(w,d,h) and max(w,d,h)<60 and max(abs(x),abs(y),abs(z))<60
    assert len(parts)<18000
    parts.append([x,y,z,w,d,h,m,rx,ry,rz])
def geo(item):
    x,y,z,w,d,h,m,*angles=item
    v=np.array([[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]],float)*[w/2,d/2,h/2]
    for (a,b),angle in zip([(1,2),(2,0),(0,1)],angles):
        if angle:
            c=math.cos(math.radians(angle));s=math.sin(math.radians(angle))
            v[:,[a,b]]=v[:,[a,b]]@np.array([[c,s],[-s,c]])
    return v+[x,y,z],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]

