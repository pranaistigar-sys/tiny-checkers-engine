import json,os,http.client as h
U=os.environ["MAKEFUN_ENV_URL"];c=h.HTTPConnection(U[7:])
M=1e5
ST=[[-1]*4 for _ in range(32)]
AD=[0,0,2,4,7,11,16,0];VP=[0]*32;VK=[0]*32
for s in range(32):
 r,f=s>>2,(s&3)*2+(s>>2&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:ST[s][d]=x*4+(y>>1)
 v=AD[r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f in(0,7):v-=1
 if r==0:v+=8 if f in(2,6) else 4*(f==4)
 VP[s]=100+v;VK[s]=130+3*(min(f,7-f)+min(r,7-r))-6
TT={};KIL=[[0,0]for _ in range(128)];HIS=[0]*1024;ND=[0];LIM=13e3
A=Exception
def E(u,t,k):
 s=0
 for w,m in enumerate((u,t)):
  while m:
   b=m&-m;q=b.bit_length()-1;m^=b;z=31-q if w else q;s+=(-1 if w else 1)*(VK[z] if k>>q&1 else VP[z])
 return s+s*(24-(u|t).bit_count())//48
def J(a,sq,u,t,k,tn,cr,ms,cs,n,kd,fd):
 y=0
 for d in fd:
  mid=ST[sq][d];ld=ST[mid][d] if mid>=0 else -1
  if mid>=0 and ld>=0 and t>>mid&1 and not(u|t)>>ld&1:
   y=1;nt=t^(1<<mid);nu=u&~(1<<sq)|(1<<ld)
   if not kd and cr>>ld&1:ms.append(a|(ld<<5)|(1<<10));cs.append(tn|(1<<mid));n+=1
   else:n=J(a,ld,nu,nt,k&~(1<<mid),tn|(1<<mid),cr,ms,cs,n,kd,fd)
 if not y and tn:ms.append(a|(sq<<5));cs.append(tn);n+=1
 return n
def G(u,t,k,sd,ms,cs):
 n=0;m=u;cr=15<<28 if sd==0 else 15;F=lambda kd:(0,1,2,3) if kd else((0,1) if sd==0 else(2,3))
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b;kd=k>>q&1;n=J(q,q,u,t,k,0,cr,ms,cs,n,kd,F(kd))
 if n:return n
 o=u|t;m=u
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b;kd=k>>q&1
  for d in F(kd):
   to=ST[q][d]
   if to>=0 and not o>>to&1:
    ms.append(q|(to<<5)|((1<<10) if not kd and cr>>to&1 else 0));cs.append(0);n+=1
 return n
def S(u,t,k,sd,q,d,a,b,ply):
 ND[0]+=1
 if ND[0]>LIM:raise A
 if q>=40:return 0
 ms=[];cs=[];n=G(u,t,k,sd,ms,cs)
 if n==0:return -M+ply
 cp=cs[0]
 if d<=0 and not cp:return E(u,t,k)
 y=u|(t<<32)|(k<<64)|(sd<<96)|(q<<97);e=TT.get(y);tm=-1;tc=0
 if e and e[0]>=d:
  if e[1]==1 or e[1]==2 and e[2]>=b or e[1]==3 and e[2]<=a:return e[2]
  tm=e[3];tc=e[4]
 o=[]
 for i in range(n):
  m2=ms[i];c=cs[i]
  if m2==tm and c==tc:v=600
  elif c:v=500+c.bit_count()*4+(c&k).bit_count()
  elif m2>>10&1:v=400
  elif m2==KIL[ply][0]:v=300
  elif m2==KIL[ply][1]:v=290
  else:v=HIS[m2&1023]
  o.append((-v,i))
 o.sort();a0=a;be=-M-1;bm=ms[0];bc=cs[0]
 for j,(_,i) in enumerate(o):
  m2=ms[i];c=cs[i];f=m2&31;to=m2>>5&31;w=k>>f&1;nk=k&~c
  if w:nk^=(1<<f)|(1<<to)
  elif m2>>10&1:nk|=1<<to
  u2=t&~c;t2=u^(1<<f)|(1<<to)
  s2=-S(u2,t2,nk,sd^1,0 if c else q+1,d-1-(j>2 and d>3 and not c and not(m2>>10&1)),-b,-a,ply+1)
  if s2>be:be=s2;bm=m2;bc=c
  if s2>a:a=s2
  if a>=b:
   if not c and not m2>>10&1:
    if KIL[ply][0]!=m2:KIL[ply][1]=KIL[ply][0];KIL[ply][0]=m2
    HIS[m2&1023]+=d*d+1
   break
 TT[y]=(d,3 if be<=a0 else 2 if be>=b else 1,be,bm,bc)
 return be
def Y(B,W,K,sd,mv):
 sq=[(ord(mv[i+1])-49)*4+((ord(mv[i])-97)>>1) for i in range(0,len(mv),2)];f=sq[0];kd=K>>f&1
 for x,y in zip(sq,sq[1:]):
  r1,f1=x>>2,(x&3)*2+(x>>2&1);r2,f2=y>>2,(y&3)*2+(y>>2&1)
  if abs(r2-r1)==2:
   z=((r1+r2)//2)*4+((f1+f2)//2>>1)
   if sd==0:W^=1<<z
   else:B^=1<<z
   K&=~(1<<z)
 if sd==0:B^=1<<f;B|=1<<sq[-1]
 else:W^=1<<f;W|=1<<sq[-1]
 if kd:K^=1<<f;K|=1<<sq[-1]
 elif(sd==0 and sq[-1]>=28)or(sd==1 and sq[-1]<4):K|=1<<sq[-1]
 return(B,W,K) if sd==0 else(W,B,K)
def P(p,b):
 c.request("POST",p,json.dumps(b));return json.load(c.getresponse())
def C(g):
 s=g["position"].split();sd=0 if s[1]=="b" else 1;q=int(s[2]);B=W=K=0
 for i,ch in enumerate(s[0]):
  if ch=="b":B|=1<<i
  elif ch=="B":B|=1<<i;K|=1<<i
  elif ch=="w":W|=1<<i
  elif ch=="W":W|=1<<i;K|=1<<i
 lm=g["legal_moves"]
 if len(lm)==1:return lm[0]
 R=[(mv,)+Y(B,W,K,sd,mv)+(0 if len(mv)>4 else q+1,) for mv in lm]
 be=R[0][0];ND[0]=0
 for d in range(40):
  try:
   a=-M-1;D={};bb=be
   for mv,u2,t2,K2,qq in R:
    v=-S(t2,u2,K2,sd^1,qq,d-1,-M-1,-a,1);D[mv]=v
    if v>a:a=v;bb=mv
   be=bb
   if a>=M-1000:break
   R.sort(key=lambda r:-D[r[0]])
  except A:break
 return be
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":g=P("/move",{"game":g["game"],"move":C(g)})
