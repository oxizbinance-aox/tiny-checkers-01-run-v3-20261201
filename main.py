import os,json,http.client as C;M=100000;G=4500;T=[0,0,1,3,5,7,11,0];TT={};KI=[[0,0]for _ in range(64)];HI=[0]*4096;N=[0];pc=int.bit_count
class A(Exception):pass
def ps(p):
 q=p.split();L=[0]*4
 for i,ch in enumerate(q[0]):
  k='bBwW'.find(ch)
  if k+1:
   r=i//4;L[k]|=1<<r*8+(i%4)*2+(r&1)
 return(*L,q[1]<'c',int(q[2]))
D=((1,-1),(1,1),(-1,-1),(-1,1))
def ds(k,bl):return D if k else D[:2]if bl else D[2:]
def cp(P,bl):
 w=0 if bl else 2;o=2 if bl else 0;out=[]
 def df(s,k,B,ph,ca):
  f=0;r,q=s>>3,s&7;en=B[o]|B[o+1];oc=B[0]|B[1]|B[2]|B[3]
  for dr,dj in ds(k,bl):
   m,n=r+dr,q+dj;u,v=r+2*dr,q+2*dj
   if 0<=u<8 and 0<=v<8:
    j=m*8+n;e=u*8+v
    if en>>j&1 and not oc>>e&1:
     f=1;L=list(B);cr=not k and(u==7 if bl else u==0)
     L[o]&=~(1<<j);L[o+1]&=~(1<<j)
     L[w]&=~(1<<s);L[w+1]&=~(1<<s)
     L[w+1 if cr or k else w]|=1<<e
     if cr:out.append((ph+(e,),ca|(1<<j),1))
     else:df(e,k,tuple(L),ph+(e,),ca|(1<<j))
  if not f and len(ph)>1:out.append((ph,ca,0))
 for x,k in(P[w],0),(P[w+1],1):
  while x:
   t=x&-x;s=t.bit_length()-1;x^=t;df(s,k,P,(s,),0)
 return out
def gn(P,bl):
 c=cp(P,bl)
 if c:c.sort(key=lambda m:-pc(m[1])*2-m[2]);return c
 w=0 if bl else 2;oc=P[0]|P[1]|P[2]|P[3];out=[]
 for x,k in(P[w],0),(P[w+1],1):
  while x:
   t=x&-x;s=t.bit_length()-1;x^=t;r,f=s>>3,s&7
   for dr,dj in ds(k,bl):
    nr,nf=r+dr,f+dj
    if 0<=nr<8 and 0<=nf<8:
     e=nr*8+nf
     if not oc>>e&1:out.append(((s,e),0,not k and(nr==7 if bl else nr==0)))
 return out
def ap(P,mv,bl):
 p,ca,cr=mv;s,e=p[0],p[-1];L=list(P);w=0 if bl else 2;o=2 if bl else 0
 k=(P[w+1]>>s)&1;L[w]&=~(1<<s);L[w+1]&=~(1<<s)
 if cr or k:L[w+1]|=1<<e
 else:L[w]|=1<<e
 L[o]&=~ca;L[o+1]&=~ca
 return tuple(L)
def ev(P):
 a,b,c,d=P;m=100*(pc(a)-pc(c))+175*(pc(b)-pc(d));s=m
 for x,k,g in((a,0,1),(c,0,-1),(b,1,1),(d,1,-1)):
  while x:
   t=x&-x;q=t.bit_length()-1;x^=t
   if g<0:q^=56
   r=q>>3;f=q&7
   s+=g*(T[r]+(f in(3,4)))if k==0 else g*(3-max(abs(f-3.5),abs(r-3.5)))
 s+=5*(pc(a&85)-pc(c>>56&170))
 n=pc(a|b|c|d)
 if n<=8:s+=m*(8-n)//6
 return s
def sr(P,bl,dep,al,be,pl,nc):
 N[0]+=1
 if N[0]>G:raise A
 if nc>=40:return 0
 a,b,c,d=P
 k=(a,b,c,d,bl,nc)
 e=TT.get(k);tm=e[3]if e else None
 if e and e[0]>=dep:
  if e[1]==0:return e[2]
  if e[1]==1:al=max(al,e[2])
  else:be=min(be,e[2])
  if al>=be:return e[2]
 mv=gn(P,bl)
 if not mv:return-(M-pl)
 if dep<=0:
  sp=ev(P)if bl else-ev(P)
  if sp>=be:return be
  al=max(al,sp);mv=[m for m in mv if m[1]]
  if not mv:return al
 mv.sort(key=lambda m:HI[m[0][0]*64+m[0][-1]]+(1<<30 if tm and m[0]==tm[0] else 0)+(1<<16 if m[0][0]*64+m[0][-1] in KI[pl] else 0)+((1<<20)+1000*pc(m[1])+(500 if m[2] else 0)if m[1] else 0),reverse=True)
 bs=-M*10;bm=None;oa=al
 for m in mv:
  s=-sr(ap(P,m,bl),not bl,dep-1,-be,-al,pl+1,0 if m[1] else nc+1)
  if s>bs:bs=s;bm=m
  al=max(al,bs)
  if al>=be:
   if not m[1]:
    f=m[0][0]*64+m[0][-1];KI[pl][:]=f,KI[pl][0];HI[f]+=dep**2
   break
 if dep>0:TT[k]=(dep,0 if oa<bs<be else(1 if bs>=be else 2),bs,bm)
 return bs
def bm(P,bl,nc):
 mv=gn(P,bl)
 if len(mv)==1:return mv[0]
 bs=mv[0]
 for dep in range(1,12):
  N[0]=0
  try:
   sc=[(sr(ap(P,m,bl),not bl,dep-1,-M,M,1,0 if m[1] else nc+1),i,m)for i,m in enumerate(mv)]
   sc.sort();bs=sc[0][2];mv=[x[2]for x in sc]
  except A:break
 return bs
u=os.environ['MAKEFUN_ENV_URL'];h=u[7:].split('/')[0].split(':');cn=[None]
def pt(p,b):
 try:
  if cn[0] is None:cn[0]=C.HTTPConnection(h[0],int(h[1]),timeout=9)
  cn[0].request('POST',p,json.dumps(b),{'Content-Type':'application/json'})
  r=cn[0].getresponse();return json.loads(r.read())
 except Exception:cn[0]=None;return {}
while 1:
 g=pt('/game',{})
 if g.get('status')=='done':break
 if not g:continue
 while g.get('status')=='your_move':
  lg=g.get('legal_moves')or[]
  if not lg:break
  try:
   a,b,c,d,bl,nc=ps(g['position']);mv=bm((a,b,c,d),bl,nc)
   s=''.join(chr(q%8+97)+str(q//8+1)for q in mv[0])
   if s not in lg:s=lg[0]
  except Exception:s=lg[0]
  gm=g['game']
  g=pt('/move',{'game':gm,'move':s})
  if not g or 'status' not in g:
   g=pt('/move',{'game':gm,'move':lg[0]})
   if not g or 'status' not in g:break
