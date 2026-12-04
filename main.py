import json,os,urllib.request as U;F=(1<<32)-1;EV=252645135;OD=F^EV;bc=int.bit_count;NW=lambda x:(((x&EV&~286331153)<<3)|((x&OD)<<4))&F;NE=lambda x:(((x&EV)<<4)|((x&OD&~2290649224)<<5))&F;SW=lambda x:((x&EV&~286331153)>>5)|((x&OD)>>4);SE=lambda x:((x&EV)>>4)|((x&OD&~2290649224)>>3);SH=(NW,NE,SW,SE);JD=(7,9,-9,-7);JM=(3,4,-5,-4);EG=(0,3,0,3)
def ev(b,w,k,t):bm,wm=b&~k,w&~k;s=100*(bc(bm)-bc(wm))+200*(bc(b&k)-bc(w&k));s+=6*(bc(bm&0xFFF0000)-bc(wm&65520))+14*(bc(bm&0xF000000)-bc(wm&240));s+=4*(bc(bm&15)-bc(wm>>28))+5*(bc(b&417792)-bc(w&417792));return s*(2*t-1)
def grp(me,k,t):return(me&~k,(2-2*t,3-2*t)),(me&k,range(4))
def gc(me,op,k,t):
 e=F&~(me|op);cb=0
 for pc,ds in grp(me,k,t):
  for d in ds:m=SH[d](pc)&op&SH[d^3](e);cb|=SH[d^3](m)&pc
 if not cb:return[]
 oc=me|op;mv=[];md=(2-2*t,3-2*t);cr=7*t
 while cb:
  l=cb&-cb;fr=l.bit_length()-1;cb^=l;ds=range(4)if k&l else md;st=[(fr,op,0,(fr,))]
  while st:
   sq,ol,cap,pa=st.pop();bl=(oc&~cap)&~l;ex=0
   for d in ds:
    if sq&3==EG[d]:continue
    la=sq+JD[d]
    if la>>5:continue
    mb=1<<(sq+JM[d]+(sq>>2&1))
    if not ol&mb or bl>>la&1:continue
    ex=1;nc=cap|mb;np=pa+(la,)
    if not k&l and la>>2==cr:mv.append((fr,la,nc,np))
    else:st.append((la,ol&~mb,nc,np))
   if cap and not ex:mv.append((fr,sq,cap,pa))
 return mv
def gq(me,op,k,t):
 e=F&~(me|op);mv=[]
 for pc,ds in grp(me,k,t):
  for d in ds:
   tg=SH[d](pc)&e;iv=SH[d^3]
   while tg:
    l=tg&-tg;to=l.bit_length()-1;tg^=l;fr=(iv(l)&pc).bit_length()-1;mv.append((fr,to,0,(fr,to)))
 return mv
def gm(b,w,k,t):me,op=(b,w)if t else(w,b);return gc(me,op,k,t)or gq(me,op,k,t)
def ap(b,w,k,t,m):
 fr,to,cap,pa=m;fb=1<<fr;tb=1<<to;k&=~cap
 if t:b=b&~fb|tb;w&=~cap
 else:w=w&~fb|tb;b&=~cap
 if k&fb:k=k&~fb|tb
 elif to>>2==7*t:k|=tb
 return b,w,k
M=10**5;I=999999;TT={};HI=[0]*1024;ND=0;NL=20e3
def od(mv,tm):return sorted(mv,key=lambda m:-(1<<30 if m==tm else(1<<28)+bc(m[2])if m[2]else HI[m[0]<<5|m[1]]))
def qs(b,w,k,t,al,be,pl,nc):
 global ND;ND+=1
 if ND>NL:raise EOFError
 if nc>=40:return 0
 me,op=(b,w)if t else(w,b);caps=gc(me,op,k,t);best=-I
 if not caps:st=ev(b,w,k,t);return be if st>=be else max(al,st)
 for m in od(caps,0):
  nb,nw,nk=ap(b,w,k,t,m);sc=-qs(nb,nw,nk,not t,-be,-al,pl+1,0)
  if sc>best:best=sc
  if sc>al:
   al=sc
   if al>=be:break
 return best
def se(b,w,k,t,dep,al,be,pl,nc):
 global ND;ND+=1
 if ND>NL:raise EOFError
 if nc>=40:return 0
 if dep<=0:return qs(b,w,k,t,al,be,pl,nc)
 key=(b,w,k,t);en=TT.get(key);tm=0
 if en:
  tm=en[2]
  if en[0]>=dep and pl:return en[1]
 mv=gm(b,w,k,t)
 if not mv:return-M+pl
 a0=al;best=-I;bm=mv[0]
 for i,m in enumerate(od(mv,tm)):
  nb,nw,nk=ap(b,w,k,t,m);n2=0 if m[2]else nc+1;rd=dep>=3 and i>=3 and not m[2];sc=-se(nb,nw,nk,not t,dep-1-rd,-be,-al,pl+1,n2)
  if rd and sc>al:sc=-se(nb,nw,nk,not t,dep-1,-be,-al,pl+1,n2)
  if sc>best:best,bm=sc,m
  if sc>al:
   al=sc
   if al>=be:HI[m[0]<<5|m[1]]+=dep*dep*(not m[2]);break
 TT[key]=(dep if a0<best<be else-dep,best,bm);return best
def ch(b,w,k,t,nc):
 global ND,NL;NL=20e3 if bc(b|w)>6 else 12e3;mv=gm(b,w,k,t)
 if len(mv)<2:return mv[0]
 if len(TT)>6e5:TT.clear()
 ND=0;bm=mv[0];dep=1
 while dep<40:
  try:
   al=-I;cm,cs=bm,-I
   for m in od(mv,bm*(dep>1)):
    nb,nw,nk=ap(b,w,k,t,m);sc=-se(nb,nw,nk,not t,dep-1,-I,-al,1,0 if m[2]else nc+1)
    if sc>cs:cs,cm=sc,m
    al=max(al,sc)
   bm=cm;dep+=1
  except EOFError:break
 return bm
def pa(p):a=p.split();s=a[0][::-1];b=int(s.translate(str.maketrans('bBwW.','11000')),2);w=int(s.translate(str.maketrans('bBwW.','00110')),2);k=int(s.translate(str.maketrans('bBwW.','01010')),2);return b,w,k,a[1]=='b',int(a[2])
def po(p,body):return json.load(U.urlopen(U.Request(URL+p,data=json.dumps(body).encode())))
URL=os.getenv('MAKEFUN_ENV_URL','')
def main():
 g=po('/game',{})
 while g['status']!='done':
  if g['status']=='your_move':
   legal=g['legal_moves']
   try:
    m=ch(*pa(g['position']));s=''.join(chr(97+2*(x&3)+(x//4&1))+str(x//4+1)for x in m[3])
    if s not in legal:s=legal[0]
   except Exception:s=legal[0]
   g=po('/move',{'game':g['game'],'move':s})
  else:g=po('/game',{})
main()
