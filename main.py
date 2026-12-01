import json,os,urllib.request as u
M=9999
PW=[21,18,15,12,9,6,3,6]
_z=1
def _r():
 global _z;_z^=_z<<13;_z^=_z>>7;_z^=_z<<17;return _z
Z=[[_r()for _ in range(64)]for _ in range(4)];ZS=_r()
def pi(p):return p-1 if p>0 else 1-p
def ps(p,s):
 r,c=divmod(s,8)
 if abs(p)==1:v=100+(PW[r] if p>0 else PW[7-r])
 else:v=300
 return v if p>0 else -v
b=[0]*64;sd=1;sc=0;hh=0
def D(p):return(-9,-7)if p==1 else(7,9)if p==-1 else(-9,-7,7,9)
def C(i,p,pa,ca,ou):
 f=0
 for o in D(p):
  m=i+o
  if 0<=m<64 and abs(m%8-i%8)==1 and b[m]*p<0:
   l=i+2*o
   if 0<=l<64 and abs(l%8-i%8)==2 and not b[l]:
    f=1;q=b[m];b[m]=0;b[i]=0;b[l]=p
    if abs(p)==1 and(l<8 if p>0 else l>=56):ou.append((pa+(l,),ca+(m,)))
    else:C(l,p,pa+(l,),ca+(m,),ou)
    b[l]=0;b[i]=p;b[m]=q
 if not f and ca:ou.append((pa,ca))
def G():
 cp=[]
 for i,p in enumerate(b):
  if p*sd>0:C(i,p,(i,),(),cp)
 if cp:return cp
 ms=[]
 for i,p in enumerate(b):
  if p*sd>0:
   for o in D(p):
    t=i+o
    if 0<=t<64 and abs(t%8-i%8)==1 and not b[t]:ms.append(((i,t),()))
 return ms
def K(m):
 global sd,sc,hh
 pa,ca=m;f=pa[0];t=pa[-1];p=b[f]
 u=(f,t,p,sc,hh,tuple(b[x] for x in ca))
 hh^=Z[pi(p)][f];sc-=ps(p,f)
 for x in ca:
  q=b[x];hh^=Z[pi(q)][x];sc-=ps(q,x);b[x]=0
 n=p
 if abs(p)==1 and(t<8 if p>0 else t>=56):n=2*p
 b[f]=0;b[t]=n;hh^=Z[pi(n)][t];sc+=ps(n,t);hh^=ZS;sd=-sd
 return u
def U(m,u):
 global sd,sc,hh
 f,t,p,oc,oh,qs=u;pa,ca=m
 b[f]=p;b[t]=0
 for x,q in zip(ca,qs):b[x]=q
 sc=oc;hh=oh;sd=-sd
def O(ms,tm=None):ms.sort(key=lambda m:(0 if m==tm else 1,-len(m[1])))
n=0;cap=150000;cut=0;TT={};HS=set()
def Q(a,be,ply):
 global n,cut
 n+=1
 if n>=cap:cut=1;return 0
 st=sc if sd>0 else -sc
 if st>=be:return be
 if st>a:a=st
 ms=G()
 if not ms:return -M
 if not ms[0][1]:return a
 O(ms)
 for m in ms:
  u=K(m);v=-Q(-be,-a,ply+1);U(m,u)
  if v>=be:return be
  if v>a:a=v
 return a
def AB(a,be,d,ply):
 global n,cut
 n+=1
 if n>=cap:cut=1;return 0
 if ply>0 and hh in HS:return 0
 e=TT.get(hh);tm=None
 if e:
  dd,v,fl,mv=e
  if dd>=d:
   if fl==1:return v
   if fl==2 and v>=be:return v
   if fl==3 and v<=a:return v
  tm=mv
 if d<=0:return Q(a,be,ply)
 ms=G()
 if not ms:return -M
 O(ms,tm)
 best=-M-1;bm=None;fl=3
 for m in ms:
  u=K(m);v=-AB(-be,-a,d-1,ply+1);U(m,u)
  if v>best:
   best=v;bm=m
   if v>a:
    a=v;fl=1
    if v>=be:fl=2;break
 if bm:TT[hh]=(d,best,fl,bm)
 return best
def BM():
 global n,cut,TT
 n=0;TT={};ms=G()
 if not ms:return None
 O(ms);best=ms[0]
 for d in range(1,64):
  cut=0;AB(-M,M,d,0)
  if cut:break
  e=TT.get(hh)
  if e and e[3]:best=e[3]
  if n>=cap:break
 return best
def P(i):
 r,c=divmod(i,8);return r*4+(c-1)//2+1 if r%2==0 else r*4+c//2+1
def N(n):
 n-=1;r=n//4;k=n%4;return r*8+(2*k+1 if r%2==0 else 2*k)
def F(f):
 global sd
 f=f.strip().strip('"');pa=f.split(':');sd=1 if pa[0].upper()=='W' else -1;bb=[0]*64
 for g in pa[1:]:
  col=1 if g[0].upper()=='W' else -1;r=g[1:];ak=r[0]=='K';r=r[ak:]
  for t in r.split(','):
   k=ak or t[0]=='K';v=int(t.lstrip('K'));x=N(v);bb[x]=(2 if k else 1)*col
 return bb
def T(bb):
 global b,sc,hh
 b=bb;sc=sum(ps(p,i)for i,p in enumerate(b)if p);hh=0
 for i,p in enumerate(b):
  if p:hh^=Z[pi(p)][i]
 if sd<0:hh^=ZS
def A(v):
 pa=tuple(N(int(x))for x in v.replace('x','-').split('-'))
 ca=tuple((pa[i]+pa[i+1])//2 for i in range(len(pa)-1) if abs(pa[i+1]//8-pa[i]//8)==2)
 K((pa,ca))
def V(m):
 pa,ca=m;return('x' if ca else '-').join(str(P(i)) for i in pa)
def W(pa,bo):
 q=u.Request(ENV+pa,data=json.dumps(bo).encode(),headers={'content-type':'application/json'})
 try:
  with u.urlopen(q) as r:return json.load(r)
 except u.HTTPError as e:raise SystemExit(e.code)
ENV=os.getenv('MAKEFUN_ENV_URL');assert ENV
cap=int(os.getenv('NODE_CAP',150000))
while True:
 g=W('/game',{})
 if g['status']=='done':break
 T(F(g['start_fen']));HS=set();HS.add(hh)
 for mv in g['moves']:A(mv);HS.add(hh)
 while g['status']=='your_move':
  mv=BM()
  if mv is None:g=W('/resign',{'game':g['game']});break
  g=W('/move',{'game':g['game'],'move':V(mv)})
  K(mv);HS.add(hh)
  if g['status']=='your_move':A(g['last_move']);HS.add(hh)
print(g)
