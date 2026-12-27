import subprocess,json,base64
def g(*a,raw=False):
    r=subprocess.run(['git','-C',r'C:\Users\User\f1000-p19\allmeta',*a],capture_output=True,check=True)
    return r.stdout if raw else r.stdout.decode().strip()
raw=g('cat-file','commit','HEAD',raw=True).decode()
files=g('diff','--name-status','HEAD~1','HEAD').splitlines()
out=dict(commit=g('rev-parse','HEAD'),tree=g('rev-parse','HEAD^{tree}'),parent=g('rev-parse','HEAD~1'),base_tree=g('rev-parse','HEAD~1^{tree}'),raw=raw,files=[])
for line in files:
    st,path=line.split('\t');mode=g('ls-tree','HEAD',path).split()[0]
    out['files'].append(dict(path=path,mode=mode,blob=g('rev-parse','HEAD:'+path),b64=base64.b64encode(g('cat-file','blob','HEAD:'+path,raw=True)).decode()))
open(r'C:\Users\User\f1000-p19\jobs\payload.json','w').write(json.dumps(out))
print(out['commit'],out['tree'],[f['path'] for f in out['files']])
