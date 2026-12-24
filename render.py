import sys
import moderngl as gl
from geometry import *
from PIL import Image
ctx=gl.create_standalone_context()
p=ctx.program(vertex_shader="""#version 330
in vec3 pos;in vec3 tint;out vec3 col;
void main(){gl_Position=vec4(pos,1);col=tint;}""",fragment_shader="""#version 330
in vec3 col;out vec4 frag;
void main(){frag=vec4(col,1);}""")
ctx.enable(gl.DEPTH_TEST)
def cam(a,b):
    a,b=np.radians([a,b])
    x=np.array([np.cos(a),np.sin(a),0])
    z=np.array([np.sin(a)*np.cos(b),-np.cos(a)*np.cos(b),np.sin(b)])
    return np.array([x,np.cross(z,x),-z]).T
views=[(0,0,23),(90,0,21),(32,21,26),(-43,13,26)]
def render(path):
    v=[]; c=[]; labels=[]
    for ob in json.loads(path.read_text()):
        verts,f=geo(ob)
        v.extend(verts[np.array(f)[:,[0,1,2,0,2,3]]])
        c.extend([list(bytes.fromhex(palette[ob[6]]))]*6)
        labels.extend([1+list(palette).index(ob[6])]*36)
    v=np.asarray(v); n=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0])
    n/=np.maximum(1e-10,np.linalg.norm(n,axis=1)[:,None])
    col=np.asarray(c)/255*(.69+.31*np.maximum(0,n@[-.47,-.55,.69])+.075*n[:,2])[:,None]
    v=v.reshape(-1,3)-[0,0,7.9]
    size=960
    fbo=ctx.simple_framebuffer((size*2,size*2))
    fbo.use()
    refs=[]
    for i,(a,b,w) in enumerate(views):
        fbo.clear(.84,.88,.89,1)
        data=np.hstack([v@cam(a,b)*[2/w,2/w,1/65],np.repeat(col,6,axis=0)]).astype('f4')
        buf=ctx.buffer(data)
        vao=ctx.simple_vertex_array(p,buf,'pos','tint')
        vao.render()
        im=Image.frombytes('RGB',fbo.size,fbo.read(components=3)).transpose(Image.Transpose.FLIP_TOP_BOTTOM).resize((size,size),Image.Resampling.BOX)
        im.save(f'{path.stem}-{i}.png')
        refs.append(im)
        data[:,3:]=np.asarray(labels)[:,None]/255
        buf.write(data.tobytes())
        fbo.clear()
        vao.render()
        ids=Image.frombytes('L',fbo.size,fbo.read(components=1)).transpose(Image.Transpose.FLIP_TOP_BOTTOM).resize((size,size),Image.Resampling.NEAREST)
        ids.save(f'{path.stem}-mask{i}.png')
        vao.release();buf.release()
    fbo.release()
    sheet=Image.new('RGB',(1920,1050),'#d6e0e3')
    sheet.paste(refs[2].resize((1100,1100)),(0,-25))
    sheet.paste(refs[0].resize((600,600)),(1200,-42))
    sheet.paste(refs[1].resize((600,600)).crop((0,60,600,600)),(1200,535))
    sheet.save(path.stem+'-sheet.png')
if __name__=='__main__':
    for f in sys.argv[1:]:render(Path(f))

