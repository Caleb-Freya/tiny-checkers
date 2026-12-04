import json,os,sys
from urllib.request import Request,urlopen
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
def post(p,b):
 r=Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with urlopen(r) as f:return json.load(f)
NM=[];ST=[];JP=[]
for s in range(32):
 r=s//4;f=2*(s%4)+(r&1);NM.append("abcdefgh"[f]+str(r+1));st=[];jp=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  r1,f1=r+dr,f+df;t=-1;j=None
  if 0<=r1<8 and 0<=f1<8:
   t=r1*4+f1//2;r2,f2=r+2*dr,f+2*df
   if 0<=r2<8 and 0<=f2<8:j=(t,r2*4+f2//2)
  st.append(t);jp.append(j)
 ST.append(st);JP.append(jp)
PM=[ord(c)-48 for c in "0662266448866<<8:@@:>FF>HNNH0000"]
PK=[ord(c)-56 for c in "04424::64<<86>>::>>68<<46::42440"]
FW=((0,1),(2,3));INF=10**9;MATE=100000;BUD=12500;TT={};ND=[0]
def caps(B,sd,s,king,path,cv,out):
 om,ok,em,ek=2*sd,2*sd+1,2-2*sd,3-2*sd
 E=B[em]|B[ek];O=B[0]|B[1]|B[2]|B[3];found=0
 for d in(range(4)if king else FW[sd]):
  j=JP[s][d]
  if j:
   m,l=j
   if E>>m&1 and not O>>l&1:
    L=list(B);kv=2 if B[ek]>>m&1 else 1
    L[em if B[em]>>m&1 else ek]^=1<<m
    oi=ok if king else om
    L[oi]^=(1<<s)|(1<<l)
    if not king and l>>2==7-7*sd:
     L[om]^=1<<l;L[ok]|=1<<l;out.append((tuple(L),path+(l,),cv+kv))
    else:caps(tuple(L),sd,l,king,path+(l,),cv+kv,out)
    found=1
 if not found and len(path)>1:out.append((B,path,cv))
def gen(B,sd):
 om,ok=2*sd,2*sd+1;out=[]
 for idx,king in((om,0),(ok,1)):
  x=B[idx]
  while x:
   l=x&-x;s=l.bit_length()-1;x^=l;caps(B,sd,s,king,(s,),0,out)
 if out:return out,1
 O=B[0]|B[1]|B[2]|B[3];res=[]
 for idx,king in((om,0),(ok,1)):
  x=B[idx]
  while x:
   l=x&-x;s=l.bit_length()-1;x^=l
   for d in(range(4)if king else FW[sd]):
    t=ST[s][d]
    if t>=0 and not O>>t&1:
     L=list(B);L[idx]^=(1<<s)|(1<<t);cv=0
     if not king and t>>2==7-7*sd:L[om]^=1<<t;L[ok]|=1<<t;cv=1
     res.append((tuple(L),(s,t),cv))
 return res,0
def ev(B):
 s=0;O=B[0]|B[1]|B[2]|B[3]
 for bb,v,t,g in((B[0],100,PM,1),(B[1],150,PK,1),(B[2],100,PM,-1),(B[3],150,PK,-1)):
  x=bb
  while x:
   l=x&-x;i=l.bit_length()-1;x^=l;s+=g*(v+t[i if g>0 else 31-i])
   if v>100:
    for t2 in ST[i]:
     if t2>=0 and not O>>t2&1:s+=2*g
 return s
def S(B,sd,d,a,b,ply,nc,tp):
 ND[0]+=1
 if ND[0]>BUD:raise TimeoutError
 if nc>=40:return 0
 mv,ic=gen(B,sd)
 if not mv:return-MATE+ply
 if tp>=400:return 0
 if d<=0 and not ic:return ev(B)if sd==0 else-ev(B)
 key=(B,sd);ent=TT.get(key)if d>0 else None;bp=None
 if ent:
  ed,vl,fl,bp=ent
  if ed>=d:
   if fl==0:return vl
   if fl==1:a=max(a,vl)
   else:b=min(b,vl)
   if a>=b:return vl
 mv.sort(key=lambda m:-m[2])
 if bp:
  for i,m in enumerate(mv):
   if m[1]==bp:mv.insert(0,mv.pop(i));break
 best=-INF;bp=None;a0=a;dd=d-1 if d>0 else 0
 if len(mv)==1 and d>0:dd=d
 for nb,path,cv in mv:
  v=-S(nb,1-sd,dd,-b,-a,ply+1,0 if ic else nc+1,tp+1)
  if v>best:best=v;bp=path
  if v>a:a=v
  if a>=b:break
 if d>0 and abs(best)<MATE-1000:TT[key]=(d,best,1 if best>=b else 2 if best<=a0 else 0,bp)
 return best
def parse(sp):
 B=[0]*4
 for i,c in enumerate(sp):
  if c!=".":B["bBwW".index(c)]|=1<<i
 return tuple(B)
def choose(B,sd,nc,tp,legal):
 mv,ic=gen(B,sd);cand=[]
 for nb,path,cv in mv:
  st="".join(map(NM.__getitem__,path))
  if st in legal:cand.append((nb,path,st))
 if not cand:return legal[0]
 if len(cand)==1:return cand[0][2]
 best=cand[0];ND[0]=0
 try:
  for d in range(1,64):
   a=-INF;bb=None
   for nb,path,st in cand:
    v=-S(nb,1-sd,d-1,-INF,-a,1,0 if ic else nc+1,tp+1)
    if v>a:a=v;bb=(nb,path,st)
   best=bb or best
 except TimeoutError:pass
 return best[2]
if __name__=="__main__":
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   f=g["position"].split()
   g=post("/move",{"game":g["game"],"move":choose(parse(f[0]),0 if f[1]=="b" else 1,int(f[2]),g["plies"],g["legal_moves"])})
