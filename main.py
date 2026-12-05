import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL")
def post(p,b):
 q=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as r:return json.load(r)
 except Exception as e:sys.exit(e)
def sq(r,f):return r*4+(f-r%2)//2
NB=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4)%2;d=[]
 for dr,df in ((-1,-1),(-1,1),(1,-1),(1,1)):
  a,b=r+dr,f+df
  if 0<=a<8 and 0<=b<8:
   t=sq(a,b);c,e=r+2*dr,f+2*df;l=sq(c,e) if 0<=c<8 and 0<=e<8 else None
   d.append((t,l,dr))
 NB.append(d)
VB=[100+6*(i//4)+(8 if i in (13,14,17,18) else 0)+(8 if i<4 else 0) for i in range(32)]
VW=VB[::-1]
def bits(x):
 while x:
  b=x&-x;yield b.bit_length()-1;x^=b
def gen(B,W,K,sd):
 own=B if sd==0 else W;fw=1 if sd==0 else -1;fr=7 if sd==0 else 0;cap=[]
 def jp(s,b,w,kg,pa,ca):
  op=w if sd==0 else b;fd=False
  for t,l,dr in NB[s]:
   if l is None or not (op>>t)&1 or ((b|w)>>l)&1:continue
   if not kg and dr!=fw:continue
   fd=True
   if sd==0:b2,w2=b,w&~(1<<t)
   else:b2,w2=b&~(1<<t),w
   if sd==0:b2&=~(1<<s);b2|=1<<l
   else:w2&=~(1<<s);w2|=1<<l
   if not kg and l//4==fr:cap.append((pa+(l,),ca+(t,)));continue
   jp(l,b2,w2,kg,pa+(l,),ca+(t,))
  if not fd and len(pa)>1:cap.append((pa,ca))
 for s in bits(own):jp(s,B,W,(K>>s)&1,(s,),())
 if cap:return cap
 mv=[]
 for s in bits(own):
  kg=(K>>s)&1
  for t,l,dr in NB[s]:
   if ((B|W)>>t)&1:continue
   if not kg and dr!=fw:continue
   mv.append(((s,t),()))
 return mv
def apply(B,W,K,sd,pa,ca):
 s=pa[0];e=pa[-1]
 if sd==0:B&=~(1<<s)
 else:W&=~(1<<s)
 for c in ca:
  if sd==0:W&=~(1<<c)
  else:B&=~(1<<c)
 kg=(K>>s)&1;K&=~(1<<s)
 if kg or e//4==(7 if sd==0 else 0):K|=1<<e
 if sd==0:B|=1<<e
 else:W|=1<<e
 return B,W,K
def ev(B,W,K):
 s=0
 for i in bits(B):s+=300 if (K>>i)&1 else VB[i]
 for i in bits(W):s-=300 if (K>>i)&1 else VW[i]
 return s
TT={};ND=[0];BUD=30000
class Stop(Exception):pass
def q(B,W,K,sd,a,b,pl):
 ND[0]+=1
 if ND[0]>BUD:raise Stop
 mv=gen(B,W,K,sd)
 if not mv:return -99999+pl
 cp=[m for m in mv if m[1]]
 if not cp:return ev(B,W,K) if sd==0 else -ev(B,W,K)
 for p,c in cp:
  B2,W2,K2=apply(B,W,K,sd,p,c)
  s=-q(B2,W2,K2,1-sd,-b,-a,pl+1)
  if s>a:a=s
  if a>=b:break
 return a
def srch(B,W,K,sd,d,a,b,pl):
 ND[0]+=1
 if ND[0]>BUD:raise Stop
 k=(B,W,K,sd);e=TT.get(k);tm=None
 if e:
  tm=e[3]
  if e[0]>=d:
   if e[1]==0:return e[2]
   if e[1]==1 and e[2]>a:a=e[2]
   if e[1]==2 and e[2]<b:b=e[2]
   if a>=b:return e[2]
 if d<=0:return q(B,W,K,sd,a,b,pl)
 mv=gen(B,W,K,sd)
 if not mv:return -99999+pl
 mv.sort(key=lambda m:(m[0]!=tm,-len(m[1])))
 a0=a;bs=-10**9;bp=None
 for p,c in mv:
  B2,W2,K2=apply(B,W,K,sd,p,c)
  s=-srch(B2,W2,K2,1-sd,d-1,-b,-a,pl+1)
  if s>bs:bs=s;bp=p
  if bs>a:a=bs
  if a>=b:break
 TT[k]=(d,0 if a0<bs<b else (1 if bs>=b else 2),bs,bp)
 return bs
def alg(i):return chr(97+(i%4)*2+(i//4)%2)+str(i//4+1)
def idx(a):
 r=int(a[1])-1;return r*4+(ord(a[0])-97-r%2)//2
def best(pos,legal,maxd=11,budget=30000):
 global BUD
 BUD=budget;TT.clear()
 p=pos.split();s=p[0];sd=0 if p[1]=='b' else 1
 B=W=K=0
 for i,ch in enumerate(s):
  if ch=='b':B|=1<<i
  elif ch=='B':B|=1<<i;K|=1<<i
  elif ch=='w':W|=1<<i
  elif ch=='W':W|=1<<i;K|=1<<i
 cd=[tuple(idx(m[i:i+2]) for i in range(0,len(m),2)) for m in legal]
 if len(cd)==1:return ''.join(alg(i) for i in cd[0])
 bm=cd[0];ND[0]=0
 for d in range(1,maxd+1):
  try:
   bv=-10**9;cm=bm
   cd.sort(key=lambda p:p!=bm)
   for pa in cd:
    ca=[]
    for a,b in zip(pa,pa[1:]):
     r1,f1=a//4,(a%4)*2+(a//4)%2;r2,f2=b//4,(b%4)*2+(b//4)%2
     if abs(r2-r1)==2:ca.append(sq((r1+r2)//2,(f1+f2)//2))
    B2,W2,K2=apply(B,W,K,sd,pa,tuple(ca))
    v=-srch(B2,W2,K2,1-sd,d-1,-10**9,-bv,1)
    if v>bv:bv=v;cm=pa
   bm=cm
  except Stop:break
 return ''.join(alg(i) for i in bm)
if __name__=="__main__":
 if not E:sys.exit("no env")
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=post("/move",{"game":g["game"],"move":best(g["position"],g["legal_moves"])})
