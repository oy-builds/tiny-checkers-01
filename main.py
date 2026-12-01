import json,os,sys,urllib.request,urllib.error
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 r=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r) as s:return json.load(s)
 except Exception:sys.exit(1)
def xy(i):
 y=i//4;return (i%4)*2+(y&1),y
def ix(x,y):return y*4+x//2
SQ=[xy(i) for i in range(32)]
STEP=[];JUMP=[]
for i in range(32):
 x,y=SQ[i];st=[];ju=[]
 for dx,dy in((1,1),(-1,1),(1,-1),(-1,-1)):
  nx,ny=x+dx,y+dy
  st.append(ix(nx,ny)if 0<=nx<8 and 0<=ny<8 else -1)
  lx,ly=x+2*dx,y+2*dy
  ju.append((ix(nx,ny),ix(lx,ly))if 0<=lx<8 and 0<=ly<8 else None)
 STEP.append(st);JUMP.append(ju)
D={1:(0,1),3:(2,3),2:(0,1,2,3),4:(0,1,2,3)}
EVT=[[0]*32]
for p in(1,2,3,4):
 s=1 if p<3 else-1;t=[]
 for i in range(32):
  x,y=SQ[i];c=4 if 2<=x<=5 else 0
  v=s*(100+7*(y if p<3 else 7-y)+c+(6 if y in(0,7)else 0))if p in(1,3)else s*(268+14-abs(2*x-7)-abs(2*y-7))
  t.append(v)
 EVT.append(t)
def caps(bd,i,p,path,cv,out):
 foe=(3,4)if p<3 else(1,2);hit=0
 for d in D[p]:
  j=JUMP[i][d]
  if j:
   m,l=j
   if bd[m] in foe and bd[l]==0:
    hit=1;q=bd[m];bd[m]=0;bd[i]=0;v=cv+(280 if q in(2,4)else 100)
    if p in(1,3)and l//4 in(0,7):
     bd[l]=p+1;out.append((path+[l],list(bd),v+60))
    else:
     bd[l]=p
     if not caps(bd,l,p,path+[l],v,out):out.append((path+[l],list(bd),v))
    bd[m]=q;bd[i]=p;bd[l]=0
 return hit
def gen(bd,side):
 own=(1,2)if side==0 else(3,4);co=[]
 for i in range(32):
  if bd[i] in own:caps(bd,i,bd[i],[i],0,co)
 if co:return co
 out=[]
 for i in range(32):
  p=bd[i]
  if p not in own:continue
  for d in D[p]:
   j=STEP[i][d]
   if j>=0 and bd[j]==0:
    nb=list(bd);nb[i]=0;cr=p in(1,3)and j//4 in(0,7)
    nb[j]=p+1 if cr else p
    out.append(([i,j],nb,60 if cr else 0))
 return out
def ev(bd):return sum(EVT[p][i]for i,p in enumerate(bd)if p)
INF=10**7;TT={};ND=[0];BUD=[9000]
class Out(Exception):pass
def tick():
 ND[0]+=1
 if ND[0]>BUD[0]:raise Out
def qs(bd,side,a,b,nc):
 tick()
 if nc>=40:return 0
 ms=gen(bd,side)
 if not ms:return -100000
 if ms[0][2]<100:return ev(bd)if side==0 else-ev(bd)
 ms.sort(key=lambda m:-m[2]);best=-INF
 for t,nb,o in ms:
  v=-qs(nb,1-side,-b,-a,0)
  if v>best:best=v
  if v>a:a=v
  if a>=b:break
 return best
def search(bd,side,d,a,b,nc):
 tick()
 if nc>=40:return 0
 if d==0:return qs(bd,side,a,b,nc)
 k=(bytes(bd),side);e=TT.get(k);bm=None
 if e:
  if e[0]>=d:
   if e[2]==0:return e[1]
   if e[2]==1:a=max(a,e[1])
   else:b=min(b,e[1])
   if a>=b:return e[1]
  bm=e[3]
 ms=gen(bd,side)
 if not ms:return -100000-d
 ms.sort(key=lambda m:-(m[2]+(10000 if tuple(m[0])==bm else 0)))
 a0=a;best=-INF;bp=None
 for t,nb,o in ms:
  v=-search(nb,1-side,d-1,-b,-a,0 if o>=100 else nc+1)
  if v>best:best=v;bp=tuple(t)
  if v>a:a=v
  if a>=b:break
 TT[k]=(d,best,2 if best<=a0 else 1 if best>=b else 0,bp)
 return best
def apply(bd,path):
 nb=list(bd);p=bd[path[0]]
 for a1,b1 in zip(path,path[1:]):
  x1,y1=SQ[a1];x2,y2=SQ[b1]
  if abs(x2-x1)==2:nb[ix((x1+x2)//2,(y1+y2)//2)]=0
 nb[path[0]]=0
 nb[path[-1]]=p+1 if p in(1,3)and SQ[path[-1]][1]in(0,7)else p
 return nb
MP={".":0,"b":1,"B":2,"w":3,"W":4}
def choose(pos,legal):
 f=pos.split();bd=[MP[c]for c in f[0]]
 side=0 if f[1]=="b"else 1;nc=int(f[2]);cand=[]
 for mv in legal:
  path=[ix(ord(mv[i])-97,int(mv[i+1])-1)for i in range(0,len(mv),2)]
  cap=len(path)>1 and abs(SQ[path[1]][0]-SQ[path[0]][0])==2
  cand.append((mv,apply(bd,path),0 if cap else nc+1))
 if len(cand)==1:return cand[0][0]
 pc=32-bd.count(0)
 BUD[0]=30000 if pc<=8 else 18000 if pc<=12 else 12000
 TT.clear();ND[0]=0;best=cand[0][0];order=cand
 for d in range(3,40):
  a=-INF;sc=[]
  try:
   for mv,nb,n2 in order:
    v=-search(nb,1-side,d-1,-INF,-a,n2)
    sc.append((v,mv,nb,n2))
    if v>a:a=v
  except Out:break
  sc.sort(key=lambda z:-z[0]);order=[(mv,nb,n2)for v,mv,nb,n2 in sc];best=order[0][0]
 return best
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
