import os,json,urllib.request as u
R=[i//4 for i in range(32)]
C=[2*(i%4)+(1 if (i//4)%2 else 0) for i in range(32)]
def ix(s): return (ord(s[1])-49)*4+(ord(s[0])-97)//2
JN=[[] for _ in range(32)]
ST=[[] for _ in range(32)]
for i in range(32):
 for dr,dc in ((1,-1),(1,1),(-1,-1),(-1,1)):
  r2,c2=R[i]+dr,C[i]+dc
  if 0<=r2<8 and 0<=c2<8 and (r2+c2)%2==0:
   j=r2*4+c2//2;ST[i].append((dr,j))
   r3,c3=r2+dr,c2+dc
   if 0<=r3<8 and 0<=c3<8: JN[i].append((dr,j,r3*4+c3//2))
RB=[0,2,4,7,11,17,26,40]
CC=[3-int(abs(C[i]-3.5)) for i in range(32)]
PK=[4-int(abs(C[i]-3.5))-int(abs(R[i]-3.5)) for i in range(32)]
BUD=16000
N=0
TT={}
KI=[(0,0)]*48
HI=[[0]*32 for _ in range(32)]
class A(Exception): pass
def ev(b,sd):
 s=0;m=0;n=0
 for i,p in enumerate(b):
  if p==1: s+=100+RB[R[i]]+CC[i];m+=100;n+=1
  elif p==2: s+=165+PK[i];m+=165;n+=1
  elif p==3: s-=100+RB[7-R[i]]+CC[31-i];m-=100;n+=1
  elif p==4: s-=165+PK[i];m-=165;n+=1
 s=s-m+m*(172-n*3)//100
 return s if sd==0 else -s
def jm(b,sd,i,p,path,out):
 for dr,m,l in JN[i]:
  if p%2 and ((p==1 and dr<0) or (p==3 and dr>0)): continue
  e=3 if sd==0 else 1
  if b[m] in (e,e+1) and b[l]==0:
   q=b[:];q[m]=0;q[l]=p;q[i]=0
   if (p==1 and R[l]==7) or (p==3 and R[l]==0): out.append(path+(l,))
   else:
    n=len(out);jm(q,sd,l,p,path+(l,),out)
    if len(out)==n: out.append(path+(l,))
def gen(b,sd):
 caps=[];qui=[]
 own=(1,2) if sd==0 else (3,4)
 for i,p in enumerate(b):
  if p not in own: continue
  jm(b,sd,i,p,(i,),caps)
  if not caps:
   for dr,l in ST[i]:
    if p%2 and ((p==1 and dr<0) or (p==3 and dr>0)): continue
    if b[l]==0: qui.append((i,l))
 return (True,caps) if caps else (False,qui)
def ap(b,path):
 q=b[:];p=q[path[0]];q[path[0]]=0
 for a,z in zip(path,path[1:]):
  if abs(R[a]-R[z])==2:
   m=(R[a]+R[z])//2*4+((C[a]+C[z])//2)//2
   q[m]=0
 q[path[-1]]=2 if p==1 and R[path[-1]]==7 else 4 if p==3 and R[path[-1]]==0 else p
 return q
def cv(b,m):
 s=0
 for a,z in zip(m,m[1:]):
  if abs(R[a]-R[z])==2:
   p=b[(R[a]+R[z])//2*4+((C[a]+C[z])//2)//2]
   s+=165 if p>1 else 100
 return s
def sr(b,sd,d,a,be,pl):
 global N
 N+=1
 if N>BUD: raise A()
 caps,ms=gen(b,sd)
 if not ms: return -100000+pl
 if d<=0 and not caps: return ev(b,sd)
 kb=bytes(b);oa=a
 e=TT.get((kb,sd))
 if e and e[0]>=d:
  if e[2]==0: return e[1]
  if e[2]==1 and e[1]>=be: return e[1]
  if e[2]==2 and e[1]<=a: return e[1]
 if e and e[3] in ms: ms=[e[3]]+[m for m in ms if m!=e[3]]
 elif len(ms)>1:
  k=KI[pl] if pl<48 else (0,0)
  ms=sorted(ms,key=lambda m:(-cv(b,m),-(m[0]==k[0] and m[-1]==k[1]),-HI[m[0]][m[-1]],-len(m),m))
 bs=-10**9;bm=None;fi=1
 for m in ms:
  nd=d-1 if d>0 else 0
  if fi: v=-sr(ap(b,m),1-sd,nd,-be,-a,pl+1);fi=0
  else:
   v=-sr(ap(b,m),1-sd,nd,-a-1,-a,pl+1)
   if a<v<be: v=-sr(ap(b,m),1-sd,nd,-be,-a,pl+1)
  if v>bs: bs=v;bm=m
  if bs>a: a=bs
  if a>=be:
   HI[m[0]][m[-1]]+=d*d
   if len(m)==2 and pl<48: KI[pl]=(m[0],m[-1])
   break
 TT[(kb,sd)]=(d,bs,2 if bs<=oa else 1 if bs>=be else 0,bm)
 return bs
def choose(b,sd,legal):
 global N,TT,HI,KI
 if len(legal)==1: return legal[0]
 TT={};HI=[[0]*32 for _ in range(32)];KI=[(0,0)]*48;best=legal[0]
 N=0
 for d in range(1,13):
  if d>1 and N>BUD*1//2: break
  try:
   sc=-10**9;mv=None;a=-10**9
   for m in [best]+[x for x in legal if x!=best]:
    path=tuple(ix(m[k:k+2]) for k in range(0,len(m),2))
    v=-sr(ap(b,path),1-sd,d-1,-10**9,-a,1)
    if v>sc: sc=v;mv=m
    if sc>a: a=sc
   best=mv
  except A: break
 return best
def post(p,o):
 q=u.Request(os.environ['MAKEFUN_ENV_URL']+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 try:
  with u.urlopen(q) as r: return json.load(r)
 except Exception as e:
  try: return json.load(e)
  except Exception: return {}
def main():
 while True:
  g=post('/game',{})
  if g.get('status')=='done': return
  while g.get('status')=='your_move':
   s=g['position'].split()
   mp={'.':0,'b':1,'B':2,'w':3,'W':4}
   b=[mp[ch] for ch in s[0]]
   sd=0 if g['colour']=='black' else 1
   mv=choose(b,sd,g['legal_moves'])
   g=post('/move',{'game':g['game'],'move':mv})
if __name__=='__main__': main()
