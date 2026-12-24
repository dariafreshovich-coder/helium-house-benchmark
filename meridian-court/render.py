import moderngl as gl
from geometry import *
from PIL import Image
import sys
# azimuth, elevation, width, height, look-at Z
views=[(24,21,57,49,13),(-146,31,56,48,11),(0,0,46,40,16),(0,90,46,40,12),(-37,12,56,49,14),(142,17,57,49,15),(0,0,18,8,3.35)]
def cam(a,b):
    a,b=np.radians([a,b])
    x=np.array([np.cos(a),np.sin(a),0])
    z=np.array([np.sin(a)*np.cos(b),-np.cos(a)*np.cos(b),np.sin(b)])
    return np.array([x,np.cross(z,x),-z]).T
ctx=gl.create_standalone_context()
ctx.enable(gl.DEPTH_TEST)
p=ctx.program(vertex_shader="""#version 330
in vec3 pos; in vec3 tint; in float id; out vec3 c;flat out float label;
void main(){gl_Position=vec4(pos,1);c=tint;label=id;}""",fragment_shader="""#version 330
in vec3 c;flat in float label;layout(location=0) out vec4 color;layout(location=1) out float tag;
void main(){color=vec4(c,1);tag=label;}""")
def render(path):
    verts=[];tri=[];labels=[];off=0
    for row in json.loads(path.read_text()):
        v,f=geo(row);verts.append(v)
        start=len(tri)
        for face in f:
            tri.extend((off+face[0],off+face[j],off+face[j+1]) for j in range(1,len(face)-1))
        labels.extend([list(palette).index(row[6])+1]*(len(tri)-start))
        off+=len(v)
    v=np.concatenate(verts)[tri]
    normals=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0])
    normals/=np.maximum(1e-12,np.linalg.norm(normals,axis=1)[:,None])
    pal=np.asarray([list(bytes.fromhex(c)) for c in palette.values()])/255
    cols=pal[np.array(labels)-1]*(.68+.31*np.maximum(0,normals@[-.48,-.56,.68])+.105*normals[:,2])[:,None]
    array=np.empty((len(tri)*3,7),np.float32)
    array[:,3:6]=np.repeat(cols,3,axis=0)
    array[:,6]=np.repeat(labels,3)/255
    buf=ctx.buffer(reserve=array.nbytes)
    vao=ctx.simple_vertex_array(p,buf,'pos','tint','id')
    imgs=[]
    for i,(a,b,w,h,z) in enumerate(views):
        scale=32 if i!=6 else 48
        size=(w*scale,h*scale)
        resources=[ctx.renderbuffer(size,components=3),ctx.renderbuffer(size,components=1),ctx.depth_renderbuffer(size)]
        fb=ctx.framebuffer(resources[:2],resources[2])
        fb.use();fb.clear(0,0,0,0)
        array[:,:3]=(v.reshape(-1,3)-[0,0,z])@cam(a,b)*[2/w,2/h,1/100]
        buf.write(array.tobytes());vao.render()
        shape=size[::-1]
        ids=np.frombuffer(fb.read(attachment=1,components=1),np.uint8).reshape(shape)[::-1]
        depth=np.frombuffer(fb.read(attachment=-1,components=1,dtype='f4'),np.float32).reshape(shape)[::-1]*200-100
        col=np.frombuffer(fb.read(components=3),np.uint8).reshape((*shape,3))[::-1].copy()
        col[ids==0]=[213,224,229]
        im=Image.fromarray(col)
        imgs.append(im)
        if i in (0,4,5,6):im.save(f'{path.stem}-{i}.jpg',quality=94,subsampling=0)
        np.savez(f'{path.stem}-{i}.npz',id=ids[::2,::2],depth=depth[::2,::2])
        fb.release()
        for r in resources:r.release()
    buf.release();vao.release()
    for j in range(2):
        sheet=Image.new('RGB',(2360,1040),'#D5E0E5')
        for i in range(2):
            im=imgs[2*j+i]
            im.thumbnail((1168,1030),Image.Resampling.LANCZOS)
            sheet.paste(im,(i*1190,0))
        sheet.save(f'{path.stem}-ref{j}.png')
if __name__=='__main__':
    for f in sys.argv[1:]:render(Path(f))

