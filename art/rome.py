"""Cảnh thời Hy Lạp hoá và La Mã. Cách dùng: python rome.py RỘNG CAO SỐ_MẪU tên_cảnh ..."""
import sys,time,scenes
from scenes import *
def sphere(r,n=32,k=1): return [(r*math.sin(math.pi*i/n)+.0001,-r*k*math.cos(math.pi*i/n)) for i in range(n+1)]
def emis(name,col,st):
    m=bpy.data.materials.new(name);t=m.node_tree;e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=hexc(col);e.inputs[1].default_value=st;t.links.new(e.outputs[0],t.nodes['Material Output'].inputs[0]);return m
def bay(span,pier,h,depth,m,K=20):
    r=span/2;zs=h-r-.18*h*.5;v=[];f=[]
    for y in(-depth/2,depth/2):
        for i in range(K+1):
            a=math.pi*i/K;x=-r*math.cos(a);v+=[(x,y,zs+r*math.sin(a)),(x,y,h)]
    o=2*(K+1)
    for i in range(K):
        f+=[(2*i,2*i+2,2*i+3,2*i+1),(o+2*i,o+2*i+1,o+2*i+3,o+2*i+2),(2*i,o+2*i,o+2*i+2,2*i+2)]
    return mesh('bay',v,f,m),zs
def arcade(n,span,pier,h,depth,m,z=0,parent=None):
    d,zs=bay(span,pier,h,depth,m);p=span+pier
    for i in range(n+1):
        x=(i-n/2)*p
        for o in [box(pier,depth,h,m,(x,0,z+h/2),bev=.05),box(pier*1.16,depth*1.1,.28,m,(x,0,z+zs),bev=.04)]: o.parent=parent
        if i<n: q=obj('bay',d,(x+p/2,0,z));q.parent=parent
    o=box(n*p+pier,depth*1.14,.35,m,(0,0,z+h+.17),bev=.05);o.parent=parent
def pine(ml,mt,n=9000,name='pine'):
    p=[];c=[(random.uniform(-1,1)*2.6,random.uniform(-1,1)*2.6,random.uniform(7.4,8.1)) for _ in range(16)]
    for _ in range(n):
        a=random.choice(c);d=np.random.normal(size=3);d/=np.linalg.norm(d);p.append((a[0]+d[0]*1.35,a[1]+d[1]*1.35,a[2]+abs(d[2])*.75))
    cu=bpy.data.curves.new('tr','CURVE');cu.dimensions='3D';cu.bevel_depth=1;cu.bevel_resolution=3
    for a in c[:9]:
        s=cu.splines.new('BEZIER');s.bezier_points.add(2)
        for bp,(co,r) in zip(s.bezier_points,[((0,0,-.4),.3),((.15,0,4.9),.2),(a,.05)]): bp.co=co;bp.radius=r;bp.handle_left_type=bp.handle_right_type='AUTO'
    cu.materials.append(mt);return [leaves(name,p,.19,ml),cu]
def rome():
    M=stone('trav','#e9c79a','#a97f58',.35,.8,.5,.08);G=stone('grass','#a8965a','#6d5f35',.12,.95,.6,.2)
    hf=lambda x,y:-4+11*(fbm(x/70+3,y/70+1,6)-.35)*np.clip(np.abs(x+8-.32*y)/42,.12,1.5)+1.5*(fbm(x/9,y/9,5)-.5)
    grid('g',-190,240,-60,420,620,620,hf,G);drop=lambda x,y:float(hf(np.array([[x]],float),np.array([[y]],float))[0,0])
    e=obj('aq',None,(12,66,-3.5),(0,0,rad(-33)))
    arcade(13,7.6,2.6,15,3.4,M,0,e);arcade(13,7.6,2.6,11,2.9,M,15.3,e);arcade(39,2.3,1.1,4.1,2.4,M,26.6,e)
    ml=mat('leaf','#34461f',.6);mt=mat('trunk','#5b3c28',.9);P=[pine(ml,mt,name='p%d'%i) for i in range(3)];cy=cypress(mat('cyl','#26351b',.6))
    for i,(x,y,s) in enumerate([(25,8,1.25),(31,15,1.1),(-30,30,1.1),(-22,36,.9),(40,26,1.3),(-44,60,1.3),(52,40,1.2),(-14,120,1.2),(4,130,1),(70,80,1.5)]):
        for p in P[i%3]: obj('p',p,(x,y,drop(x,y)-.2),(0,0,i),s)
    for i in range(46):
        x=random.uniform(-90,110);y=random.uniform(30,210);obj('cy',cy,(x,y,drop(x,y)-.3),(0,0,i),random.uniform(.7,1.3))
    bu=[leaves('b%d'%i,[(random.gauss(0,.55),random.gauss(0,.55),abs(random.gauss(0,.4))) for _ in range(1500)],.11,mat('bm%d'%i,c,.7)) for i,c in enumerate(['#6d7a3c','#8c8a45','#b08f4a'])]
    for i in range(520):
        y=-24+150*random.random()**1.7;x=-7+(y+36)*random.uniform(-.75,.95);obj('bu',bu[i%3],(x,y,drop(x,y)-.05),(0,0,i),random.uniform(.5,1.6))
    w=mat('wall','#e0b58c',.85);rf=mat('roof','#b0542f',.85)
    for i in range(34):
        x=random.uniform(-120,-20);y=random.uniform(150,260);s=random.uniform(4,9);z=drop(x,y);box(s,s*.8,5,w,(x,y,z+2),(0,0,.3),.05);b=lathe('rf',[(s*.72,0),(.01,1.9)],rf,4,smooth=False);obj('rf',b,(x,y,z+4.5),(0,0,.3+math.pi/4),(1,.85,1))
    isl=stone('isl','#9a8796','#6c6078',.02,.95,.2,1);grid('far',-1100,1100,620,1200,420,120,lambda x,y:-10+300*np.maximum(fbm(x/300+6,y/300,7,True)-.45,0)*1.5*np.exp(-((y-900)/180)**2),isl)
    sky(11,-118,.2,1,1.6,clouds=(1.1,4.2,0),cover=.47);sun(15,-112,8,'#ffae6a',.8);haze('#e9b48e',1300);cam((-7,-34,6.5),(4,30,15.5),27)
def epicurus():
    W=stone('plas','#b4452c','#8a2f20',.5,.85,.25,.03);M=stone('mar','#eadcc4','#b8a184',.9,.5,.2,.02);F=stone('fl','#cfae82','#9c7a54',.7,.85,.4,.05)
    box(40,40,.4,F,(0,0,-.2),bev=0);box(30,.4,2.6,W,(0,7,1.3),bev=.03);box(30,.6,.2,M,(0,7,2.68),bev=.03)
    box(4.4,2.0,.18,M,(1.3,0,1.0),bev=.05)
    for x in(-.3,2.9): box(.35,1.5,.95,M,(x,0,.46),bev=.05)
    br=stone('bread','#b06a2c','#6d3514',3,.8,.6,.03)
    def loaf(t,z): return 1-.1*(abs(math.cos(4*t))>.985)-.02*math.sin(9*t)
    obj('loaf',lathe('loaf',smoothprof([(.01,0),(.42,.0),(.5,.1),(.46,.22),(.36,.26),(.33,.25),(.28,.33),(.01,.37)],6),br,128,loaf),(.35,-.25,1.1))
    obj('loaf2',lathe('l2',smoothprof([(.01,0),(.4,.0),(.47,.1),(.43,.2),(.01,.3)],6),br,128,loaf),(.75,.42,1.1))
    te=mat('terra','#b55a32',.55);jug=lathe('jug',smoothprof([(.16,0),(.2,.03),(.34,.3),(.36,.5),(.24,.74),(.13,.9),(.12,1.02),(.19,1.14)],8)+[(.15,1.12),(.09,1.0),(.09,.8)],te,80);obj('jug',jug,(1.95,.35,1.1))
    cu=bpy.data.curves.new('h','CURVE');cu.dimensions='3D';cu.bevel_depth=.035;cu.bevel_resolution=5;s=cu.splines.new('BEZIER');s.bezier_points.add(2)
    for bp,co in zip(s.bezier_points,[(.14,0,1.05),(.48,0,.95),(.33,0,.52)]): bp.co=co;bp.handle_left_type=bp.handle_right_type='AUTO'
    cu.materials.append(te);obj('h',cu,(1.95,.35,1.1),(0,0,-.5))
    cup=lathe('cup',smoothprof([(.1,0),(.11,.02),(.05,.06),(.06,.1),(.19,.18),(.22,.32)],8)+[(.2,.31),(.16,.2),(.01,.16)],te,64)
    for p in [(1.35,-.55,1.1),(2.6,-.35,1.1),(1.55,.75,1.1)]: obj('cup',cup,p)
    obj('pl',lathe('pl',[(.01,.0),(.3,.0),(.52,.07),(.5,.085),(.28,.03),(.01,.03)],M,72),(2.25,-.55,1.1) if 0 else (1.95,-.5,1.1))
    fg=[mat('fig1','#3b1a33',.45),mat('fig2','#5a2a3a',.45),mat('fig3','#6f7a35',.5)]
    for i,(x,y,z) in enumerate([(-.16,0,.1),(.04,-.14,.1),(.14,.08,.1),(-.05,.16,.1),(.0,.02,.25),(.26,-.1,.1)]):
        obj('fig',lathe('fig',smoothprof([(.01,-.1),(.09,-.07),(.12,0),(.08,.09),(.025,.15),(.02,.19)],6),fg[i%3],32),(1.95+x,-.5+y,1.12+z),(.4*math.sin(i*3),.4*math.cos(i*2),0))
    for x,y in [(-2.1,-.3),(4.5,.4)]: box(1.0,2.2,.16,M,(x,y,.55),bev=.04);box(.8,.3,.5,M,(x,y-.7,.25),bev=.03);box(.8,.3,.5,M,(x,y+.7,.25),bev=.03)
    mo=mat('ol','#7f8d4e',.55,Transmission_Weight=0);mt=mat('tr','#5a4130',.9);O=[olive(mo,mt,16000,name='o%d'%i) for i in range(2)]
    for i,(x,y,s) in enumerate([(-4.6,3.8,1.25),(5.9,4.6,1.15),(1.5,11.5,1.5),(-9,10.5,1.5),(9.5,11,1.5),(-3.4,13,1.6)]):
        for p in O[i%2]: obj('o',p,(x,y,-.1),(0,0,i*2),s)
    for p in O[0]: obj('o',p,(-4.6,-6.5,0),(0,0,2),1.5)
    lm=mat('lav','#7d63a8',.7);gm=mat('gr','#6d7d45',.7);V=[];V2=[]
    for i in range(5200):
        x=random.uniform(-12,12);y=6.3+random.gauss(0,.18);z=random.random();V2.append((x,y,z*.55))
        if i%2: V.append((x+random.gauss(0,.03),y-.1,.5+.4*z*abs(math.sin(x*3))))
    obj('lv',leaves('lv',V,.05,lm));obj('gv',leaves('gv',V2,.07,gm))
    sky(34,-60,.3,1,1.5,clouds=(1,1,0),cover=.55);sun(33,-128,7,'#ffd9a0',.5);cam((-.6,-5.9,2.55),(.75,1,1.45),30,4,6.0)
def zeno():
    S=stone('sand','#cfae88','#9b7b5c',.5,.95,.5,.05)
    hf=lambda x,y:np.clip((9-y+.16*x+2.5*(fbm(x/14,y/14)-.5))*.11,-2,2.2)+.16*(fbm(x/2.5,y/2.5,5)-.5)
    grid('sand',-60,80,-22,40,560,420,hf,S);sea(scale=.55,strength=.8,col='#2a5560')
    n0=len(bpy.data.objects);ship((5.6,7.2,.1),rad(24),1.15);e=[o for o in bpy.data.objects if o.name.startswith('ship')][-1];e.rotation_euler=(rad(24),rad(-5),rad(24))
    for o in list(bpy.data.objects):
        if o.parent==e and (o.name.startswith('oar') or o.name.startswith('sail')): bpy.data.objects.remove(o)
    w=bpy.data.materials['wood'];te=mat('terra','#b4623a',.7);am=lathe('am',smoothprof([(.02,-.9),(.06,-.75),(.3,-.2),(.36,.2),(.28,.48),(.1,.62),(.09,.85),(.14,.92)],8),te,48)
    for i,(x,y) in enumerate([(-1.7,1.2),(.4,-.6),(1.3,1.9),(3.4,-.2),(-3.8,3.6)]): obj('am',am,(x,y,float(hf(np.array([[x]],float),np.array([[y]],float))[0,0])+.22),(rad(82),0,i*1.9),.95)
    for i in range(26):
        x=random.uniform(-7,10);y=random.uniform(-2,9);box(random.uniform(.8,2.8),.2,.07,w,(x,y,float(hf(np.array([[x]],float),np.array([[y]],float))[0,0])+.06),(random.uniform(-.1,.1),random.uniform(-.1,.1),random.random()*3),.01)
    cl=mat('purp','#6a1f52',.75,Sheen_Weight=.6);o=grid('cl',-1.5,1.5,-.9,.9,160,110,lambda x,y:.09+.16*fbm(x*2.2+y*.8,y*2.6,4)+.05*np.sin(x*5+y*3),cl);o.location=(1.9,.4,.83);o.rotation_euler=(.03,0,.5)
    R=stone('rock','#a2866c','#64503f',.15,.95,.6,.5);grid('cape',-260,-20,70,330,300,300,lambda x,y:-8+44/(1+np.exp((np.hypot((x+105)/1.3,(y-180))-52)/6))+16*(fbm(x/26,y/26,7,True)-.5),R)
    M=stone('mar','#f3e2c6','#cdb08c',.5,.6);temple(M,(-88,172,39),rad(-32),sp=3.2,h=8,r=.75)
    isl=stone('isl','#8d8796','#5f5c72',.02,.95,.2,1);grid('far',-1000,1000,650,1100,360,110,lambda x,y:-15+210*np.maximum(fbm(x/270+2,y/270,7,True)-.48,0)*1.7*np.exp(-((y-860)/160)**2),isl)
    sky(5,-28,.26,1,2.5,clouds=(5.3,.4,0),cover=.42,ctint='#ffbf9a');sun(8,-34,6.5,'#ffa467',1.2);haze('#eab596',600);cam((-4.2,-9.2,3.0),(-.4,10,3.4),27)
def lamp(m,loc,rot=0,s=1):
    obj('lp',lathe('lp',smoothprof([(.3,0),(.34,.04),(.5,.16),(.46,.28),(.3,.33)],8)+[(.24,.3),(.01,.28)],m,72),loc,(0,0,rot),s)
    c=bpy.data.curves.new('n','CURVE');c.dimensions='3D';c.bevel_depth=.11;c.bevel_resolution=6;c.use_fill_caps=True;q=c.splines.new('BEZIER');q.bezier_points.add(1)
    for bp,(co,r) in zip(q.bezier_points,[((-.4,0,.17),1.25),((-.82,0,.25),.85)]): bp.co=co;bp.radius=r;bp.handle_left_type=bp.handle_right_type='AUTO'
    c.materials.append(m);obj('nz',c,loc,(0,0,rot),s)
    h=bpy.data.curves.new('hd','CURVE');h.dimensions='3D';h.bevel_depth=.05;h.bevel_resolution=5;q=h.splines.new('BEZIER');q.bezier_points.add(2)
    for bp,co in zip(q.bezier_points,[(.44,0,.25),(.8,0,.3),(.47,0,.12)]): bp.co=co;bp.handle_left_type=bp.handle_right_type='AUTO'
    h.materials.append(m);obj('hh',h,loc,(0,0,rot),s)
    a=(loc[0]-.84*s*math.cos(rot),loc[1]-.84*s*math.sin(rot),loc[2]+.3*s);return a
def epictetus():
    W=stone('wall','#8a6a50','#54392a',.6,.95,.7,.06);w=mat('oak','#5a3820',.6);p=w.node_tree.nodes['Principled BSDF'];o=noise(w,2.2,10,.65,'Object',(.35,5,5));w.node_tree.links.new(ramp(w,o,[(.3,'#2e1a0f'),(.65,'#7a4e2b')]),p.inputs['Base Color']);bump(w,o,.3,.02)
    box(16,.4,9,W,(0,3,3.5),bev=0);box(.4,12,9,W,(6.2,0,3.5),bev=0)
    box(16,12,.3,W,(0,-2,-.15),bev=0)
    for i in range(3): box(7.2,.74,.16,w,(1.4,-.75+i*.76,1.5),(0,0,0),.02)
    te=mat('terra','#a9552d',.6);f=lamp(te,(1.75,-.35,1.58),rad(18),.85)
    glowvol((f[0],f[1],f[2]-.03),.62,.1,16);light('POINT',(f[0],f[1],f[2]+.3),(0,0,0),95,'#ff9a48',.06)
    c=mat('cr','#6b4526',.55);obj('cr',lathe('cr',[(.05,0),(.055,4.6)],c,20),(4.55,1.3,0),(rad(-17),rad(5),0));box(.9,.13,.13,c,(4.93,2.62,4.42),(rad(-17),rad(5),0),.05)
    ir=mat('iron','#4a4540',.4,1)
    for i in range(11):
        d=bpy.data.curves.new('l','CURVE');d.dimensions='3D';d.bevel_depth=.026;s=d.splines.new('BEZIER');s.bezier_points.add(3);s.use_cyclic_u=True
        for bp,co in zip(s.bezier_points,[(-.13,0,0),(0,.075,0),(.13,0,0),(0,-.075,0)]): bp.co=co;bp.handle_left_type=bp.handle_right_type='AUTO'
        d.materials.append(ir);obj('l',d,(2.75+i*.19,-.62+.12*math.sin(i*1.1),1.62),(rad(90*(i%2)),0,.35*math.cos(i*1.1)))
    ring=bpy.data.curves.new('r','CURVE');ring.dimensions='3D';ring.bevel_depth=.05;s=ring.splines.new('BEZIER');s.bezier_points.add(3)
    for bp,a in zip(s.bezier_points,[rad(25),rad(115),rad(215),rad(325)]): bp.co=(.34*math.cos(a),.34*math.sin(a),0);bp.handle_left_type=bp.handle_right_type='AUTO'
    ring.materials.append(ir);obj('r',ring,(2.4,-.72,1.64),(0,.1,1))
    scrollroll((3.5,.35,1.68),(rad(90),0,rad(70)));scrollroll((3.35,.55,1.68),(rad(90),0,rad(78)))
    flat('#22324e',.35);light('AREA',(-5,-3,6.5),(1,2,2),190,'#6f8fce',2.5);cam((.2,-5.4,2.75),(1.15,1,2.05),32,3.2,5.0)
def marcus():
    S=mat('snow','#dfe7f2',.7,Subsurface_Weight=.15);bump(S,noise(S,2,10,.65),.35,.06)
    hf=lambda x,y:1.3*(fbm(x/22+1,y/22,5)-.5)+.13*(fbm(x/2,y/2,4)-.5)+np.clip((y-120)/60,0,1)*-2.5
    grid('s',-120,120,-14,260,520,620,hf,S);drop=lambda x,y:float(hf(np.array([[x]],float),np.array([[y]],float))[0,0])
    T=mat('tent','#8a5a36',.9);IN=emis('in','#ff9a45',2.6)
    def tent(x,y,a,s):
        z=drop(x,y)-.1;e=obj('t',None,(x,y,z),(0,0,a),s);V=[(-1.6,-2.2,.9),(1.6,-2.2,.9),(1.6,2.2,.9),(-1.6,2.2,.9),(0,-2.2,2.9),(0,2.2,2.9),(-1.75,-2.2,0),(1.75,-2.2,0),(1.75,2.2,0),(-1.75,2.2,0)]
        o=obj('tt',mesh('tt',V,[(0,4,5,3),(1,2,5,4),(6,0,3,9),(1,7,8,2),(2,8,9,3),(2,3,5)],T));o.parent=e
        for q in(-1,1): o=obj('f',mesh('f',[(q*1.6,-2.2,.9),(0,-2.2,2.9),(q*.28,-2.2,0),(q*1.75,-2.2,0)],[(0,1,2,3)],T));o.parent=e
        o=obj('i',mesh('i',[(-1.4,1.6,0),(1.4,1.6,0),(1.4,1.6,1.2),(0,1.6,2.5),(-1.4,1.6,1.2)],[(0,1,2,3,4)],IN));o.parent=e
    for r in range(6):
        for k in range(9):
            if (r,k) in[(0,4)]: continue
            tent(-21+k*6.2+random.uniform(-.4,.4),17+r*9,random.uniform(-.08,.08),1.0)
    for x,y in [(-4.2,11.5),(-14,24),(9,31),(-3,42)]: z=drop(x,y);glowvol((x,y,z),2.0,.5,9,x);light('POINT',(x,y,z+1.3),(0,0,0),900,'#ff8a3a',.4)
    ml=mat('fir','#101c1c',.8);F=leaves('fir',[((lambda a,z:(1.9*(1-z)*(.6+.5*((z*9)%1))*math.cos(a),1.9*(1-z)*(.6+.5*((z*9)%1))*math.sin(a),z*9))(random.random()*6.28,random.random()**1.3)) for _ in range(5000)],.3,ml)
    for i in range(330): x=random.uniform(-120,120);y=random.uniform(84,118)+abs(x)*.1;obj('fir',F,(x,y,drop(x,y)),(0,0,i),random.uniform(.8,1.5))
    w=mat('oak','#5a3820',.5);box(3.3,1.5,.12,w,(2.75,1.2,1.75),(0,0,rad(-8)),.03)
    for a,b in [(-1.3,-.5),(1.3,-.5),(-1.3,.5),(1.3,.5)]: box(.11,.11,2.2,w,(2.75+a,1.2+b,.7),bev=.02)
    te=mat('bz','#a8692c',.3,1);f=lamp(te,(3.35,1.55,1.81),rad(150),.52);glowvol((f[0],f[1],f[2]-.02),.45,.07,20);light('POINT',(f[0]-.05,f[1]-.1,f[2]+.25),(0,0,0),60,'#ffa050',.06)
    wx=mat('wax','#26140e',.35);
    for k,(x,r) in enumerate([(1.95,0),(2.62,-4)]): box(.62,.86,.05,w,(x,1.0,1.84),(0,0,rad(-8+r)),.02);box(.5,.74,.02,wx,(x,1.0,1.865),(0,0,rad(-8+r)),0)
    obj('sty',lathe('st',[(.004,0),(.014,.1),(.014,.55),(.035,.6),(.035,.66)],te,16),(2.9,.72,1.9),(0,rad(90),rad(28)))
    stars(1300);grad('#56749c','#22406c','#070f22',.75);light('SUN',(-20,-14,24),(0,0,0),1.1,'#a9c4ff',1);haze('#3d5a86',420,('star','in','flame'));cam((-.2,-5.6,3.2),(1.1,12,2.35),27)
def sextus():
    M=marble('mar','#e9e2d6','#8d8f9a',.9,.3);B=mat('bz','#c08a42',.18,1);F=marble('fl','#3a4652','#1f2830',.5,.12)
    box(60,60,.4,F,(0,0,-.2),bev=0);box(3.0,1.6,.5,M,(1.2,0,.25),bev=.05);box(2.5,1.3,.35,M,(1.2,0,.67),bev=.04)
    obj('post',lathe('post',smoothprof([(.5,0),(.48,.08),(.15,.2),(.09,.5),(.13,.9),(.07,1.2),(.07,3.2),(.14,3.35),(.06,3.5),(.12,3.7),(.01,3.85)],8),B,64),(1.2,0,.84))
    box(4.6,.1,.16,B,(1.2,0,4.15),bev=.03);ba=[mat('dk','#15181d',.15,Coat_Weight=.6),mat('lt','#f4ede0',.25,Coat_Weight=.4)]
    for s,m in((-1,ba[0]),(1,ba[1])):
        x=1.2+s*2.2
        for a in range(3):
            t=a*2.094+.5;p=Vector((x+.78*math.cos(t),.78*math.sin(t),2.0));q=Vector((x,0,4.1));d=q-p;obj('str',lathe('st',[(.012,0),(.012,d.length)],B,8),p,d.to_track_quat('Z','Y').to_euler())
        obj('pan',lathe('pan',smoothprof([(.01,1.72),(.4,1.76),(.72,1.9),(.82,2.03)],8)+[(.79,2.03),(.68,1.93),(.38,1.8),(.01,1.76)],B,80),(x,0,0))
        obj('bl',lathe('bl',sphere(.42,40),m,64),(x,0,2.2));obj('fn',lathe('fn',sphere(.11),B,32),(x,0,4.25))
    w=stone('w','#55707c','#2c424e',.25,.9,.3,.05);box(60,.4,30,w,(0,9,10),bev=0)
    C=doric(11,.9,stone('c','#9fb0b4','#62767e',.5,.7))
    for x in(-9,-5,8,12): put_col(C,(x,6.5,0),11,.9,bpy.data.materials['c'])
    flat('#4a6878',.35);light('SPOT',(-9,-7,13),(1.5,1,2),14000,'#fff0d8',.5,spot_size=rad(38),spot_blend=.7);light('AREA',(9,-2,6),(1,0,2),350,'#7fb4d0',3);fog(.012,(40,20,16),(0,0,8),'#dfeaf0',.4);cam((.0,-9.4,2.9),(.15,0,2.6),33)
def plotinus():
    M=marble('mar','#d9dbe6','#7e84a0',.9,.3);F=marble('fl','#2b3355','#151a33',.5,.1);box(80,80,.4,F,(0,0,-.2),bev=0)
    X=1.9;O=emis('orb','#fff1cf',16);obj('orb',lathe('orb',sphere(.42,40),O,64),(X,0,5.35));light('POINT',(X,0,5.35),(0,0,0),1500,'#ffe2ae',.45)
    def basin(z,r): obj('bs',lathe('bs',smoothprof([(.16,z-.75),(.14,z-.45),(.3,z-.3),(r*.75,z-.12),(r,z+.1)],8)+[(r*.95,z+.11),(r*.7,z-.02),(.01,z-.06)],M,120),(X,0,0))
    def sheet(z0,z1,r,col,st,name):
        m=bpy.data.materials.new(name);t=m.node_tree;L=t.links;e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=hexc(col);tr=t.nodes.new('ShaderNodeBsdfTransparent');mx=t.nodes.new('ShaderNodeMixShader')
        n=noise(m,9,6,.6,'Object',(1,1,.07));q=ramp(m,n,[(.42,'#000000'),(.62,'#ffffff')]);mu=t.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=.8;L.new(q,mu.inputs[0]);e.inputs[1].default_value=st
        L.new(mu.outputs[0],mx.inputs[0]);L.new(tr.outputs[0],mx.inputs[1]);L.new(e.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],t.nodes['Material Output'].inputs[0])
        pr=[(r+.14*(1-(1-k/16)**2)+.02,z0+.1-(z0-z1)*(k/16)**1.6) for k in range(17)];obj('sh',lathe('sh',pr,m,160),(X,0,0))
        w=mat(name+'w','#101010',.03,Emission_Strength=st*.3);w.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=hexc(col);obj('w',lathe('w',[(.01,z0+.06),(r*.95,z0+.06)],w,80),(X,0,0))
    for z,r,z1,c,s in [(4.45,.78,3.1,'#ffe2a6',3.4),(3.0,1.55,1.55,'#a9c8ff',1.7),(1.45,2.6,.1,'#5f7fd8',.9)]: basin(z,r);sheet(z,z1,r,c,s,'s%d'%(z*10))
    obj('stem',lathe('stem',[(.5,0),(.34,.5),(.16,1.2),(.16,5.0)],M,48),(X,0,0));obj('pool',lathe('pool',[(4.3,0),(4.3,.32),(4.0,.32),(4.0,.1)],M,128),(X,0,0))
    sea(mat('wat','#0a1230',.04),3.9,.12,2.2,.3).location=(X,0,.05);C=doric(8.5,.6,M)
    for i in range(15):
        a=rad(-20+i*16);put_col(C,(X+10*math.cos(a),10*math.sin(a),0),8.5,.6,M)
    stars(1500);grad('#3d4f95','#1b2760','#070b22',.6);haze('#2c3c80',160,('star','orb','s44','s30','s14'));cam((-.9,-12.2,3.1),(.15,0,3.05),30)
X={'rome':-.1,'zeno':.15,'epictetus':.9,'marcus':.55,'sextus':.35,'plotinus':.55,'epicurus':-.1}
if __name__=='__main__':
    for a in sys.argv[4:]:
        reset();t=time.time();globals()[a]();render(f'{HERE}/out/{a}.png',int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),X.get(a,0));print('DONE',a,round(time.time()-t),flush=True)
