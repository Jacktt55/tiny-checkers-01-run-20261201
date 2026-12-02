import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh"
def post(p,b):
 q=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q)as r:return json.load(r)
 except Exception as e:sys.exit(str(e))
D=((-1,-1),(1,-1),(-1,1),(1,1))
def Q(f,r):return r*4+(f-(r&1))//2 if 0<=f<8 and 0<=r<8 else-1
A=[];J=[]
for s in range(32):
 f=(s%4)*2+(s//4)%2;r=s//4
 A.append([Q(f+d,r+e)for d,e in D]);J.append([Q(f+2*d,r+2*e)for d,e in D])
def jmp(B,s,i,pa,ca,out):
 p=B[i];m=0
 for k in((0,1,2,3)if abs(p)==2 else(2,3)if s>0 else(0,1)):
  a=A[i][k]
  if a>=0 and B[a]*s<0:
   l=J[i][k]
   if l>=0 and not B[l]:
    v=B[a];B[i]=0;B[a]=0;B[l]=p;m=1
    if(p==1 and l>=28)or(p==-1 and l<4):out.append((pa+(l,),ca+(a,)))
    else:jmp(B,s,l,pa+(l,),ca+(a,),out)
    B[i]=p;B[a]=v;B[l]=0
 if not m and len(pa)>1:out.append((pa,ca))
def gen(B,s):
 c=[]
 for i,p in enumerate(B):
  if p*s>0:jmp(B,s,i,(i,),(),c)
 if c:return c
 m=[]
 for i,p in enumerate(B):
  if p*s>0:
   for k in((0,1,2,3)if abs(p)==2 else(2,3)if s>0 else(0,1)):
    a=A[i][k]
    if a>=0 and not B[a]:m.append(((i,a),()))
 return m
def app(B,m):
 C=B[:];p=C[m[0][0]];C[m[0][0]]=0
 for c in m[1]:C[c]=0
 l=m[0][-1];C[l]=2 if p==1 and l>=28 else-2 if p==-1 and l<4 else p
 return C
def ms(m):return"".join(F[(x%4)*2+(x//4)%2]+str(x//4+1)for x in m[0])
def ev(B,s):
 t=0
 for i,p in enumerate(B):
  if p:
   f=(i%4)*2+(i//4)%2;r=i//4
   v=(100+4*(r if p>0 else 7-r))if abs(p)==1 else 300+6-abs(f-3)-abs(r-3)
   t+=v if p>0 else-v
 return t if s>0 else-t
T={};N=0;LIM=40000
class X(Exception):pass
def qs(B,s,a,b):
 global N;N+=1
 if N>LIM:raise X
 v=ev(B,s)
 if v>=b:return b
 if v>a:a=v
 c=[m for m in gen(B,s)if m[1]]
 c.sort(key=lambda m:-sum(100 if abs(B[x])==1 else 300 for x in m[1]))
 for m in c:
  v=-qs(app(B,m),-s,-b,-a)
  if v>=b:return b
  if v>a:a=v
 return a
def sr(B,s,d,a,b,pl):
 global N;N+=1
 if N>LIM:raise X
 k=(tuple(B),s);e=T.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=b:return e[2]
  if e[1]==2 and e[2]<=a:return e[2]
 if d<=0:return qs(B,s,a,b)
 ms=gen(B,s)
 if not ms:return-10000+pl
 a0=a;bm=e[3]if e else None
 ms.sort(key=lambda m:(m!=bm,-sum(100 if abs(B[x])==1 else 300 for x in m[1])))
 bt=-10**9;bv=None
 for i,m in enumerate(ms):
  C=app(B,m)
  if i==0:v=-sr(C,-s,d-1,-b,-a,pl+1)
  else:
   v=-sr(C,-s,d-1,-a-1,-a,pl+1)
   if a<v<b:v=-sr(C,-s,d-1,-b,-a,pl+1)
  if v>bt:bt=v;bv=m
  if bt>a:a=bt
  if a>=b:break
 T[k]=(d,2 if bt<=a0 else 1 if bt>=b else 0,bt,bv)
 return bt
def best(B,s):
 global N
 ms=gen(B,s)
 if not ms:return None
 if len(ms)==1:return ms[0]
 if len(T)>150000:T.clear()
 bm=ms[0];N=0
 for d in range(1,10):
  try:sr(B,s,d,-10**9,10**9,0)
  except X:break
  e=T.get((tuple(B),s))
  if e and e[3]:bm=e[3]
 return bm
def bd(p):
 B=[0]*32
 for i,c in enumerate(p.split()[0]):B[i]={'b':1,'B':2,'w':-1,'W':-2}.get(c,0)
 return B
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  B=bd(g["position"]);s=1 if g["position"].split()[1]=="b" else-1
  m=best(B,s)
  try:g=post("/move",{"game":g["game"],"move":ms(m)if m else g["legal_moves"][0]})
  except SystemExit:g=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
