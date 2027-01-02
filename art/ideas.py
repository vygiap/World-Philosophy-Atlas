"""Cảnh riêng cho từng tư tưởng. Cách dùng: python ideas.py RỘNG CAO SỐ_MẪU tên_triết_gia ..."""
import random
from industry import *
_p=person
def person(loc,rot=0,s=1,coat='#1c1a1c',hat=True,cane=True):
    e=_p(loc,rot,s,coat,hat,cane);sk=mat('da2','#d8a583',.6);sh=mat('somi','#efe6d6',.8)
    for o in [obj('mat2',lathe('mat2',sphere(.113,18,1.22),sk,28),(0,.045,1.712)),obj('mui',lathe('mui',sphere(.022,10,1.4),sk,12),(0,.158,1.705)),box(.13,.05,.2,sh,(0,.155,1.43),(rad(14),0,0),.02)]+[obj('mt',lathe('mt',sphere(.013,8),mat('mat','#1b1512',.4),10),(q*.042,.149,1.735)) for q in(-1,1)]: o.parent=e
    return e
def nietzsche():
    G=stone('lat','#8f8274','#5e554c',.8,.9,.6,.05);box(160,160,.4,G,(0,40,-.2),bev=0)
    wl=[stone('w%d'%i,a,b,.4,.95,.3,.04) for i,(a,b) in enumerate([('#d9b48c','#b88f68'),('#c98f78','#a06a56'),('#d8cdb4','#b3a688'),('#9fa79a','#7c857a')])];rf=mat('ngoi','#7a3d2c',.9);w_=mat('cua','#2b2a30',.3)
    r=random.Random(4) if 'random' in globals() else __import__('random').Random(4)
    for s in(-1,1):
        for i in range(6):
            h=r.uniform(7,10);x=s*(12.5+i*.25);y=6+i*8.2;hip(x,y,0,7.6,8,h,wl[(i+(s>0))%4],rf,rad(90))
            for a in range(3):
                for b in range(2): box(.12,1.0,1.5,w_,(x-s*4.02,y-2.5+a*2.5,2.8+b*3),bev=0)
    S=stone('nt','#b9a78e','#8d7c66',.5,.95,.5,.08);sl=mat('mai','#3d4450',.8);X,Y=1.5,60;box(13,20,14,S,(X,Y+10,7),bev=0)
    obj('m',mesh('m',[(X-7,Y,14),(X+7,Y,14),(X+7,Y+20,14),(X-7,Y+20,14),(X,Y,22),(X,Y+20,22)],[(0,1,4),(2,3,5),(1,2,5,4),(3,0,4,5)],sl));box(6.4,6.4,24,S,(X,Y-1,12),bev=.05);obj('th',lathe('th',[(5,0),(.01,17)],sl,4,smooth=False),(X,Y-1,24),(0,0,math.pi/4))
    box(2.6,.3,5,w_,(X,Y-4.25,2.5),bev=0);[box(1.2,.3,3.6,w_,(X+q*1.3,Y-4.25,18.5),bev=0) for q in(-1,1)];box(.18,.18,2.6,mat('tg','#e0b050',.3,1),(X,Y-1,42));box(1.3,.18,.18,mat('tg','#e0b050',.3,1),(X,Y-1,42.4))
    go=mat('go','#6b4a30',.8)
    for x,y,c in [(-6.6,10,'#b23a2a'),(-6.9,16,'#d9a441'),(-6.4,22.5,'#3f6a72'),(7.2,15,'#d8cfb8'),(7.0,21.5,'#b23a2a'),(7.1,28,'#3f6a72')]:
        [box(.1,.1,2.5,go,(x+a*1.5,y+b*1.1,1.25)) for a in(-1,1) for b in(-1,1)];box(3,2,.9,go,(x,y,.5));
        for k in range(6): obj('bt',mesh('bt',[(x-1.8+k*.6,y-1.6,2.3),(x-1.2+k*.6,y-1.6,2.3),(x-1.2+k*.6,y+1.3,3.1),(x-1.8+k*.6,y+1.3,3.1)],[(0,1,2,3)],mat('v'+c,c,.9) if k%2 else mat('vt','#efe4cc',.9)))
        for k in range(26): q=r.choice(['#c8481f','#d9962b','#7d9a3a','#a32f2a']);obj('qu',lathe('qu',sphere(.15,8),mat('q'+q,q,.6),12),(x+r.uniform(-1.3,1.3),y+r.uniform(-.8,.8),1.04+r.uniform(0,.12)))
    cs=['#3a3440','#54392c','#2f4048','#6a2f2a','#4b4a3a','#2a2a30']
    for x,y,a in [(-2.6,12.5,20),(-1.4,13.6,5),(-3.6,14.6,30),(.9,14.2,-8),(2.2,13.2,-20),(3.7,14.7,-35),(-.2,16.2,0),(5,17.5,-40),(-4.9,18.5,50),(1.9,18,-5),(-2,20,10),(4,24,160),(-3,28,190),(0,33,180),(2.6,38,170)]: person((x,y,0),rad(a+180),r.uniform(1.0,1.12),r.choice(cs),r.random()<.75,r.random()<.3)
    px,py=.5,7.6;e=person((px,py,0),rad(-4),1.18,'#2a2422',False,False);c=mat('ao2','#2a2422',.9)
    tube([(px+.33,py+.02,1.66),(px+.58,py-.05,2.0),(px+.66,py-.08,2.42)],.085,c);lx,ly,lz=px+.66,py-.08,2.28
    br=mat('dong','#8a6230',.35,1);fl=emis('lua','#ffb648',38);box(.24,.24,.04,br,(lx,ly,lz-.42));obj('n',lathe('n',[(.18,0),(.03,.14)],br,4,smooth=False),(lx,ly,lz),(0,0,math.pi/4));[box(.02,.02,.4,br,(lx+a*.11,ly+b*.11,lz-.2),bev=0) for a in(-1,1) for b in(-1,1)];obj('f',lathe('f',sphere(.06,12,1.7),fl,16),(lx,ly,lz-.24));light('POINT',(lx,ly-.2,lz-.24),(0,0,0),260,'#ffb050',.15)
    dk=mat('nut','#0a0809',1)
    def crack(pts,wf,pl,seed):
        V=[];F=[];q=__import__('random').Random(seed);P=[]
        for a,b in zip(pts,pts[1:]):
            n=max(3,int(math.dist(a,b)/.45))
            for i in range(n): t=i/n;P.append((a[0]+(b[0]-a[0])*t+q.uniform(-.07,.07)*pl[1],a[1]+(b[1]-a[1])*t))
        for i,(a,b) in enumerate(P):
            w=wf(i/len(P))*q.uniform(.72,1.15)
            for k in(-1,1): V.append((a+k*w,b,.012) if pl[0]=='g' else (a+k*w,Y-4.235,b))
        for i in range(len(P)-1): F.append((2*i,2*i+1,2*i+3,2*i+2))
        obj('nut',mesh('nut',V,F,dk))
    crack([(1.6,55.5),(.2,40),(1.8,30),(-.6,22),(1.0,15),(-.9,9.5),(-1.6,5),(-3.4,1)],lambda t:.55*(1-t)+.13,('g',1),2)
    crack([(-.6,11.5),(-3.2,10.2),(-5.2,10.8)],lambda t:.09*(1-t)+.02,('g',1),3);crack([(.9,16),(3.4,14.2),(5.6,13.9)],lambda t:.09*(1-t)+.02,('g',1),5)
    crack([(1.5,5),(.6,9),(2.3,13),(1.3,17.5),(2.2,22.5)],lambda t:.26*(1-t)+.04,('w',1),4)
    sky(30,-52,.2,1,1.2,clouds=(2.6,2.2,0),cover=.5,ctint='#fff0dc',cst=1.3);sun(40,-52,9,'#ffdcae',.6);haze('#e6d2b4',340,('haze1','lua'));cam((-2.3,-.9,1.7),(1.1,13,4.0),24)
def R(s): return random.Random(s)
def slab(pts,h,m,z,name='s'):
    n=len(pts);V=[(x,y,z) for x,y in pts]+[(x,y,z-h) for x,y in pts];F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)];return obj(name,mesh(name,V,F,m))
def stairs():
    A=stone('sang','#e6cfa4','#c4a878',.5,.8,.4,.03);B=stone('toi','#3b3f4c','#262a35',.5,.8,.4,.03);W=stone('tuong','#b9a48c','#8d7a68',.35,.95,.5,.06);rl=mat('ray','#caa04a',.3,1)
    N=34;rise=.27;r0,r1=1.15,3.5
    for k,m in((0,A),(1,B)):
        for i in range(-10,92):
            if k==0 and i in(23,24,25,26): continue
            a0=math.pi*k+i/N*2*math.pi;a1=a0+2*math.pi/N*1.06;P=[(r0*math.cos(a0),r0*math.sin(a0)),(r1*math.cos(a0),r1*math.sin(a0)),(r1*math.cos(a1),r1*math.sin(a1)),(r0*math.cos(a1),r0*math.sin(a1))];slab(P,.42,m,i*rise)
            if i%2==0: box(.05,.05,1.0,rl,(r1*.97*math.cos(a0),r1*.97*math.sin(a0),i*rise+.5),bev=0)
        tube([(r1*.97*math.cos(math.pi*k+i/N*2*math.pi),r1*.97*math.sin(math.pi*k+i/N*2*math.pi),i*rise+1.0) for i in range(-10,92) if not(k==0 and i>22)][:200],.045,rl)
        if k==0: tube([(r1*.97*math.cos(i/N*2*math.pi),r1*.97*math.sin(i/N*2*math.pi),i*rise+1.0) for i in range(27,92)],.045,rl)
    obj('tru',lathe('tru',[(.55,-6),(.55,40)],W,48))
    obj('th',lathe('th',[(9.5,-6),(9.5,26)],W,64))
def hegel():
    stairs()
    def on(k,i,c,d=1): a=math.pi*k+i/34*2*math.pi;r=2.5;return person((r*math.cos(a),r*math.sin(a),i*.27),a+(0 if d>0 else math.pi),1.05,c,True,False)
    on(0,20,'#8a3a22');on(1,7,'#1b1c24');on(1,40,'#1b1c24');on(0,31,'#8a3a22')
    light('AREA',(0,0,27),(0,0,0),9000,'#ffe2b0',9);light('AREA',(-5,-7,6),(0,0,4),900,'#ffd2a0',4);light('POINT',(6,-5,0),(0,0,0),500,'#8fa8e0',2)
    flat('#f0dcc0',.55);cam((0,-9.3,5.4),(0,0,7.4),19)
def schopenhauer():
    G=mat('co','#7f9a4f',1);D=stone('dat','#4a3226','#20140f',.5,.95,.9,.25);hf=lambda x,y:.35*(fbm(x/6+2,y/6,4)-.5)
    grid('co',-26,26,0,60,200,200,hf,G)
    nx,nz=300,140;V=[];F=[]
    for j in range(nz):
        for i in range(nx):
            x=-26+52*i/(nx-1);z=-j*.11;V.append((x,float(.7*(fbm(np.array(x/2.3),np.array(z/2.3),5,True)-.5)*min(1,j/4)),float(hf(np.array(x),np.array(0.)))+z))
    for j in range(nz-1):
        for i in range(nx-1): k=j*nx+i;F.append((k,k+1,k+nx+1,k+nx))
    obj('mc',mesh('mc',V,F,D,False))
    gl=[emis('y%d'%i,c,s) for i,(c,s) in enumerate([('#f0410c',1.5),('#ff7a18',1.7),('#c41f0a',1.3)])];r=R(7)
    def root(x,z,dx,L,w,g,dep=0):
        P=[(x,-.35,z)];a=-math.pi/2+dx
        for i in range(int(L/.3)): a+=r.uniform(-.34,.34)-.10*(a+math.pi/2);x+=.3*math.cos(a);z+=.3*math.sin(a);P.append((x,-.35-.1*math.sin(i*.6),z))
        n=len(P)
        for a_ in range(0,n-3,4): tube(P[a_:a_+5+1],max(.012,w*(1-a_/n*.75)),gl[g])
        if dep<3:
            for _ in range(3): q=P[r.randrange(n//5,n-2)];root(q[0],q[2],r.uniform(-1.0,1.0),L*.55,w*.55,r.randrange(3),dep+1)
    for x,w in((-6.5,.15),(-1.6,.12),(3.2,.20),(8.6,.13)):
        for d in(-.7,0,.7): root(x+d*.3,-.02,d,7.5,w,r.randrange(3))
    V=[(x,-.45,-8.6+.9*math.sin(x*.5)+.5*math.sin(x*1.3)) for x in np.linspace(-27,27,120)]
    for k in range(9): tube([(x,-.4-.03*k,z-.32*k+.25*math.sin(x*.8+k)) for x,_,z in V],.09+.035*k,gl[k%3])
    person((-1.6,1.1,0),rad(168),1.25,'#232027',False,True)
    for x,y,s in((3.2,2.2,1),): 
        tr=mat('than','#5a3b26',.9);tube([(x,y,-.1),(x+.1,y,1.2),(x-.1,y,2.4)],.24,tr);[tube([(x-.1,y,2.2),(x-.1+a,y+b,3.5+c)],.11,tr) for a,b,c in((-1,.2,0),(1,-.1,.1),(.1,.4,.5))]
        pts=[];
        for cx,cy,cz,rr in((x-1,y,3.9,1.1),(x+1,y,4.1,1.15),(x,y+.3,4.9,1.25),(x,y-.5,4.0,1.0)):
            for _ in range(2600): u=np.random.normal(size=3);u/=np.linalg.norm(u);pts.append((cx+u[0]*rr*r.uniform(.8,1),cy+u[1]*rr*r.uniform(.8,1),cz+u[2]*rr*.85*r.uniform(.8,1)))
        obj('la',leaves('la',np.array(pts),.16,mat('la','#6f8a35',.8)))
    hip(-7,5,0,5,4,3.2,stone('tu','#e3cfac','#c0a880',.5,.95,.3,.03),mat('ng','#8b3c28',.9));[box(.8,.1,1,mat('cs','#39424e',.3),(-7+q*1.3,2.96,1.7),bev=0) for q in(-1,1)];box(.9,.1,1.9,mat('cd','#4a2d1d',.7),(-7,2.96,.95),bev=0)
    st=mat('da','#8d8a84',.9);obj('da',lathe('da',sphere(1.25,16,.7),st,24),(8.6,1.8,.35),(0,.2,0));obj('da',lathe('da',sphere(.6,14,.7),st,24),(10.1,1.2,.2))
    for s,(cx,cy,w,h) in enumerate([(-16,48,14,8),(6,52,18,11),(24,50,12,7)]): grid('doi',cx-w*1.6,cx+w*1.6,cy-9,cy+9,90,40,lambda x,y:-.5+h*np.exp(-((x-cx)/w)**2*2-((y-cy)/8)**2*2),mat('doi','#8fa08a',1))
    sky(16,-50,.35,1,1.4,clouds=(2.6,2.4,0),cover=.5,ctint='#ffdcb4',cst=1.3);sun(24,-50,4,'#ffd9a8',1);light('AREA',(0,-9,-4),(0,0,-4),420,'#ffa070',12);haze('#e0cdb4',170,('haze1','y0','y1','y2'));cam((.9,-17.5,1.3),(.9,2,-1.75),25)
def mill():
    P=stone('san','#a39a8a','#827a6c',.5,.95,.35,.03);box(400,400,.4,P,(0,20,-.2),bev=0);r=R(3);ring=mat('phan','#fbf3dc',.9)
    C=[(-.3,8.2,2.3),(-7.2,13.5,2.1),(6.6,13.8,2.2),(1.2,20,2.3),(-9.5,23.5,2.1),(11.5,23,2.1)];col=['#e8a93a','#c8553a','#4f8f8a','#8a6fb0','#7d9a3a','#d77f94']
    for (x,y,q),c in zip(C,col): obj('dia',lathe('dia',[(.01,.02),(q,.02),(q,.0)],mat('d'+c,c,.9),72),(x,y,0));obj('v',lathe('v',[(q,.0),(q,.05),(q+.12,.05),(q+.12,0)],ring,72),(x,y,0))
    gr=['#3c3e46','#44464e','#34363d','#4b4c52'];n=0
    while n<190:
        x,y=r.uniform(-24,24),r.uniform(4.6,46)
        if any(math.hypot(x-a,y-b)<q+.75 for a,b,q in C) or abs(x+.3)<1.5 and y<7: continue
        a,b,q=min(C,key=lambda c:math.hypot(x-c[0],y-c[1]));person((x,y,0),math.atan2(b-y,a-x)-math.pi/2,r.uniform(1,1.1),r.choice(gr),True,False);n+=1
    br=mat('dg','#a8782c',.35,1);wd=mat('go','#7a4f2e',.8)
    x,y,_=C[0];person((x,y,.05),rad(150),1.15,'#8c2f1e',False,False);p=[(x+.42,y-.05,1.35),(x+1.1,y+.3,3.2),(x+2.0,y+.8,5.2)];tube(p,.012,ring);e=obj('dieu',mesh('dieu',[(0,0,1.1),(.7,0,0),(0,0,-1.2),(-.7,0,0)],[(0,1,3),(1,2,3)],mat('dr','#d8331f',.8)),(x+2.0,y+.8,5.9),(.35,.3,.35));tube([(x+2,y+.8,4.8),(x+2.5,y+.8,4.1),(x+2.1,y+.9,3.6),(x+2.6,y+.9,3.0)],.035,mat('du','#f0b93a',.8))
    x,y,_=C[1];person((x-.5,y+.2,.05),rad(200),1.12,'#e8b23a',False,False);[tube([(x+.7,y-.3,1.35),(x+.7+a,y-.3+b,.05)],.04,wd) for a,b in((-.5,-.3),(.5,-.3),(0,.55))];tube([(x+.2,y-.3,1.15),(x+1.5,y-.3,1.95)],.11,br)
    x,y,_=C[2];person((x-.4,y,.05),rad(170),1.12,'#d9633a',False,False);box(1.1,.7,.08,wd,(x+.8,y,.95));[box(.07,.07,.95,wd,(x+.8+a*.45,y+b*.28,.47)) for a in(-1,1) for b in(-1,1)];obj('sq',lathe('sq',sphere(.34,20),mat('qc','#2f74a8',.4),32),(x+.8,y,1.36))
    x,y,_=C[3];tr=mat('than','#5a3b26',.9);tube([(x+.6,y,0),(x+.6,y,1.9)],.1,tr);pts=np.array([(x+.6+a*1.0,y+b*1.0,2.6+c*.95) for a,b,c in np.random.normal(size=(2600,3))*.45]);obj('la',leaves('la',pts,.17,mat('la','#6d9140',.8)));person((x-.8,y-.2,.05),rad(185),1.12,'#e8c65a',False,False)
    for i in(4,5): x,y,_=C[i];person((x,y,.05),rad(180+20*(i-4)),1.12,'#3f6fb0',False,False);box(.9,.5,.6,wd,(x+.9,y,.3))
    sky(28,-60,.28,1,1.3,cover=.5);sun(34,-62,5.5,'#ffdfb0',1);haze('#cfc4b2',260,('haze1',));cam((-1.6,-3.0,8.8),(.3,11.0,.3),27)
def kierkegaard():
    K=stone('vach','#6a6068','#3a343e',.25,.95,.9,.35);r=R(5)
    def isle(x,y,z,a,b,s):
        n=90;V=[];F=[];L=26
        for j in range(L):
            t=j/(L-1);zz=z-t**1.1*26
            for i in range(n): q=2*math.pi*i/n;k=(1+.16*(float(fbm(np.array(math.cos(q)*2+s),np.array(math.sin(q)*2+t*2.2),5))-.5)*3)*(1-.35*t+.1*min(1,t*9));V.append((x+a*k*math.cos(q),y+b*k*math.sin(q),zz))
        for j in range(L-1):
            for i in range(n): p=j*n+i;u=j*n+(i+1)%n;F.append((p,p+n,u+n,u))
        F.append(tuple(range(n)));obj('dao',mesh('dao',V,F,K))
    isle(-8.2,10,0,3.6,3.2,1);isle(.2,12.5,1.3,3.1,3.0,4);isle(9.0,16,3.6,2.5,2.5,8)
    em=[emis('e%d'%i,c,16) for i,c in enumerate(['#ff9a3a','#ff5a4a','#ffd25a','#58c0b8'])];wd=mat('go','#6b4128',.8);rd=mat('do','#b5322a',.8)
    for q in(-1,1): tube([(-8.2+q*2.5,10.8,0),(-8.2+q*2.5,10.8,3.3)],.05,wd)
    for i in range(13): x=-10.7+5*i/12;z=3.3-.85*math.sin(math.pi*i/12);obj('dl',lathe('dl',sphere(.15,12),em[i%4],16),(x,10.8,z-.14))
    tube([(-10.7+5*i/24,10.8,3.3-.85*math.sin(math.pi*i/24)) for i in range(25)],.014,wd)
    obj('ban',lathe('ban',[(.01,.8),(.95,.8),(.97,.5),(1.05,.05)],rd,48),(-8.2,9.4,0));[obj('ly',lathe('ly',[(.1,0),(.02,.03),(.02,.16),(.09,.3)],mat('tt','#e8c070',.15,1),16),(-8.2+.5*math.cos(t),9.4+.5*math.sin(t),.8)) for t in(0,1.6,3.1,4.6)]
    for x,y,a,c in((-9.9,9.7,-70,'#8a2a4a'),(-6.7,10.1,80,'#2f6a72'),(-8.8,11.5,180,'#b8782a')): person((x,y,0),rad(a),1.1,c,False,False)
    hip(.1,13.6,1.3,2.7,2.3,2.1,stone('tu','#d8c6a8','#b09c7c',.6,.95,.3,.03),mat('ng','#6b2f26',.9));lt=emis('sg','#ffc878',9);[box(.42,.06,.55,lt,(.1+q*.85,12.42,2.55),bev=0) for q in(-1,1)];box(.5,.06,1.15,wd,(.1,12.42,1.9),bev=0);person((-1.2,11.3,1.3),rad(150),1.05,'#2c3340',True,False);person((-.45,11.1,1.3),rad(200),1.0,'#7a3b4a',False,False);light('POINT',(.1,11.2,3),(0,0,0),160,'#ffbf70',.4)
    light('POINT',(-8.2,9.8,3),(0,0,0),420,'#ff9a50',.6)
    person((2.75,12.0,1.28),rad(-72),1.15,'#101218',False,False)
    beam((9.6,17,30),(9,16,3.6),.6,2.2,'#fff0cc',.9);light('POINT',(8.6,14.6,6.2),(0,0,0),520,'#ffeec8',.5);light('SPOT',(9.6,17,26),(9,16,3.6),26000,'#ffeec8',.5)
    stars(1100);grad('#56547c','#28305a','#0c1230',.75);light('SUN',(-20,-16,24),(0,10,0),.9,'#a4b4ee',4);clouds(-50,55,2,60,-9,3.2,13,'#a8aed4',4);haze('#3a3f68',95,('star','haze1','sg','e0','e1','e2','e3'));cam((.2,-8.2,8.6),(.6,12,2.3),25)
def marx():
    F_=stone('nen','#6b5140','#47342a',.5,.9,.4,.04);W=stone('gach','#85584a','#5c3a30',.5,.95,.5,.05);box(60,70,.4,F_,(0,25,-.2),bev=0);box(44,.6,50,W,(0,33,25),bev=0);[box(.6,60,50,W,(q*17,8,25),bev=0) for q in(-1,1)]
    gl=emis('ks','#ffe2b4',5)
    for x in(-13,13): box(4,.1,13,gl,(x,32.6,14),bev=0);[box(.16,.2,13,mat('kh','#2a1d17',.7),(x+q,32.5,14),bev=0) for q in(-1,0,1)];[box(4,.2,.16,mat('kh','#2a1d17',.7),(x,32.5,z),bev=0) for z in range(8,21,2)]
    r=R(9);wm=[mat('th%d'%i,c,.8) for i,c in enumerate(['#a8743c','#8c5a2e','#c08a4c','#74482a'])];gd=mat('vang','#e0aa3c',.28,1);cl=[mat('v%d'%i,c,.9) for i,c in enumerate(['#a62f24','#2f6070','#e4d6b8','#4f6a3c'])]
    def crates(cx,cy,z0,w,d,h,s=1.05):
        nx,ny,nz=max(1,round(w/s)),max(1,round(d/s)),max(1,round(h/s))
        for i in range(nx):
            for j in range(ny):
                for k in range(nz):
                    if 0<i<nx-1 and 0<j<ny-1 and k<nz-1: continue
                    x=cx-w/2+(i+.5)*w/nx;y=cy-d/2+(j+.5)*d/ny;z=z0+(k+.5)*h/nz;q=r.random();a=r.uniform(-.09,.09);t=min(w/nx,d/ny,h/nz)*.96
                    if q<.72: m=r.choice(wm);box(t,t,t,m,(x,y,z),(0,0,a),.03);[box(t*1.02,t*.1,t*.12,wm[3],(x,y-t*.5,z+e*t*.4),(0,0,a),0) for e in(-1,1)];box(t*.1,t*.1,t*1.05,wm[3],(x,y-t*.51,z),(0,rad(40),a),0)
                    elif q<.9: [obj('vai',lathe('vai',[(.01,-t/2),(t*.22,-t/2),(t*.22,t/2),(.01,t/2)],r.choice(cl),20),(x+u*t*.24,y-.1,z+v*t*.24),(0,rad(90),a)) for u in(-1,1) for v in(-1,1) if u>0]
                    else: box(t*.95,t*.9,t*.7,gd,(x,y,z-t*.1),(0,0,a),.06)
    X,Y=3.4,22
    for q in(-1,1): crates(X+q*2.3,Y-3.4,0,2.3,2.2,4.6);crates(X+q*2.3,Y-1.6,4.6,2.3,5,2.1);crates(X+q*4.5,Y-.3,8.2,2.0,2.3,5.4);crates(X+q*4.6,Y-2.6,6.9,1.8,4.6,1.6)
    crates(X,Y+.5,6.7,6.6,3.2,7.4);crates(X,Y+.4,14.6,3.0,2.8,3.2);crates(X,Y+2.2,0,8,2.5,6.8)
    for q in(-1,1): obj('mat',lathe('mat',[(.01,-.1),(.5,-.1),(.5,.1),(.01,.1)],gd,40),(X+q*.75,Y-1.2,16.5),(rad(90),0,0));obj('ng',lathe('ng',[(.01,0),(.24,0)],emis('ngm','#ff9a3c',14),24),(X+q*.75,Y-1.36,16.5),(rad(90),0,0))
    for i in range(7): a=i/7*2*math.pi;box(.5,.5,1.5,gd,(X+1.35*math.cos(a),Y+.4+1.2*math.sin(a),18.5),(0,0,a),.03)
    pw=mat('vach','#9a8266',.9);tb=mat('bn','#5a3a26',.8)
    for i,x in enumerate((-8.6,-5.2,-1.8,1.6,5.0,8.4)):
        box(.14,3.0,2.5,pw,(x-1.7,9.4,1.25),bev=.01)
        box(1.9,.8,.1,tb,(x,10.2,.98));[box(.1,.1,.95,tb,(x+a*.85,10.2+b*.3,.47)) for a in(-1,1) for b in(-1,1)];box(.5,.45,.45,wm[i%3],(x+.45,10.2,1.26));person((x-.1,9.3,0),rad(0),1.12,['#3f4652','#54443a','#3a4a46'][i%3],False,False)
    box(.14,3.0,2.5,pw,(10.1,9.4,1.25),bev=.01)
    light('AREA',(-13,26,20),(X,18,8),5200,'#ffd6a0',6);light('AREA',(-9,-3,12),(X,20,9),3400,'#ffcf9c',6);light('AREA',(0,2,9),(0,10,0),700,'#ffd8b0',5);light('POINT',(12,12,14),(0,0,0),1100,'#7f9fe0',2)
    flat('#4a3830',.5);haze('#8a6a50',75,('haze1','ks','ngm'));cam((-2.6,-.9,3.1),(1.2,16,7.0),22)
EXP={'hegel':0,'schopenhauer':.1,'mill':0,'kierkegaard':.4,'marx':.3,'nietzsche':.1}
if __name__=='__main__':
    for a in sys.argv[4:]:
        reset();t=time.time();globals()[a]();render(f'{HERE}/out/idea-{a}.png',int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),EXP[a],bounces=8);print('DONE',a,round(time.time()-t),flush=True)
