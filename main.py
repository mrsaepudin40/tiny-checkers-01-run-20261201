import json,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
S=[];J=[]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  a=r+1-(d>1)*2;b=f-1+(d%2)*2;S.append(a*4+(b>>1) if 0<=a<8 and 0<=b<8 else -1)
  a+=1-(d>1)*2;b+=-1+(d%2)*2;J.append(a*4+(b>>1) if 0<=a<8 and 0<=b<8 else -1)
M=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
G=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
N=0;L=0;X=0;T={};H=[];GP=0;NB=4000
lb=lambda x:(x&-x).bit_length()-1
def ev(B,W,K,s):
 m=p=n=0;x=B
 while x:
  q=lb(x);x^=1<<q;n+=1
  if K>>q&1:m+=180;p+=G[q]
  else:m+=100;p+=M[q]
 x=W
 while x:
  q=lb(x);x^=1<<q;n+=1
  if K>>q&1:m-=180;p-=G[31-q]
  else:m-=100;p-=M[31-q]
 return (m+p+int(m*(24-n)/96))*(1-2*s)
def gn(B,W,K,s):
 us=B if s==0 else W;th=W if s==0 else B;oc=B|W;cr=15<<28*(s==0);mv=[];sn=set()
 def jp(st,sq,kg,ds,o,t,tk,pa):
  an=False
  for d in ds:
   ln=J[sq*4+d]
   if ln<0 or o>>ln&1:continue
   md=S[sq*4+d]
   if not t>>md&1:continue
   an=True;w=tk|1<<md
   if not kg and cr>>ln&1:
    if (st,ln,w) not in sn and not sn.add((st,ln,w)):mv.append((st,ln,w,pa+(ln,),1))
   else:jp(st,ln,kg,ds,o&~(1<<md),t&~(1<<md),w,pa+(ln,))
  if not an and tk and (st,sq,tk) not in sn and not sn.add((st,sq,tk)):mv.append((st,sq,tk,pa,0))
 pc=[];x=us
 while x:
  q=lb(x);x^=1<<q;kg=K>>q&1;pc.append((q,kg,(0,1,2,3) if kg else (0,1) if s==0 else (2,3)))
 for q,kg,ds in pc:jp(q,q,kg,ds,oc&~(1<<q),th,0,(q,))
 if mv:return mv
 for q,kg,ds in pc:
  for d in ds:
   t=S[q*4+d]
   if t>=0 and not oc>>t&1:mv.append((q,t,0,(q,t),1 if not kg and cr>>t&1 else 0))
 return mv
def ap(B,W,K,s,q,m):
 f,t,c,pa,cr=m;bf=1<<f;bt=1<<t;wk=K>>f&1
 if s==0:B=B^bf|bt;W&=~c
 else:W=W^bf|bt;B&=~c
 K&=~c
 if wk:K^=bf|bt
 elif cr:K|=bt
 return B,W,K,1-s,0 if c else q+1
def sr(B,W,K,s,q,p,d,a,b):
 global N,X
 N+=1
 if L and N>=L:X=1;return 0
 if q>=40:return 0
 mv=gn(B,W,K,s)
 if not mv:return -100000+p
 if GP+p>=400:return 0
 if d<=0 and not mv[0][2]:return ev(B,W,K,s)
 ky=(B,W,K,s,q);e=T.get(ky);tm=(-1,-1,-1)
 if e and e[0]>=d:
  sc=e[2]+(-p if e[2]>99872 else p if e[2]<-99872 else 0)
  if e[1]==1 or e[1]==2 and sc>=b or e[1]==3 and sc<=a:return sc
  tm=e[3]
 mv.sort(key=lambda m:-(6000000 if m[:3]==tm else 5000000+(m[2].bit_count()*4+(m[2]&K).bit_count())*2+m[4] if m[2] else 4000000 if m[4] else H[s*1024+m[0]*32+m[1]]))
 a0=a;best=-100001;bm=mv[0]
 for m in mv:
  B2,W2,K2,s2,q2=ap(B,W,K,s,q,m);sc=-sr(B2,W2,K2,s2,q2,p+1,d-1,-b,-a)
  if X:return 0
  if sc>best:best=sc;bm=m
  if sc>a:a=sc
  if a>=b:
   if not m[2] and not m[4]:H[s*1024+m[0]*32+m[1]]+=d*d+1
   break
 if not X:
  fl=3 if best<=a0 else 2 if best>=b else 1
  T[ky]=(d,fl,best+(p if best>99872 else -p if best<-99872 else 0),bm[:3])
 return best
def rt(B,W,K,s,q):
 global N,L,X,T,H
 mv=gn(B,W,K,s)
 if len(mv)==1:return mv[0]
 T={};H=[0]*2048;N=0;X=0;best=mv[0];od=mv
 for d in range(1,17):
  L=0 if d==1 else NB;a=-100001;sc=[]
  for m in od:
   B2,W2,K2,s2,q2=ap(B,W,K,s,q,m);v=-sr(B2,W2,K2,s2,q2,1,d-1,-100001,-a)
   if X:break
   sc.append((v,m))
   if v>a:a=v
  if X:break
  sc.sort(key=lambda z:-z[0]);od=[m for _,m in sc];best=od[0]
  if sc[0][0]>=99872:break
 return best
def po(p,b):
 r=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with u.urlopen(r) as z:return json.load(z)
def sn(sq):
 r=sq>>2;f=(sq&3)*2+(r&1);return "abcdefgh"[f]+str(r+1)
def sq(n):
 return (int(n[1])-49)*4+(ord(n[0])-97)//2
if __name__=="__main__":
 while True:
  g=po("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   ps=g["position"].split();B=W=K=0
   for i,ch in enumerate(ps[0]):
    k="bBwW".find(ch)
    if k>=0:
     v=1<<i
     if k<2:B|=v
     else:W|=v
     if k&1:K|=v
   GP=g["plies"];mv=rt(B,W,K,0 if ps[1]=="b" else 1,int(ps[2]));ms="".join(sn(x) for x in mv[3])
   if ms not in g["legal_moves"]:
    for lm in g["legal_moves"]:
     ss=[sq(lm[i:i+2]) for i in range(0,len(lm),2)]
     if ss[0]==mv[0] and ss[-1]==mv[1]:ms=lm;break
   g=po("/move",{"game":g["game"],"move":ms})
