"""Run only locally reviewed procedural sources. The syntax check isn't a sandbox."""
import ast, math, sys
from geometry import *
def generate(path):
    tree=ast.parse(path.read_text(encoding='utf-8-sig'))
    funcs={n.name for n in ast.walk(tree) if isinstance(n,ast.FunctionDef)}
    env=dict(drum=drum,box=box,math=math,range=range,enumerate=enumerate,zip=zip,abs=abs,min=min,max=max,round=round,len=len,int=int,float=float)
    allowed=funcs|set(env)|{arg.arg for arg in ast.walk(tree) if isinstance(arg,ast.arg)}
    calls=set()
    for n in ast.walk(tree):
        if isinstance(n,(ast.Import,ast.ImportFrom,ast.ClassDef,ast.With,ast.AsyncWith,ast.Nonlocal,ast.Delete,ast.Try,ast.Lambda)):raise ValueError(type(n))
        if isinstance(n,ast.Name) and n.id.startswith('__'):raise ValueError(n.id)
        if isinstance(n,ast.Attribute) and not (isinstance(n.value,ast.Name) and ((n.value.id=='math' and n.attr in vars(math)) or n.attr=='append') and not n.attr.startswith('_') and isinstance(n.ctx,ast.Load)):raise ValueError(ast.unparse(n))
        if isinstance(n,ast.Call):
            calls.add(ast.unparse(n.func))
            if not (isinstance(n.func,ast.Attribute) or (isinstance(n.func,ast.Name) and n.func.id in allowed)):raise ValueError(ast.unparse(n.func))
    print(path,sorted(calls))
    if '--check' in sys.argv:return
    parts.clear()
    exec(compile(tree,str(path),'exec'),dict(env,__builtins__={}))
    if not 1<=len(parts)<=12000: raise ValueError('part count')
    path.with_suffix('.json').write_text(json.dumps(parts,allow_nan=False))
    print(len(parts))
for f in sys.argv[1:]:
    if f.endswith('.py'): generate(Path(f))






