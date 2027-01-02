"""Cảnh tư tưởng Hy Lạp. python ideas_greek.py RỘNG CAO SỐ_MẪU tên ..."""
from cast import *
from cast import robe,tree,water,day,go
from scenes import horse
def col(h,q,m,loc):
    for d in doric(h,q,m): obj('c',d,loc)
HZ=-min(y for x,y in __import__('json').load(open(HERE+'/horse.json')))/50
def thales():
    sea(None,3000,-2.2,.25,.25,'#0f4a60')
    g=mat('kinh','#5fb4c4',.06,Transmission_Weight=.92,IOR=1.12);box(13,9,4.6,g,(0,10,-.35),bev=.05)
    D=stone('dat','#8a6a46','#4c3624',.5,.95,.8,.15);G=stone('co','#8f9f52','#6c7d3a',.8,1,.5,.06)
    obj('dao',lathe('dao',smoothprof([(.01,-1.5),(1.6,-1.3),(3.2,-.5),(3.9,.15),(3.8,.35)],6),D,90,lambda t,z:1+.07*math.sin(5*t+z)+.04*math.sin(11*t)),(0,10,2.0),(0,0,0),(1.25,.85,1))
    obj('mat',lathe('mat',[(.01,.5),(2.5,.46),(3.86,.34)],G,90,lambda t,z:1+.07*math.sin(5*t+.35)+.04*math.sin(11*t)),(0,10,2.0),(0,0,0),(1.25,.85,1))
    Z=2.45;tree(2.6,10.6,Z,3.1,1.2,'#7f9a52',5,.12,3);tree(3.7,8.9,Z-.05,.9,.28,'#8fb04a',3,.07,5,dens=260)
    box(2.1,1.7,1.35,stone('tu','#efe3cc','#d2c0a0',.6,.95,.3,.03),(-2.5,11.2,Z+.6));obj('mai',mesh('mai',[(-1.25,-1,0),(1.25,-1,0),(1.25,1,0),(-1.25,1,0),(-1.25,0,.7),(1.25,0,.7)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(3,2,1,0)],mat('ng','#b4563a',.9)),(-2.5,11.2,Z+1.27));box(.42,.05,.85,mat('cua','#3f6f78',.8),(-2.2,10.33,Z+.42))
    robe((-.5,8.9,Z),rad(165),.95,'#f0e6d2','#2f6f8a','#d8d2c6',arm=(.34,.5,1.25));robe((.75,9.3,Z),rad(205),.9,'#c9683f',None,'#3a2a20')
    dr=mat('giot','#9fe0ee',.03,Transmission_Weight=.9,IOR=1.33)
    r=R(4)
    for _ in range(46): obj('gi',lathe('gi',sphere(.05,10,1.5),dr,12),(r.uniform(-4.5,-1),r.uniform(8.6,11.5),r.uniform(4.4,6.2)))
    cl=mat('maytr','#f4f6f8',1,Subsurface_Weight=.4)
    for x,y,z,q in((-3.9,10,6.7,.75),(-2.9,10,7.0,.95),(-1.9,10,6.75,.8),(-2.7,9.6,6.5,.65)): obj('ma',lathe('ma',sphere(q,20,.72),cl,30),(x,y,z))
    bb=mat('bot','#e6fbff',.02,Transmission_Weight=.95,IOR=1.05)
    for _ in range(60): obj('bo',lathe('bo',sphere(r.uniform(.03,.1),10),bb,12),(r.uniform(-5.8,5.8),r.uniform(5.6,6.6),r.uniform(-2.0,1.2)))
    day(34,-48,'#ffe2b4',5,.48,.25,'#cfe2e4',700);cam((-1.2,-4.6,6.0),(.1,10,3.15),29)
def pythagoras():
    P=marble('san','#e9dfcc','#b8a78e',.6,.35);box(60,40,.3,P,(0,16,-.15),bev=0)
    W=stone('tu','#c76a42','#9c4a2c',.35,.95,.3,.04);box(60,.5,18,W,(0,15,8),bev=0);bd=mat('vien','#1c120d',.7);box(60,.06,.35,bd,(0,14.7,.9),bev=0);box(60,.06,.2,bd,(0,14.7,8.3),bev=0)
    bl=mat('be','#efe6d4',.7);X=(-6.2,-2.6,1.2,5.4)
    for x in X: obj('be',lathe('be',[(.01,.5),(1.25,.5),(1.25,.38),(1.1,.34),(1.1,.1),(1.3,.06),(1.3,0)],bl,64),(x,9.5,0))
    robe((X[0],9.5,.5),rad(180),1.25,'#f2ead8','#5a3c78','#d8d2c6')
    dg=mat('cho','#6a4630',.8)
    def dog(x,y,z):
        os=[obj('th',lathe('th',sphere(.3,16,1.9),dg,24),(x,y,z+.85),(0,rad(90),0)),obj('dd',lathe('dd',sphere(.2,14),dg,20),(x+.72,y,z+1.28)),obj('mo',lathe('mo',sphere(.1,12,1.6),dg,16),(x+.93,y,z+1.22),(0,rad(90),0)),obj('mui',lathe('mui',sphere(.035,8),mat('den','#120c0a',.3),10),(x+1.1,y,z+1.24))]
        tube([(x+.4,y,z+.95),(x+.64,y,z+1.2)],.14,dg);tube([(x-.5,y,z+.95),(x-.8,y,z+1.2),(x-.88,y,z+1.5)],.045,dg)
        for a in(-.38,.36):
            for b in(-.14,.14): tube([(x+a,y+b,z+.75),(x+a+.03,y+b,z+.05)],.065,dg)
        for b in(-.1,.1): obj('ta',lathe('ta',sphere(.07,8,2),dg,10),(x+.64,y+b,z+1.44),(rad(20*(1 if b>0 else -1)),rad(-20),0))
    dog(X[1],9.5,.5);hm=mat('ngua','#1c120d',.6);horse(hm,(X[2]-.0,9.5,.5+HZ*1.05),1.05)
    robe((X[3],9.5,.5),rad(180),.85,'#e2a24a',None,'#3a2418',False)
    gl=emis('hon','#ffd98a',16);lk=emis('vet','#ffce78',3.2);Z=(2.6,2.35,3.5,2.0)
    for i,x in enumerate(X): z=Z[i]+.75;obj('ho',lathe('ho',sphere(.17,16),gl,22),(x,9.2,z));light('POINT',(x,8.6,z),(0,0,0),60,'#ffc978',.2)
    for i in range(3):
        a,b=(X[i],Z[i]+.75),(X[i+1],Z[i+1]+.75);tube([(a[0]+(b[0]-a[0])*t,9.2,a[1]+(b[1]-a[1])*t+1.3*math.sin(math.pi*t)) for t in np.linspace(.05,.95,18)],.028,lk)
    tb=mat('ban','#7a4f2e',.7);box(1.9,1.0,.1,tb,(8.6,8.2,.95));[box(.1,.1,.95,tb,(8.6+a*.8,8.2+b*.4,.47)) for a in(-1,1) for b in(-1,1)];obj('bm',lathe('bm',sphere(.28,14,.6),mat('bmi','#c98c4a',.8),24),(8.3,8.1,1.15));obj('mt',lathe('mt',[(.01,0),(.16,.02),(.2,.2),(.12,.36),(.15,.42)],mat('gom','#1c120d',.3),28),(9.0,8.3,1.0))
    light('AREA',(-7,-2,9),(0,10,1),1500,'#ffdcb0',5);light('AREA',(8,2,8),(3,10,1),420,'#ffd0a0',5);flat('#c89a78',.35);cam((.9,-4.4,3.0),(1.3,10,2.45),27.5)
def heraclitus():
    hf=lambda x,y:(lambda d:np.clip((np.abs(d)-2.1)*.55,-.9,1.1)+.35*(fbm(x/5,y/5,5)-.5)*np.clip(np.abs(d)-1.6,0,2)+np.clip(np.abs(d)-9,0,40)*.16*(.4+fbm(x/14,y/14,5)))(x-3.4*np.sin(y/8.5)-1.2)
    G=stone('co','#8d9a55','#6a7040',.5,1,.6,.08)
    grid('dat',-36,40,-4,80,300,340,lambda x,y:np.minimum(hf(x,y),9e9)-1.9*np.exp(-(((x+5.2)/2.2)**2+((y-9)/1.7)**2)**2),G)
    w=mat('song','#2a6f86',.05);bump(w,noise(w,1.1,10,.62,'Object',(3.2,.5,1)),.7,.3);obj('s',mesh('s',[(-30,-6,-.28),(40,-6,-.28),(40,90,-.28),(-30,90,-.28)],[(0,1,2,3)],w))
    obj('ao',lathe('ao',[(.01,0),(2.3,0)],mat('aotu','#5d6b2c',.25),60),(-5.2,9,float(hf(np.array(-5.2),np.array(9.)))-1.5+.62),(0,0,0),(1,.8,1));r=R(3)
    for _ in range(26): a,q=r.uniform(0,6.3),r.uniform(.3,1.9);obj('be',lathe('be',[(.01,.012),(r.uniform(.1,.24),.012)],mat('beo','#8fae3a',.7),14),(-5.2+q*math.cos(a),9+.8*q*math.sin(a),float(hf(np.array(-5.2),np.array(9.)))-1.5+.63))
    fo=mat('bt','#eaf6f8',.5)
    for _ in range(240):
        y=r.uniform(1,40);x=3.4*math.sin(y/8.5)+1.2+r.uniform(-1.7,1.7);tube([(x,y,-.262),(x+.35*math.cos(y/8.5)*.4,y+r.uniform(.3,1.1),-.262)],r.uniform(.008,.022),fo)
    st=stone('da','#8e887c','#5e594f',1,.9,.5,.05)
    for x,y,q in((3.0,5.2,.45),(2.1,10.5,.5),(6.9,9.5,.6),(-.5,3.2,.4),(5.9,14.5,.55)): obj('d',lathe('d',sphere(q,14,.62),st,20,lambda t,z:1+.13*math.sin(3*t)),(x,y,-.25))
    robe((3.95,8.2,-.75),rad(190),1.15,'#f0e4cc','#8a2f24','#5a5048',arm=(.5,.35,1.1))
    wd=mat('cui','#3c2618',.9);fx,fy=6.9,8.0;fz=float(hf(np.array(fx),np.array(fy)))
    for i in range(6): a=i/6*6.28;tube([(fx+.55*math.cos(a),fy+.55*math.sin(a),fz+.05),(fx-.1*math.cos(a),fy-.1*math.sin(a),fz+.45)],.075,wd)
    for i,(c,s,h) in enumerate([('#ff5a14',9,1.7),('#ff9a2a',14,1.25),('#ffe08a',22,.8)]):
        for k in range(4): a=k*1.57+i;obj('lu',lathe('lu',smoothprof([(.01,0),(.2,.18),(.17,.45),(.06,.8),(.005,1.0)],6),emis('lu%d'%i,c,s*.13),18,lambda t,z:1+.16*math.sin(3*t+z*9)),(fx+.14*math.cos(a),fy+.14*math.sin(a),fz+.1),(0,rad(r.uniform(-9,9)),0),(1,1,h*r.uniform(.75,1)))
    light('POINT',(fx,fy-.3,fz+1),(0,0,0),420,'#ff9440',.4)
    for x,y,h,s in((-11,18,4,1),(-8.5,22,4.6,2),(13,17,4.4,3),(11,26,5,4),(-14,30,5,5)): tree(x,y,float(hf(np.array(x*1.),np.array(y*1.))),h,1.9,'#7f9448',5,.17,s)
    day(13,-42,'#ffb878',4.6,.47,.3,'#e8c4a0',420,'#ffd0a4',('lu0','lu1','lu2'));cam((-.2,-5.6,5.6),(.9,11,.55),26)
def parmenides():
    bk=mat('nen','#08080d',1);S=stone('da','#b9b2a6','#8a8478',.5,.85,.4,.04)
    for i in range(16): box(2.6,1.5,.35,S,(2.0+i*.34,5+i*1.75,-.2+i*.1),(0,0,-.16),.05)
    r=R(5)
    for i in range(11):
        k=i/10;x,y,z=-2.2-i*.62,5+i*1.55,-.2-.02*i;box(2.4*(1-.55*k),1.35*(1-.4*k),.3,stone('dv%d'%i,'#%02x%02x%02x'%((int(120*(1-k)+12),)*3),'#%02x%02x%02x'%((int(80*(1-k)+8),)*3),.5,.9,.4,.04),(x+r.uniform(-.5,.5)*k,y,z-r.uniform(0,1.6)*k*k),(r.uniform(-.5,.5)*k,r.uniform(-.6,.6)*k,.35),.04)
    box(6.4,3,.4,S,(0,2.9,-.25),bev=.05)
    M=marble('cot','#e6ddcc','#a89a86',.7,.35)
    for x in(-1.15,1.15): col(4.2,.3,M,(x+1.9,4.2,-.05))
    box(3.4,.8,.5,M,(1.9,4.2,4.4),bev=.03);box(3.8,.95,.16,M,(1.9,4.2,4.72),bev=.02)
    robe((-.35,3.0,-.05),rad(-8),1.1,'#3f4a63','#c9a45a','#2c211c');robe((.75,3.4,-.05),rad(70),1.25,'#f6eedd','#e0b34e','#7a4a24',False,'toc',arm=(-.1,.75,1.5))
    X,Y,Z=8.2,34,5.6;obj('cau',lathe('cau',sphere(4.3,64),emis('cau','#ffe3a6',1.5),96),(X,Y,Z));light('POINT',(X-1,Y-6,Z),(0,0,0),7500,'#ffdb9a',3);light('AREA',(-4,-3,8),(0,5,1),420,'#a9b8e8',4);light('POINT',(1.9,3.0,3.4),(0,0,0),110,'#ffd9a0',.5)
    stars(900);grad('#2a2f4a','#10142a','#05060f',.45);haze('#20243c',190,('star','cau','haze1'));cam((-.6,-5.2,3.5),(1.0,11,2.3),25)
def socrates():
    G=stone('san','#cdb998','#a8916c',.5,.9,.35,.03);box(120,120,.3,G,(0,30,-.15),bev=0);M=marble('cot','#efe6d6','#b5a791',.7,.4)
    box(46,8,.5,M,(4,27,.25),bev=.04);box(46,7,.5,M,(4,27.5,.75),bev=.04)
    for i in range(13): col(6.2,.46,M,(-17+i*3.5,26,1))
    box(46,1.6,1.1,M,(4,26,7.8),bev=.04);box(47,2.2,.3,M,(4,26,8.5),bev=.03);box(46,.4,7,stone('tu','#b4563a','#8c3e28',.35,.95,.3,.03),(4,30.5,4.5),bev=0)
    r=R(6);cs=['#d9a441','#b2452f','#3f6f78','#e6d3ac','#7d8a46'];x,y=1.6,9.2;z=0
    for i,(w,dx) in enumerate([(1.5,0),(1.35,.14),(1.3,-.16),(1.2,.2),(1.15,-.05),(1.05,.3)]): box(w,w,.82,stone('k%d'%i,cs[i%5],cs[i%5],.6,.85,.35,.03),(x+dx,y,z+.41),(0,0,r.uniform(-.28,.28)),.05);z+=.82
    robe((x+.25,y,z),rad(172),1.15,'#f4ead4','#7a2c6a','#3a2a20',arm=(.55,.2,1.75))
    box(.72,.72,.72,stone('kx','#b2452f','#8a3222',.6,.85,.35,.03),(-1.55,7.9,.36),(0,0,.35),.05)
    robe((-.75,8.2,0),rad(-95),1.12,'#cbb791','#8a7350','#cfc8bc',arm=(.12,.72,1.25))
    for a,b,q,c,d in((-4.4,11.2,-120,'#d98a4a','#8a3a24'),(-5.4,10.2,-105,'#8fa39a',None),(5.4,11.5,120,'#e8dcc0','#3f6f78'),(6.5,10.6,110,'#c65a3a',None),(-3.6,13,-150,'#e6d6b4','#6b7a3c')): robe((a,b,0),rad(q),r.uniform(1,1.08),c,d,r.choice(['#3a2a20','#6a5a48','#1f1712']),r.random()<.7)
    day(36,-50,'#ffe0b0',5,.5,.24,'#e9d9bd',240);cam((-1.4,-2.6,2.5),(.9,10,3.15),26)
def democritus():
    r=R(8);col=['#d8622c','#e9a53c','#2b211c','#f0e2c4','#3f7f8c'];ms=[mat('h%d'%i,c,.32) for i,c in enumerate(col)];me=[]
    for m in ms: me+=[lathe('ng',sphere(.085,10),m,14),box(.13,.13,.13,m,(0,0,-90),bev=.02).data,lathe('ng',[(.01,.1),(.1,-.06),(.01,-.06)],m,3,smooth=False)]
    bpy.ops.object.select_all(action='DESELECT')
    prof=smoothprof([(.25,0),(.55,.1),(.35,.3),(.75,.9),(1.25,1.9),(1.3,2.5),(.9,3.1),(.42,3.5),(.4,4.1),(.6,4.3)],8)
    def put(p,k,s=1): obj('a',me[k*3+r.randrange(3)],p,(r.uniform(0,3),r.uniform(0,3),r.uniform(0,3)),s)
    X,Y=-4.6,11
    for i in range(3600):
        q,z=prof[r.randrange(len(prof))];j=r.randrange(len(prof)-1);t=r.random();q=prof[j][0]*(1-t)+prof[j+1][0]*t;z=prof[j][1]*(1-t)+prof[j+1][1]*t;a=r.uniform(0,6.283);x=q*math.cos(a);yy=q*math.sin(a)
        gone=(x+1.3)/2.6*.9+z/4.3*.45-.45
        if r.random()<gone*1.5: continue
        band=2 if z<.9 or z>3.05 or abs(z-1.75)<.1 or abs(z-2.65)<.08 else (0 if r.random()<.88 else 1);put((X+x,Y+yy,z+.2),band,1)
    for i in range(1500):
        t=r.random()**.9;x=-4+t*9.4;z=2.9+1.7*math.sin(t*math.pi*1.0)+r.gauss(0,.35+.75*math.sin(math.pi*t));put((x,Y+r.gauss(0,.5+.8*math.sin(math.pi*t)),z),r.choice([0,0,1,2,3,4]),r.uniform(.6,1.1))
    import json;P=[(a/50,b/50) for a,b in json.load(open(HERE+'/horse.json'))];xs=[p[0] for p in P];zs=[p[1] for p in P]
    def inside(x,z):
        c=False;n=len(P)
        for i in range(n):
            x1,z1=P[i];x2,z2=P[i-1]
            if (z1>z)!=(z2>z) and x<(x2-x1)*(z-z1)/(z2-z1)+x1: c=not c
        return c
    n=0;S=4.3/(max(zs)-min(zs))
    while n<2600:
        x,z=r.uniform(min(xs),max(xs)),r.uniform(min(zs),max(zs))
        if inside(x,z) and r.random()<.35+.9*(x-min(xs))/(max(xs)-min(xs))*1.1: put((2.9+(x-min(xs))*S,Y+r.uniform(-.22,.22),.25+(z-min(zs))*S),4 if r.random()<.55 else 3 if r.random()<.5 else 1,1.0);n+=1
        elif r.random()<.02: n+=1
    fl=mat('san','#141726',.5);box(90,60,.2,fl,(0,20,-.1),bev=0);light('AREA',(-6,1,9),(-3,11,2),1500,'#ffdcae',4);light('AREA',(8,0,9),(5,11,2),1500,'#cfe4ff',4);light('AREA',(0,18,9),(0,10,3),420,'#ffb878',3);flat('#1a2348',.9);cam((.4,-4.4,2.7),(.7,11,2.75),27)
def plato():
    hf=lambda x,y:.22*(fbm(x/5,y/5,5)-.5)+.02*np.sin(x*5+3*fbm(x/3,y/3,3));A=stone('cat','#dcbf8c','#c2a06a',1.5,1,.35,.02);grid('cat',-40,40,-5,46,360,300,hf,A)
    dk=mat('ranh','#7a5a34',1);r=R(3)
    def ring(cx,cy,q,w,wob):
        n=70;tube([(cx+(q+wob*math.sin(2*t+cx)+wob*.6*math.sin(5*t))*math.cos(t),cy+(q+wob*math.sin(3*t)+wob*.7*math.sin(4*t+1))*math.sin(t),float(hf(np.array(cx+q*math.cos(t)),np.array(cy+q*math.sin(t))))+.01) for t in np.linspace(.15,6.1+.1*wob,n)],w,dk)
    ring(-3.6,7.4,1.5,.055,.16);ring(.3,5.8,1.05,.05,.12);ring(3.6,8.2,1.75,.055,.14);ring(-.4,11.2,1.3,.05,.11)
    robe((1.35,9.1,0),rad(165),1.15,'#f1e7d2','#7a5a8a','#6a5a48',arm=(.55,.45,1.05));tube([(1.35-.68,9.1-.3,1.35),(.45,6.95,.04)],.03,mat('gay','#5a3a22',.8))
    robe((-5.7,9.6,0),rad(-150),1.0,'#d98a4a',None,'#3a2418',False);robe((-6.7,9.1,0),rad(-130),1.0,'#8fa39a','#e6d6b4','#1f1712',False)
    c=[(3.1*math.cos(t),0,3.1*math.sin(t)) for t in np.linspace(0,6.2832,121)];X,Y,Z=1.3,26,8.3;tube([(X+a,Y,Z+b) for a,_,b in c],.13,emis('vong','#fff2c8',8));light('POINT',(X,Y-4,Z-2),(0,0,0),2600,'#ffe6b0',2)
    sea(None,3000,-.9,.3,.3,'#1b5068');M=marble('cot','#efe6d6','#b5a791',.7,.4)
    for x,h in((-13,5),(-10.4,5),(-7.8,3.2),(11.5,5),(14.2,2.1)): col(h,.42,M,(x,24,0))
    sky(7,-70,.3,1,1.6,clouds=(2.9,2.4,0),cover=.47,ctint='#ffb890',cst=1.3);sun(11,-62,3.6,'#ffb37c',1);light('AREA',(0,-5,8),(0,8,0),320,'#ffe2c0',6);haze('#d9a998',240,('haze1','vong','dia'));cam((-.5,-3.9,4.2),(.3,11,3.3),25)
def aristotle():
    hf=lambda x,y:.25*(fbm(x/7,y/7,4)-.5)+np.clip(y-16,0,60)*.05;G=stone('co','#95a257','#74803f',.5,1,.5,.06);grid('co',-50,50,-6,70,260,240,hf,G)
    D=stone('dat','#8a6744','#5e4329',1.2,1,.6,.05)
    for x,q in((-7.2,1.0),(-4.2,.95),(-.9,1.0),(3.6,1.5)): obj('d',lathe('d',[(.01,.13),(q*.7,.10),(q,.0)],D,40),(x,9,.03))
    nt=mat('soi','#a9743a',.35);cp=mat('mu','#5f4426',.9)
    def acorn(x,y,z,s,tilt): e=obj('qs',None,(x,y,z),(0,tilt,0),s);a=obj('q',lathe('q',smoothprof([(.01,-.62),(.16,-.5),(.33,-.1),(.33,.16),(.01,.2)],6),nt,32),(0,0,0));b=obj('q',lathe('q',smoothprof([(.01,.44),(.22,.36),(.39,.12),(.33,.06)],5),cp,32,lambda t,z:1+.03*math.sin(18*t+z*40)));c=tube([(0,0,.4),(.04,0,.62)],.035,cp);[setattr(o,'parent',e) for o in(a,b,c)]
    acorn(-4.2,9,.62,.95,rad(28))
    gh=emis('ma','#fff3c4',1.1);r=R(2);tube([(-4.2,10.6,.3),(-4.15,10.6,1.8),(-4.2,10.6,3.0)],.03,gh)
    for k in range(7): a=-.9+k*.3;tube([(-4.2,10.6,1.7+.12*k),(-4.2+1.3*math.sin(a),10.6,2.7+1.3*math.cos(a))],.016,gh)
    tube([(-4.2+(1.75+.13*math.sin(9*t))*math.cos(t),10.6,3.5+(1.45+.13*math.sin(9*t))*math.sin(t)) for t in np.linspace(0,6.283,120)],.022,gh)
    st=mat('mam','#7f9a3a',.7);tube([(-.9,9,.05),(-.86,9,.7),(-.9,9,1.25)],.045,st)
    lf=mat('lax','#93b544',.6)
    for z,a in((.6,0),(.75,2.4),(.95,4.4),(1.15,1.2),(1.27,3.2),(1.3,5.4)): obj('l',lathe('l',sphere(.13,10,2.2),lf,14),(-.9+.22*math.cos(a),9+.22*math.sin(a),z+.1),(math.sin(a)*-.9,math.cos(a)*.9,0),(.25,1,1))
    tree(3.9,9.4,0,7.4,2.9,'#6f8a38',8,.19,7,'#5f4329',3200)
    wd=mat('go','#a87846',.6);box(2.4,.8,.12,wd,(8.0,8.4,.95));[box(.12,.12,.95,wd,(8.0+a*1.0,8.4+b*.28,.47)) for a in(-1,1) for b in(-1,1)];ma=box(.34,.14,.14,mat('bua','#4a4a50',.4,1),(8.3,8.3,1.1));tube([(8.3,8.3,1.08),(7.85,8.25,1.05)],.025,wd)
    robe((8.9,9.7,0),rad(150),1.12,'#e9dcc0','#8a5a2c','#4a3a2c',arm=(.5,.4,1.15));robe((.95,10.6,0),rad(165),1.1,'#f2e9d6','#2f6070','#8d8378',arm=(.6,.15,1.45))
    for x,y,h in((-16,34,6),(-9,38,7),(15,32,6),(21,36,7)): tree(x,y,1,h,2.6,'#7d9150',5,.24,int(x+30),dens=900)
    day(32,-52,'#ffe0ac',5,.5,.25,'#dfe0c4',600);cam((.1,-4.8,3.0),(.7,10,2.75),25)
if __name__=='__main__': go(sys.argv[4:],globals(),{'parmenides':.75,'democritus':.35,'heraclitus':.1})
