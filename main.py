import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL")
def post(p,b):
 q=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q)as r:return json.load(r)
 except Exception as e:sys.exit(e)
def sq(r,f):return r*4+(f-r%2)//2
NB=[[(sq(r+dr,f+df),sq(r+2*dr,f+2*df)if 0<=r+2*dr<8 and 0<=f+2*df<8 else None,dr)for dr,df in((-1,-1),(-1,1),(1,-1),(1,1))if 0<=r+dr<8 and 0<=f+df<8]for i in range(32)for r,f in[(i//4,(i%4)*2+(i//4)%2)]]
VB=[100+6*(i//4)+8*(i in(13,14,17,18))+8*(i<4)for i in range(32)]
VW=VB[::-1]
def _t(V):return[[sum(V[8*c+i]for i in range(8)if x>>i&1)for x in range(256)]for c in range(4)]
TB,TW=_t(VB),_t(VW)
def ev(B,W,K):
 s=300*((K&B).bit_count()-(K&W).bit_count())
 for T,m,g in((TB,B&~K,1),(TW,W&~K,-1)):
  s+=g*(T[0][m&255]+T[1][(m>>8)&255]+T[2][(m>>16)&255]+T[3][m>>24])
 return s+s*(24-(B|W).bit_count())//32
def gen(B,W,K,sd,co=0):
 own=(B,W)[sd];fw=1-2*sd;fr=7-7*sd;cap=[]
 def jp(s,b,w,kg,pa,ca):
  op=(w,b)[sd];fd=0
  for t,l,dr in NB[s]:
   if l is None or not op>>t&1 or(b|w)>>l&1:continue
   if not kg and dr!=fw:continue
   fd=1
   b2,w2=(b,w&~(1<<t))if not sd else(b&~(1<<t),w)
   if sd:w2=w2&~(1<<s)|1<<l
   else:b2=b2&~(1<<s)|1<<l
   if not kg and l//4==fr:cap.append((pa+(l,),ca+(t,)));continue
   jp(l,b2,w2,kg,pa+(l,),ca+(t,))
  if not fd and len(pa)>1:cap.append((pa,ca))
 for kg in 0,1:
  x=own&(K if kg else~K)
  while x:
   b=x&-x;s=b.bit_length()-1;x^=b;jp(s,B,W,kg,(s,),())
 if cap or co:return cap
 mv=[];occ=B|W
 for kg in 0,1:
  x=own&(K if kg else~K)
  while x:
   b=x&-x;s=b.bit_length()-1;x^=b
   for t,l,dr in NB[s]:
    if(kg or dr==fw)and not occ>>t&1:mv.append(((s,t),()))
 return mv
def apply(B,W,K,sd,pa,ca):
 s,e=pa[0],pa[-1];x=[B,W];x[sd]&=~(1<<s)
 for c in ca:x[1-sd]&=~(1<<c)
 kg=K>>s&1;K&=~(1<<s)
 if kg or e//4==7-7*sd:K|=1<<e
 x[sd]|=1<<e
 return x[0],x[1],K
TT={};ND=[0];BUD=0
class Stop(Exception):pass
def hm(B,W,K,sd):
 x=(B,W)[sd];f=1-2*sd
 while x:
  b=x&-x;s=b.bit_length()-1;x^=b
  for t,l,d in NB[s]:
   if not(B|W)>>t&1 and(K>>s&1 or d==f):return 1
def q(B,W,K,sd,a,b,pl):
 ND[0]+=1
 if ND[0]>BUD:raise Stop
 cp=gen(B,W,K,sd,True)
 if not cp:
  if not hm(B,W,K,sd):return-99999+pl
  return ev(B,W,K)*(1-2*sd)
 for p,c in cp:
  B2,W2,K2=apply(B,W,K,sd,p,c)
  s=-q(B2,W2,K2,1-sd,-b,-a,pl+1)
  if s>a:a=s
  if a>=b:break
 return a
def srch(B,W,K,sd,d,a,b,pl):
 ND[0]+=1
 if ND[0]>BUD:raise Stop
 k=B|(W<<32)|(K<<64)|(sd<<96);e=TT.get(k);tm=0
 if e:
  tm=e[3]
  if e[0]>=d:
   if e[1]==0:return e[2]
   if e[1]==1 and e[2]>a:a=e[2]
   if e[1]==2 and e[2]<b:b=e[2]
   if a>=b:return e[2]
 if d<=0:return q(B,W,K,sd,a,b,pl)
 mv=gen(B,W,K,sd)
 if not mv:return-99999+pl
 mv.sort(key=lambda m:(m[0]!=tm,-len(m[1])))
 a0=a;bs=-10**9;bp=0;nd=d-1 if len(mv)>1 else d
 for p,c in mv:
  B2,W2,K2=apply(B,W,K,sd,p,c)
  s=-srch(B2,W2,K2,1-sd,nd,-b,-a,pl+1)
  if s>bs:bs=s;bp=p
  if bs>a:a=bs
  if a>=b:break
 TT[k]=(d,0 if a0<bs<b else(1 if bs>=b else 2),bs,bp)
 return bs
def alg(i):return chr(97+(i%4)*2+(i//4)%2)+str(i//4+1)
def idx(a):r=int(a[1])-1;return r*4+(ord(a[0])-97-r%2)//2
def best(pos,legal,budget=40000):
 global BUD
 BUD=budget;TT.clear()
 p=pos.split();sd=p[1]!='b';B=W=K=0
 for i,c in enumerate(p[0]):B|=(c in'bB')<<i;W|=(c in'wW')<<i;K|=(c in'BW')<<i
 cd=[tuple(idx(m[i:i+2])for i in range(0,len(m),2))for m in legal]
 if len(cd)==1:return''.join(alg(i)for i in cd[0])
 bm=cd[0];ND[0]=0
 for d in range(1,12):
  try:
   bv=-10**9;cm=bm;cd.sort(key=lambda p:p!=bm)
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
 return''.join(alg(i)for i in bm)
if __name__=="__main__":
 while 1:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":best(g["position"],g["legal_moves"])})
