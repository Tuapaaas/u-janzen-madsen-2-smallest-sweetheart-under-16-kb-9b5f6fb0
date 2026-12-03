import glob,json,os,re
p=glob.glob('/input/*.in')[0]
d=json.load(open(p))
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[x for x in W(s) if x[0].isupper() and x!='I']
M=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay sorry rest breathe vent thrilling company game'.split()))
s={x.lower() for x in W(d['message']) if len(x)>2}
R=[]
[R.append(x) for h in d['history'] if h[:6]=='user: ' for x in N(h[6:]) if any(len(y)>2 and y.lower() in s for y in W(h[6:])) if x not in R]
r=d['name']+', '+M[d['mood']]+'!'+(' I remember '+', '.join(R)+'.' if R else ' tell me.')
L=[h[11:] for h in d['history'] if h[:11]=='companion: ']
while L and [x.lower() for x in W(r)]==[x.lower() for x in W(L[-1])]:r+=' again'
j=' '.join(dict.fromkeys(N(d['message'])));e=[]
while len(j)>100:i=j.rfind(' ',0,101);e.append(j[:i]);j=j[i+1:]
if j:e.append(j)
os.makedirs('/output',exist_ok=True)
open('/output/'+p[7:-3]+'.out','w').write(json.dumps({'reply':r,'remember':e})+'\n')
