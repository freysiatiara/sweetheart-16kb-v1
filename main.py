import json,os,re,sys
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
def W(s):return re.findall(r'[^\W_]+',s)
def N(w):return w!='I' and w[0].isupper()
d=os.getenv('MAKEFUN_INPUT_DIR')or os.getenv('INPUT_DIR','/input')
p=(sys.argv+[''])[1]or os.path.join(d,sorted(f for f in os.listdir(d)if f.endswith('.in'))[0])
c=json.load(open(p,encoding='utf-8'))
g=c['message']
m={w.lower() for w in W(g)if len(w)>=3}
r=[]
for h in c['history']:
 if h.startswith('user: '):
  t=h[6:]
  if any(len(w)>=3 and w.lower() in m for w in W(t)):
   for w in W(t):
    if N(w) and w not in r:r.append(w)
s=c['name']+', '+M[c['mood']]+' - '+' '.join(r+['still','on','my','mind.'])
o=os.getenv('MAKEFUN_OUTPUT_DIR')or'/output'
os.makedirs(o,exist_ok=True)
b=os.path.basename(p)
q=o+'/'+(b[:-3]if b.endswith('.in')else b)+'.out'
open(q,'w').write(json.dumps({'reply':s,'remember':[*dict.fromkeys(w for w in W(g)if N(w))]})+'\n')
os.chmod(q,0o644)
