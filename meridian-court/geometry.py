import numpy as np, math, json
from pathlib import Path
palette=dict(brick='B75439',ivory='F7E4B2',stone='978982',slate='344359',glass='20465C',iron='22303A',wood='743926',copper='42917F',gold='E6A033',red='A4312A')
parts=[]
def box(x,y,z,w,d,h,m,rx=0,ry=0,rz=0):
    assert m in palette and 0<min(w,d,h) and max(w,d,h)<60 and max(abs(x),abs(y),abs(z))<60
    assert len(parts)<18000
    parts.append([x,y,z,w,d,h,m,rx,ry,rz])
def boxgeo(item):
    x,y,z,w,d,h,m,*angles=item
    v=np.array([[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]],float)*[w/2,d/2,h/2]
    for (a,b),angle in zip([(1,2),(2,0),(0,1)],angles):
        if angle:
            c=math.cos(math.radians(angle));s=math.sin(math.radians(angle))
            v[:,[a,b]]=v[:,[a,b]]@np.array([[c,s],[-s,c]])
    return v+[x,y,z],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]

def drum(x,y,z,r0,r1,h,n,m,phase=0):
    assert m in palette and 0<min(r0,r1,h) and max(r0,r1,h)<60 and max(abs(x),abs(y),abs(z))<60
    assert type(n)==int and 3<=n<=64 and len(parts)<18000
    parts.append([x,y,z,r0,r1,h,m,n,phase])

def geo(item):
    if len(item)==10:return boxgeo(item)
    x,y,z,r0,r1,h,m,n,phase=item
    a=np.radians(phase)+np.arange(n)*math.tau/n
    v=np.array([(x+r*math.cos(t),y+r*math.sin(t),zz) for r,zz in ((r0,z-h/2),(r1,z+h/2)) for t in a])
    f=[tuple(reversed(range(n))),tuple(range(n,n*2))]
    f.extend((i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n))
    return v,f

