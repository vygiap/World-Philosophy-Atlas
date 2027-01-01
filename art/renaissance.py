"""Cảnh thời Phục hưng. Cách dùng: python renaissance.py RỘNG CAO SỐ_MẪU tên_cảnh ..."""
import sys,time
from medieval import *
def wood(name,a='#2e1a0f',b='#7a4e2b',st=(.35,5,5),rough=.5,sc=2.2):
    w=mat(name,b,rough);o=noise(w,sc,10,.65,'Object',st);w.node_tree.links.new(ramp(w,o,[(.3,a),(.65,b)]),w.node_tree.nodes['Principled BSDF'].inputs['Base Color']);bump(w,o,.3,.02);return w
def dropf(hf): return lambda x,y: float(hf(np.array([[x]],float),np.array([[y]],float))[0,0])
def roundarch(w): return lambda x: np.sqrt(np.maximum((w/2)**2-np.asarray(x)**2,0))
def checker(x0,x1,y0,y1,s,a,b,z=0,gap=.02):
    V=[[],[]];F=[[],[]]
    for i,x in enumerate(np.arange(x0,x1,s)):
        for j,y in enumerate(np.arange(y0,y1,s)):
            k=(i+j)%2;n=len(V[k]);V[k]+=[(x+gap,y+gap,z),(x+s-gap,y+gap,z),(x+s-gap,y+s-gap,z),(x+gap,y+s-gap,z)];F[k].append((n,n+1,n+2,n+3))
    for k,m in((0,a),(1,b)): obj('ck',mesh('ck',V[k],F[k],m))
def palazzo(x,y,w,d,h,rot,wall,trim,roof,dark,floors=3,bays=5,loggia=False):
    """Nhà thời Phục hưng: gờ tầng, cửa sổ vòm tròn, mái đua. Mặt trước nhìn về -y."""
    e=obj('pl',None,(x,y,0),(0,0,rot));P=lambda o:setattr(o,'parent',e);P(box(w,d,h,wall,(0,d/2,h/2),bev=0));fh=h/floors;bw=w/bays
    for i in range(1,floors+1): P(box(w+.5,d+.5,.35,trim,(0,d/2,i*fh),bev=.05))
    P(box(w+2.2,d+2.2,.35,trim,(0,d/2,h+.45),bev=.05));r=lathe('rf',[((w+2.4)*.72,0),(.01,2.2)],roof,4,smooth=False);o=obj('rf',r,(0,d/2,h+.6),(0,0,math.pi/4),(1,1,1));o.scale=(1,(d+2.4)/(w+2.4),1);o.rotation_euler=(0,0,0);P(o)
    o.data=mesh('hip',[(-w/2-1.2,-1.2,0),(w/2+1.2,-1.2,0),(w/2+1.2,d+1.2,0),(-w/2-1.2,d+1.2,0),(-w/4,d/2,2.6),(w/4,d/2,2.6)],[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4)],roof)
    for f in range(floors):
        for b_ in range(bays):
            bx=-w/2+bw*(b_+.5);z=f*fh;ww=bw*(.62 if f==0 and loggia else .36);sp=fh*(.5 if f==0 and loggia else .55);z0=0 if f==0 and loggia else fh*.24
            d_=lancet(ww,sp,z0,dark,1.0);o=obj('wd',d_,(bx,-.03,z));P(o)
            t=archrib(ww+.16,sp,.1,trim,-.05,bx,1.0);t.location=(bx,-.05,z);P(t)
            for q in(-1,1): P(box(.18,.18,sp-z0,trim,(bx+q*(ww/2+.08),-.05,z+z0+(sp-z0)/2),bev=.02))
            if not(f==0 and loggia): P(box(ww+.6,.35,.16,trim,(bx,-.12,z+z0),bev=.03))
    return e
def florence():
    A=stone('gs','#e2d0b0','#c3ab86',.6,.5,.15,.01);B=stone('gd','#b5674a','#8e4a34',.6,.5,.15,.01);obj('nen',mesh('nen',[(-200,-60,-.03),(200,-60,-.03),(200,400,-.03),(-200,400,-.03)],[(0,1,2,3)],stone('v','#8c7a66','#6d5c4a',.5,.8,.2,.01)));checker(-32,32.1,-16,92,4,A,B)
    T=stone('gờ','#e6d8be','#c2ae8c',.6,.7,.25,.02);R_=stone('mai','#b65a38','#8a3c22',.5,.85,.4,.05);D=mat('toi','#2a2a30',.25)
    W=[stone('w%d'%i,a,b,.4,.9,.25,.03) for i,(a,b) in enumerate([('#e0b98a','#c49a68'),('#d99a74','#b67853'),('#ead9ba','#cbb48d'),('#c9a57e','#a7825b')])]
    for i,(y,w,h,f,b_,l) in enumerate([(0,20,17,3,6,True),(23,16,14,3,5,False),(42,18,19,3,5,True),(63,16,15,3,5,False)]):
        palazzo(-21,y+w/2,w,13,h,math.pi/2,W[i%4],T,R_,D,f,b_,l)
        palazzo(25,y+w/2+2,w,13,h*(.92 if i%2 else 1.05),-math.pi/2,W[(i+2)%4],T,R_,D,f,b_,not l)
    # nhà thờ vòm kiểu Brunelleschi
    X,Y=3.5,118;seg=8;oct=lambda t,z:1/math.cos(((t+math.pi/8)%(math.pi/4))-math.pi/8)*.96
    obj('tr',lathe('tr',[(15,0),(15,30),(15.6,30.4),(15.6,31.2),(15,31.4),(14.4,31.4),(14.4,36),(15,36.3),(15,37)],W[2],96,oct,False),(X,Y,0))
    pr=[(14.6*math.cos(a)**.9 if a<1.5 else 1.8,37+23*math.sin(a)) for a in np.linspace(0,1.42,18)];obj('dm',lathe('dm',pr,R_,96,oct),(X,Y,0))
    for k in range(8):
        a=math.pi/8+k*math.pi/4;tube([(X+r*1.03*math.cos(a),Y+r*1.03*math.sin(a),z) for r,z in pr],.42,T)
        b=k*math.pi/4;c=Vector((X+14.5*math.cos(b),Y+14.5*math.sin(b),33.7));o=obj('oc',lathe('oc',[(2.0,-.2),(2.0,.25),(1.5,.25)],T,40),c,(0,rad(90),b));o=obj('od',lathe('od',[(1.5,.1),(.01,.1)],D,40),c,(0,rad(90),b))
    obj('ln',lathe('ln',[(2.6,58),(2.6,59),(1.5,59.2),(1.5,64),(2.2,64.4),(1.4,65),(.2,68.5),(.01,68.5)],T,8,smooth=False),(X,Y,0));obj('qb',lathe('qb',sphere(.9),mat('vg','#d9a63a',.25,1),32),(X,Y,69.3))
    palazzo(X,Y-26,26,22,24,0,W[2],T,R_,D,2,5,True);c=box(8.2,8.2,62,W[2],(X+21,Y-8,31),bev=.05)
    for z in(14,26,38,50,62): box(9,9,.6,T,(X+21,Y-8,z),bev=.08)
    for z in(40,52):
        for q in(-1.6,1.6): obj('lw',lancet(1.6,z+6,z,D,1.1),(X+21+q,Y-12.15,0))
    # bệ tượng và bồn nước ở giữa quảng trường
    obj('be',lathe('be',[(3.3,0),(3.3,.3),(2.9,.3),(2.9,.6),(1.2,.6),(1.1,2.9),(1.4,3.1),(1.4,3.4),(.01,3.4)],T,8,smooth=False),(7.5,20,0));o=obj('qu',lathe('qu',sphere(1.1),mat('dg','#7d6a3a',.35,1),48),(7.5,20,4.5))
    for x,y in [(-8,9),(-6,31),(12,34),(1,55)]: card((x,y,0),1.85,0)
    cy=cypress(mat('cy','#26351b',.6))
    for i in range(16): obj('cy',cy,(-90+i*13,165+(i*37%23),0),(0,0,i),2.3)
    I=stone('doi','#93a08c','#748070',.02,.95,.2,1);grid('far',-700,700,260,700,300,100,lambda x,y:-10+110*np.maximum(fbm(x/170+3,y/170,6)-.3,0)*1.4,I)
    sky(24,-60,.22,1,1.3,clouds=(2.6,.2,0),cover=.5);sun(28,-118,7,'#ffd39a',.6);haze('#d9cdbb',800);cam((-3.2,-15,2.6),(.1,40,11.2),24)
def pico():
    G=stone('co','#8a9a58','#5f6c38',.3,.95,.6,.12);hf=lambda x,y: 1.2*(fbm(x/16+2,y/16,5)-.5)+4.5*np.exp(-(((x-4)/9)**2+((y-9)/8)**2))
    grid('g',-90,90,-12,160,520,460,hf,G);d=dropf(hf);w=wood('thang','#8a5a30','#d9a560',(5,5,.3),.5);X0,Y0=3.7,8.0;z0=d(X0,Y0);top=Vector((X0+.6,Y0+30,z0+64));b=Vector((X0,Y0,z0-.3))
    for q in(-1,1): 
        dv=(top-b);o=obj('ray',lathe('r',[(.11,0),(.07,dv.length)],w,12),b+Vector((q*.85,0,0)),(dv+Vector((-q*.45,0,0))).to_track_quat('Z','Y').to_euler())
    for i in range(95):
        t=(i+1)/96;p=b.lerp(top,t);wd=.85-.45*t;o=obj('bac',lathe('bc',[(.06,-wd),(.06,wd)],w,10),p,(0,rad(90),0))
    ml=mat('la','#55702f',.6);mt=mat('th','#5b4331',.9);O=olive(ml,mt,12000,2.2,'o');cy=cypress(mat('cy','#2c4422',.7))
    for i,(x,y,s) in enumerate([(-9,22,1.2),(-15,32,1.3),(16,24,1.3),(22,38,1.4),(-4,48,1.2),(-26,52,1.5)]):
        for o in O: obj('o',o,(x,y,d(x,y)-.1),(0,0,i),s)
    for i in range(34): x=random.uniform(-80,80);y=random.uniform(60,150);obj('cy',cy,(x,y,d(x,y)-.2),(0,0,i),random.uniform(.8,1.4))
    gr=mat('gr','#93a052',.8);fl=[mat('f%d'%i,c,.6) for i,c in enumerate(['#d8452f','#f0e6c8','#e0b030'])]
    a=np.stack([np.random.uniform(-16,20,30000),np.random.uniform(-8,22,30000)],1);z=hf(a[:,0],a[:,1]);obj('gr',leaves('gr',np.column_stack([a,z+.05+.14*np.random.rand(len(a))]),.1,gr))
    for m in fl: a=np.stack([np.random.uniform(-12,16,420),np.random.uniform(-7,18,420)],1);obj('fl',leaves('fl',np.column_stack([a,hf(a[:,0],a[:,1])+.24]),.07,m))
    card((X0-2.3,Y0-1.2,d(X0-2.3,Y0-1.2)-.05),1.75,0);I=stone('doi','#8e9db0','#6f7f94',.02,.95,.2,1);grid('far',-900,900,300,900,300,100,lambda x,y:-10+190*np.maximum(fbm(x/230+6,y/220,7,True)-.45,0)*1.6,I)
    sky(10,-20,.24,1,1.8,clouds=(.9,2.9,0),cover=.4,ctint='#ffdcb4',cst=1.7);sun(13,-35,6.5,'#ffbd7a',.8);haze('#e8c6a2',520);light('AREA',(-6,-8,10),(3,8,4),900,'#cfe0ff',6);cam((-1.2,-9.5,2.6),(1.6,14,10.2),22)
def machiavelli():
    R_=stone('da','#8b8378','#5f594f',.35,.9,.7,.15);hf=lambda x,y:np.where(x>0,1,1)*(-2.2+5.4/(1+np.exp(-(x-7-.06*y+2*np.sin(y/17))*1.3))+7/(1+np.exp((x+19+.1*y)*.5)))+1.3*(fbm(x/9,y/9,6)-.5)
    G=stone('co','#66703f','#454c2a',.3,.95,.6,.15);grid('g',-70,80,-16,220,420,560,hf,G);d=dropf(hf)
    wt=mat('lu','#4b4538',.12,Specular_IOR_Level=.6);p=wt.node_tree.nodes['Principled BSDF'];o=noise(wt,.55,12,.7,'Object',(1.6,.5,1));wt.node_tree.links.new(ramp(wt,o,[(.45,'#4a4335'),(.6,'#7a6f58'),(.72,'#e6dfcc')]),p.inputs['Base Color'])
    wf=lambda x,y:.0+.75*(fbm(x/3.2,y/6,7)-.5)+.55*np.sin(x/2.3+y/3.1+2*fbm(x/8,y/8,3))*.5;grid('nuoc',-40,14,-16,200,520,900,wf,wt)
    S=stone('ke','#b39d7e','#86725a',.6,.9,.5,.05)
    for j in range(46):
        y=-12+j*2.35
        for k in range(4):
            x=5.6+.06*y-2*math.sin(y/17)+k*.45;box(1.15,2.25,.78,S,(x+random.gauss(0,.03),y+(k%2)*1.1,-.35+k*.76),(0,0,random.gauss(.06,.02)),.07)
    w=wood('coc','#3a2615','#7a5734',(5,5,.4),.8)
    for j in range(18): y=-9+j*3.1;x=3.9+.06*y-2*math.sin(y/17);obj('coc',lathe('c',[(.2,-3),(.18,2.0),(.05,2.5)],w,12),(x,y,-.2),(random.gauss(0,.05),random.gauss(0,.05),0))
    for i in range(22): x=random.uniform(-16,2);y=random.uniform(0,60);box(random.uniform(1.5,5),.24,.2,w,(x,y,.3),(random.gauss(0,.15),random.gauss(0,.12),random.uniform(0,3)),.03)
    WL=[stone('t%d'%i,a,b,.4,.9,.25,.03) for i,(a,b) in enumerate([('#d6b48c','#b08a62'),('#c9a080','#a27a5a'),('#ded0b4','#b8a684')])];rf=stone('mai','#a8532f','#7c3a22',.5,.85,.4,.05);D=mat('toi','#241f1c',.4);T=stone('gio','#d9c8a8','#b39f7c',.6,.8,.2,.02)
    for i in range(36):
        y=random.uniform(50,130);x=random.uniform(18,62)+.06*y;s=random.uniform(5,10);h=random.uniform(6,13);palazzo(x,y,s,s,h,random.choice([0,-.3,.2]),WL[i%3],T,rf,D,2,3)
    for x,y,h in [(27,62,30),(38,80,38),(50,70,26)]: box(4,4,h,WL[1],(x,y,h/2+2),bev=.05);box(5,5,1.2,T,(x,y,h+2),bev=.05)
    ml=mat('la','#4a5a2c',.7);mt=mat('th','#4a382a',.9);O=olive(ml,mt,10000,2.2,'o')
    for i in range(18): x=random.choice([random.uniform(12,20),random.uniform(-45,-25)]);y=random.uniform(8,80);[obj('o',o,(x+.06*y,y,d(x+.06*y,y)-.2),(.0,.06,i),random.uniform(1,1.7)) for o in O]
    sky(9,40,.1,1,3.5,clouds=(3.3,1.7,0),cover=.3,ctint='#6f7684',cst=.5);sun(24,62,4.2,'#ffd6a0',1.5);haze('#8d9096',330);cam((-3.6,-13,5.6),(1.9,22,3.1),25)
def bust_page(w,h,mt,ink,loc,rot):
    """Tờ in phơi trên dây."""
    e=obj('to',None,loc,rot);n=10;v=[];f=[]
    for i in range(n+1):
        t=i/n;yy=.05*math.sin(t*5);v+=[(-w/2,yy,-h*t),(w/2,yy*.6,-h*t)]
        if i: k=2*i;f.append((k-2,k-1,k+1,k))
    o=obj('p',mesh('p',v,f,mt,True));o.parent=e
    for c in(-1,1):
        for i in range(17):
            z=-.12-i*(h-.22)/17;yy=.05*math.sin(-z/h*5);ww=w*.37*(1 if i%6!=5 else .55)
            for s in(-1,1): o=box(ww,.002,.016,ink,(c*w*.22-(w*.37-ww)/2,yy*(1-.2*(c+1)/2)+s*.012,z),bev=0);o.parent=e
def erasmus():
    W=stone('tuong','#d8c3a0','#b09a76',.4,.95,.4,.04);w=wood('go');wd=wood('go2','#4a2e18','#98673a');F=wood('san','#4a3320','#8a6540',(.5,4,4),.5)
    box(24,.5,9,W,(0,5,4.5),bev=0);box(.5,18,9,W,(8.6,-3,4.5),bev=0);box(26,18,.3,F,(0,-3,-.15),bev=0)
    for i in range(12): box(.35,13,.4,w,(-10+i*2,-1,6.9),bev=.03)
    box(26,18,.2,wd,(0,-3,7.15),bev=0)
    for x in(-3.2,.4): box(2.2,.2,3.2,emis('tr%d'%x,'#dbe9ff',3.5),(x,4.8,3.6),bev=0);[box(.1,.3,3.2,w,(x+q,4.65,3.6),bev=.01) for q in(-1.1,-.37,.37,1.1)];[box(2.3,.3,.1,w,(x,4.65,z),bev=.01) for z in(2,2.8,3.6,4.4,5.2)];light('AREA',(x,4.3,3.7),(x+1.5,-2,1),240,'#dfeaff',2.2)
    # máy in
    X,Y=3.1,.6
    for q in(-1,1): box(.42,.5,5.4,wd,(X+q*1.35,Y,2.7),bev=.05);box(.6,2.4,.32,wd,(X+q*1.35,Y,.16),bev=.05)
    box(3.5,.6,.55,wd,(X,Y,5.35),bev=.06);box(2.9,.55,.6,wd,(X,Y,4.0),bev=.05);box(2.7,.5,.3,wd,(X,Y,1.05),bev=.03)
    M=mat('sat','#4a4540',.35,1);obj('vit',lathe('v',[(.17+.03*(i%2),2.55+i*.055) for i in range(30)],M,32),(X,Y,0));box(1.5,1.1,.24,wd,(X,Y-.05,2.42),bev=.04);obj('hop',lathe('h',[(.3,2.95),(.3,3.5)],wd,24),(X,Y,0))
    o=obj('can',lathe('cn',[(.06,-.3),(.07,1.2),(.05,2.3),(.085,2.45),(.01,2.5)],wd,16),(X,Y-.1,3.22),(rad(84),0,rad(-38)))
    box(1.7,4.4,.16,wd,(X,Y-.9,1.32),bev=.03)
    for q in(-1,1): box(.14,4.4,.14,wd,(X+q*.72,Y-.9,1.45),bev=.02)
    for y in(-2.9,1.0): box(.18,.18,1.25,wd,(X-.7,Y+y,.62),bev=.02);box(.18,.18,1.25,wd,(X+.7,Y+y,.62),bev=.02)
    pp=mat('giay','#f2e6c8',.85,Transmission_Weight=0);ink=mat('muc','#231a14',.8);box(1.2,1.6,.05,mat('chu','#55504a',.35,1),(X,Y-1.9,1.5),bev=.01)
    for c in(-1,1):
        for i in range(18): box(.42,.03,.02,mat('ck','#8a847a',.3,1) if 'ck' not in bpy.data.materials else bpy.data.materials['ck'],(X+c*.27,Y-1.2-i*.078,1.535),bev=0)
    for r,(y,z) in enumerate([(-.5,5.7),(1.6,5.9)]):
        tube([(-9,y,z),(8.3,y,z)],.015,ink)
        for i in range(12 if r else 7): bust_page(.95,1.35,pp,ink,(-6.6+i*1.18,y,z),(random.gauss(0,.06),0,random.gauss(0,.12)))
    # bàn sách bên phải
    box(2.3,1.5,.12,wd,(6.5,-2.1,1.5),bev=.02)
    for a in(-1,1):
        for b in(-.6,.6): box(.14,.14,1.5,wd,(6.5+a,-2.1+b,.75),bev=.02)
    cv=['#5e1f1a','#23405e','#5b4a24','#2f4a33'];z=1.56
    for i in range(6): r=random.gauss(0,.12);t=random.uniform(.13,.22);box(.8,1.05,t-.04,pp,(6.75,-2.0,z+t/2),(0,0,r),.005);[box(.86,1.1,.025,mat('b%d%d'%(i,q),cv[i%4],.6),(6.75,-2.0,z+.012+q*(t-.025)),(0,0,r),.005) for q in(0,1)];box(.04,1.1,t,mat('bb%d'%i,cv[i%4],.6),(6.75-.42*math.cos(r),-2.0-.42*math.sin(r),z+t/2),(0,0,r),.01);z+=t
    for i in range(5): box(.9,1.25,.05,pp,(5.85,-2.2,1.6+i*.05),(0,0,random.gauss(0,.05)),.005)
    for b_ in(0,1): obj('ba',lathe('ba',smoothprof([(.01,-.1),(.26,-.05),(.3,.1),(.15,.25),(.05,.3),(.045,.75),(.01,.78)],6),mat('da%d'%b_,'#2a1c14',.6),32),(4.4+b_*.5,-1.3+b_*.2,1.56) if 0 else (X-.1+b_*.0-1.9,Y-2.3+b_*.5,.3),(rad(160*b_),.2,b_))
    flat('#5a6a88',.3);light('AREA',(-6,-8,6.5),(3,0,2),420,'#ffdcb0',4);light('SPOT',(-3,-6,7),(3.4,-.6,2),900,'#ffe2ba',.4,spot_size=rad(50),spot_blend=.7);cam((-.9,-8.6,2.9),(1.0,1,3.05),26)
def copernicus():
    W=stone('tuong','#6d6a78','#45434f',.5,.95,.5,.05);B=mat('dong','#c8953f',.18,1);w=wood('go');F=wood('san','#2e2016','#6a4a2e',(.5,4,4),.35)
    box(40,20,.3,F,(0,0,-.15),bev=0);X,Y,Z=3.0,0,3.1
    # cửa vòm mở ra trời đêm
    for x0,x1 in[(-14,-3.6),(4.9,7.4),(15,22)]: box(x1-x0,.9,11,W,((x0+x1)/2,6,5.5),bev=.02)
    obj('aw',archwall(8.5,0,4.2,11,.9,W,1.0),(.65,6,0));obj('aw',archwall(7.6,0,4.2,11,.9,W,1.0),(11.2,6,0));archrib(8.5,4.2,.16,W,5.5,.65,1.0);box(40,.9,1.1,W,(0,6,.55),bev=.03)
    O=emis('mt','#ffd98a',14);obj('mt',lathe('mt',sphere(.44,40),O,64),(X,Y,Z));light('POINT',(X,Y,Z),(0,0,0),620,'#ffc46a',.45)
    rs=[(1.0,.085,'#a59a8c'),(1.55,.13,'#e0c48a'),(2.15,.15,'#3f7fb0'),(2.75,.11,'#b5532f'),(3.6,.3,'#d0a878'),(4.4,.25,'#d9c48a')]
    for i,(r,s,c) in enumerate(rs):
        tl=(rad(9+i*1.6),rad(-5+i*1.2),0);o=tube([(r*math.cos(a),r*math.sin(a),0) for a in np.linspace(0,2*math.pi,160)],.026,B);o.location=(X,Y,Z);o.rotation_euler=tl
        a=[-.4,2.6,-1.0,.7,-2.35,-.55][i];from mathutils import Euler;p=Vector((r*math.cos(a),r*math.sin(a),0));p.rotate(Euler(tl));m=mat('ht%d'%i,c,.45);obj('ht',lathe('h',sphere(s,24),m,40),Vector((X,Y,Z))+p)
        if i==2: q=tube([(.32*math.cos(t),.32*math.sin(t),0) for t in np.linspace(0,2*math.pi,60)],.012,B);q.location=Vector((X,Y,Z))+p;obj('tr',lathe('t',sphere(.045,12),mat('tg','#e8e4da',.6),20),Vector((X,Y,Z))+p+Vector((.3,-.1,0)))
        if i==5: q=obj('vn',lathe('vn',[(.34,-.005),(.5,-.005),(.5,.005),(.34,.005)],B,64),Vector((X,Y,Z))+p,(.4,.2,0))
    for t in(0,math.pi/2): q=tube([(4.75*math.cos(a),0,4.75*math.sin(a)*.0+0) for a in(0,0.01)],.001,B)
    obj('tru',lathe('tru',smoothprof([(1.15,0),(1.1,.12),(.4,.3),(.14,.6),(.2,1.1),(.1,1.5),(.07,2.66)],8),B,64),(X,Y,0))
    box(2.9,1.5,.12,w,(-2.5,1.2,1.5),(0,0,.25),.02)
    for a in(-1.2,1.2):
        for b in(-.55,.55): c=math.cos(.25);s=math.sin(.25);box(.13,.13,1.5,w,(-2.5+a*c-b*s,1.2+a*s+b*c,.75),(0,0,.25),.02)
    codex((-2.4,1.1,1.57),.25,.95);candle((-3.45,1.35,1.56),.42,.05,26)
    stars(2200);grad('#4a5e98','#1c2b66','#070c22',.6);light('AREA',(-5,-6,7),(1,2,2),160,'#7f98d8',3);haze('#26345f',240,('star','mt','flame'));cam((-1.3,-9.6,3.5),(.55,1,3.05),28)
def montaigne():
    W=stone('tuong','#d9c6a6','#b29c78',.4,.95,.45,.05);w=wood('go');wd=wood('go2','#4a2e18','#98673a',(4,4,.5));F=stone('gach','#b07850','#8a5636',.7,.6,.3,.02);box(30,30,.3,F,(0,0,-.15),bev=0)
    Rr=6.6;X,Y=.6,0
    rf=lambda t,z:1;n=120;V=[];Fc=[];gaps=[(rad(48),rad(63)),(rad(118),rad(133))]
    for i in range(n):
        t0,t1=2*math.pi*i/n,2*math.pi*(i+1)/n;tm=(t0+t1)/2
        if rad(228)<tm<rad(318): continue
        g=any(a<tm<b for a,b in gaps)
        for z0,z1 in([(0,2.3),(4.6,8)] if g else[(0,8)]): k=len(V);V+=[(X+Rr*math.cos(t),Y+Rr*math.sin(t),z) for t,z in((t0,z0),(t1,z0),(t1,z1),(t0,z1))];Fc.append((k+3,k+2,k+1,k))
    obj('tw',mesh('tw',V,Fc,W,True))
    cv=[mat('s%d'%i,c,.65) for i,c in enumerate(['#6a2420','#7a5a30','#2f4a5a','#3c5238','#8c6a42','#51301e','#b09a70'])]
    G=[([],[]) for _ in cv]
    def bk(c,t,r0,r1,wd_,z,h):
        v,f=G[c];k=len(v);ct,st=math.cos(t),math.sin(t)
        for r in(r0,r1):
            for a,z_ in((-wd_/2,z),(wd_/2,z),(wd_/2,z+h),(-wd_/2,z+h)): v.append((X+r*ct-a*st,Y+r*st+a*ct,z_))
        f+=[(k,k+1,k+2,k+3),(k+3,k+2,k+6,k+7),(k,k+4,k+5,k+1),(k,k+3,k+7,k+4),(k+1,k+5,k+6,k+2)]
    for a0,a1 in[(-8,46),(65,116),(135,196)]:
        for z in(.25,1.15,2.05,2.95,3.85,4.75):
            p=[(X+(Rr-.35)*math.cos(rad(a)),Y+(Rr-.35)*math.sin(rad(a))) for a in np.linspace(a0,a1,30)]
            v=[];f=[]
            for i,a in enumerate(np.linspace(rad(a0),rad(a1),30)):
                for r in(Rr-.72,Rr): 
                    for h in(0,.07): v.append((X+r*math.cos(a),Y+r*math.sin(a),z+h))
                if i: k=4*i;f+=[(k-4,k,k+1,k-3),(k-3,k+1,k+3,k-1),(k-4,k-2,k+2,k)]
            obj('ke',mesh('ke',v,f,wd))
            if z>4.5: continue
            t=rad(a0)+.02
            while t<rad(a1)-.03:
                wb=random.uniform(.06,.16)
                if random.random()<.07: t+=random.uniform(.03,.07);continue
                bk(random.randrange(7),t,Rr-.66+random.uniform(0,.06),Rr-.1,wb*.93,z+.07,random.uniform(.5,.76));t+=wb/(Rr-.6)
        for a in np.linspace(a0,a1,5): box(.5,.08,4.9,wd,(X+(Rr-.42)*math.cos(rad(a)),Y+(Rr-.42)*math.sin(rad(a)),2.6),(0,0,rad(a)),.01)
    for (v,f),m in zip(G,cv): obj('sach',mesh('sach',v,f,m))
    for i in range(9): box(.34,16,.42,w,(X-6.4+i*1.6,Y,6.5),bev=.03)
    box(16,16,.15,wd,(X,Y,6.85),bev=0)
    for a in(55.5,125.5): t=rad(a);light('AREA',(X+(Rr+.4)*math.cos(t),Y+(Rr+.4)*math.sin(t),3.9),(X,Y-1,1),520,'#fff0cf',1.6);beam((X+(Rr-.1)*math.cos(t),Y+(Rr-.1)*math.sin(t),3.9),(X+1.2*math.cos(t)+.8,Y+.4,.1),1.3,1.9,'#ffe9be',.16);e=box(1.8,.05,2.4,emis('tr%d'%a,'#eaf2ff',5),(X+(Rr+.3)*math.cos(t),Y+(Rr+.3)*math.sin(t),3.45),(0,0,t-math.pi/2),0)
    box(3.3,1.6,.14,wd,(2.9,.2,1.5),(0,0,-.12),.03)
    for a in(-1.4,1.4):
        for b in(-.6,.6): box(.16,.16,1.45,wd,(2.9+a+.12*b,.2+b-.12*a,.72),(0,0,-.12),.03)
    codex((2.5,.05,1.58),-.1,1.05);c=mat('long','#f2ead8',.7);ik=mat('sg','#2a1d14',.3);obj('ik',lathe('ik',smoothprof([(.12,0),(.14,.1),(.1,.2),(.07,.24)],5)+[(.05,.24),(.05,.1)],ik,32),(3.75,-.1,1.57))
    v=[];f=[]
    for i in range(21):
        t=i/20;wq=.07*math.sin(math.pi*min(1,.15+t*.95))**.6;z=.2+t*.95;xx=.25*t*t;k=len(v);v+=[(xx-wq,0,z),(xx,.012,z+.02),(xx+wq*.7,0,z)]
        if i: f+=[(k-3,k-2,k+1,k),(k-2,k-1,k+2,k+1)]
    obj('q',mesh('q',v,f,c,True),(3.75,-.1,1.57),(rad(8),rad(8),.3))
    for i in range(3): r=random.gauss(.2,.15);box(.7,.95,.16,mat('pgg%d'%i,'#e6d5ab',.9),(4.05,.55,1.66+i*.19),(0,0,r),.01);[box(.75,1.0,.02,cv[i*2],(4.05,.55,1.58+i*.19+q*.17),(0,0,r),.005) for q in(0,1)]
    obj('ghe',lathe('g',[(.01,.92),(.5,.92),(.52,.98),(.5,1.03),(.01,1.03)],wd,48),(1.9,-1.5,0));[obj('ch',lathe('c',[(.05,0),(.045,.95)],wd,12),(1.9+.35*math.cos(t),-1.5+.35*math.sin(t),0)) for t in(.5,2.6,4.7)]
    flat('#5a6680',.3);light('AREA',(-4,-7,6),(2,1,2),330,'#ffdcb0',4);haze('#6a5844',90,('tr55.5','tr125.5','beam'));cam((-.7,-8.2,3.0),(1.2,1,2.75),24)
X={'florence':-.1,'pico':.1,'machiavelli':.35,'erasmus':.3,'copernicus':.45,'montaigne':.45}
if __name__=='__main__':
    for a in sys.argv[4:]:
        reset();t=time.time();globals()[a]();render(f'{HERE}/out/{a}.png',int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),X.get(a,0),bounces=8);print('DONE',a,round(time.time()-t),flush=True)
