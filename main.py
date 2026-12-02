import http.client as c,json,os
M=100000;G=4500
P=[0,0,1,3,5,7,11,0]
Q=[P[s>>3]+(s&7 in(3,4))for s in range(64)]
R=[3-max(abs(s%8-3.5),abs(s//8-3.5))for s in range(64)]
D=(((-1,1),(-1,-1)),((1,1),(1,-1)))
T={};L=[[0,0]for _ in range(128)]
H=[0]*4096;N=[0]
B=int.bit_count
class X(Exception):pass
def Y(p):
 f,s,n=p.split();g=[0]*5
 for i,h in enumerate(f):
  r=i//4;g['bBwW.'.index(h)]|=1<<(r*8+(i%4)*2+(r&1))
 return*g[:4],s=='b',int(n)
def W(b,t,x):
 s=0
 while b:
  u=b&-b;s+=t[u.bit_length()-1^x];b^=u
 return s
def C(a,b,d,e,k):
 j,w=[(d,e),(a,b)][k];z=7*k;o=[]
 def f(U,s,g,p,t):
  q=U[0]|U[1]|U[2]|U[3];u=U[2]|U[3]if k else U[0]|U[1];r,h=s>>3,s&7
  y=D[1]+D[0]if g else D[k];w=False
  for A,B in y:
   i,j=r+A,h+B;x,l=r+2*A,h+2*B
   if 0<=x<8 and 0<=l<8:
    m=i*8+j
    if u>>m&1>q>>(x*8+l)&1:
     n=x*8+l;w=True;Z=U[:]
     Z[2*k]&=~(1<<m);Z[2*k+1]&=~(1<<m)
     i=3-2*k if g else 2-2*k;Z[i]=Z[i]&~(1<<s)|1<<n
     if not g and n>>3==z:o.append(((*p,n),t|1<<m,1))
     else:p.append(n);f(Z,n,g,p,t|1<<m);p.pop()
  if not w and 1<len(p):o.append(((*p,),t,0))
 y=j|w
 while y:
  s=(y&-y).bit_length()-1;y&=y-1
  f([a,b,d,e],s,w>>s&1,[s],0)
 return o
def V(a,b,d,e,k):
 o=C(a,b,d,e,k)
 if o:o.sort(key=lambda m:(-B(m[1]),-m[2]));return o
 j,w=[(d,e),(a,b)][k];q=a|b|d|e;z=7*k;o=[]
 y=j|w
 while y:
  s=(y&-y).bit_length()-1;y&=y-1;g=w>>s&1
  r,h=s>>3,s&7;A=D[1]+D[0]if g else D[k]
  for J,K in A:
   i,l=r+J,h+K
   if 0<=i<8 and 0<=l<8:
    n=i*8+l
    if q>>n&1<1:o.append(((s,n),0,i==z and not g))
 return o
def J(a,b,d,e,k,z,f,g,h,l,n):
 p,t,u=z;s,q=p[0],p[-1];B=[a,b,d,e]
 j=3-2*k;i=j if B[j]>>s&1 else j-1
 B[i]&=~(1<<s);B[j if u else i]|=1<<q;B[2*k]&=~t;B[2*k+1]&=~t
 return -S(*B,not k,f-1,-h,-g,l+1,0 if z[1]else n+1)
def E(a,b,d,e):
 i,j,k,l=B(a),B(b),B(d),B(e)
 m=100*(i-k)+175*(j-l)
 s=m+W(a,Q,0)-W(d,Q,56)+W(b,R,0)-W(e,R,56)+5*B(a&85)-5*B(d>>56&170)
 if i+j+k+l<=8:s+=m*(8-i-j-k-l)//6
 return s
def O(m,t,y):
 p,u,v=m;s=H[p[0]<<6|p[-1]]+((p==t)<<30)
 return s+((1<<20)+1000*B(u)+500*v if u else(p in L[y])<<16)
def S(a,b,d,e,k,f,g,h,l,n):
 N[0]+=1
 if N[0]>G:raise X
 if n>=40:return 0
 m=V(a,b,d,e,k)
 if not m:return -(M-l)
 if f<=0:
  v=E(a,b,d,e)
  if not k:v=-v
  if v>=h:return h
  g=max(g,v)
  o=m if m[0][1]else[]
  if not o:return v
  o.sort(key=lambda z:-O(z,0,l))
  for z in o:
   v=J(a,b,d,e,k,z,f,g,h,l,n)
   g=max(g,v)
   if g>=h:return h
  return g
 y=T.get(K:=(a,b,d,e,k,n));t=None
 if y and y[0]>=f:
  _,w,v,t=y
  if w==0:return v
  if w==1:g=max(g,v)
  else:h=min(h,v)
  if g>=h:return v
 m.sort(key=lambda z:-O(z,t,l))
 u=None;w=-M-1;c=g
 for z in m:
  v=J(a,b,d,e,k,z,f,g,h,l,n)
  if v>w:w=v;u=z
  g=max(g,v)
  if g>=h:
   if not z[1]:
    x=L[l]
    if x[0]!=z[0]:x[1]=x[0];x[0]=z[0]
    H[z[0][0]<<6|z[0][-1]]+=f*f
   break
 T[K]=(f,2*(w<=c)+(w>=h),w,u and u[0])
 return w
def F(a,b,d,e,k,n):
 m=V(a,b,d,e,k)
 if len(m)==1:return m[0]
 u=m[0]
 for f in range(1,12):
  N[0]=0
  try:
   y=T.get((a,b,d,e,k,n));t=y and y[3]
   o=sorted(m,key=lambda z:-O(z,t,0))
   v=g=-M-1;w=None
   for z in o:
    s=J(a,b,d,e,k,z,f,g,M+1,0,n)
    if s>v:v=s;w=z
    g=max(g,s)
   u=w;o.remove(w);m=[w]+o
  except X:break
 return u
def main():
 h,p=os.environ['MAKEFUN_ENV_URL'][7:].split(':');Z=lambda:c.HTTPConnection(h,p,timeout=9)
 o=Z()
 def q(u,v):
  o.request('POST',u,json.dumps(v))
  r=o.getresponse();return r.status,json.load(r)
 while True:
  try:_,g=q('/game',{})
  except:o=Z();_,g=q('/game',{})
  if g['status']=='done':break
  while g['status']=='your_move':
   l=g['legal_moves']
   try:
    a,b,d,e,k,n=Y(g['position']);m=F(a,b,d,e,k,n)
    v=''.join(chr((s&7)+97)+str(s//8+1)for s in m[0])
    if v not in l:v=l[0]
   except:v=l[0]
   d={'game':g['game'],'move':v}
   try:t,g=q('/move',d)
   except:o=Z();t,g=q('/move',d)
   if t>=400:d['move']=l[0];t,g=q('/move',d)
if __name__=='__main__':main()
