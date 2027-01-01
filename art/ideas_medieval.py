"""Cảnh tư tưởng Trung cổ. python ideas_medieval.py RỘNG CAO SỐ_MẪU tên ..."""
from cast import *
import cast
globals().update({k:v for k,v in vars(cast).items() if not k.startswith('__')})
def augustine():
    F=stone('san','#8f6b46','#6b4c30',.6,.7,.3,.03);box(60,40,.3,F,(0,16,-.15),bev=0)
    for i in range(26): box(.03,40,.02,mat('khe','#3a271a',1),(-13+i*1.05,16,.005),bev=0)
    wd=mat('thanh','#b98d56',.8)
    def flat_(pts,c,x,y,rot=0,s=1,th=.06,add=()):
        e=obj('ph',None,(x,y,0),(0,0,rot),s);cu=bpy.data.curves.new('f','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=th/2;sp=cu.splines.new('POLY');sp.points.add(len(pts)-1)
        for a,(u,v) in zip(sp.points,pts): a.co=(u,v,0,1)
        sp.use_cyclic_u=True;cu.materials.append(mat('p'+c,c,.9));o=[obj('f',cu,(0,0,0),(rad(90),0,0)),tube([(0,.05,1.4),(0,1.3,.03)],.045,wd),tube([(0,.05,.1),(0,1.3,.03)],.045,wd)]+list(add)
        for q in o: q.parent=e
    T=lambda w,h,k=5:[(w*.5*math.cos(t)*(1+.12*math.sin(k*t)),h+w*.55*math.sin(t)*(1+.12*math.sin(k*t))) for t in np.linspace(-math.pi/2+.2,math.pi*1.5-.2,60)]+[(-.14,.0),(.14,0)]
    flat_(T(2.5,2.9),'#5f8a4a',-5.0,10.2,rad(18));flat_(T(2.1,2.4,6),'#7fa05a',-3.3,13,rad(8),1.1);flat_(T(2.6,3.1),'#5f8a4a',6.3,12.4,rad(-20),1.1)
    hs=lambda:[(-1.5,0),(1.5,0),(1.5,2.1),(1.9,2.1),(0,3.6),(-1.9,2.1),(-1.5,2.1)];flat_(hs(),'#e2c48e',4.1,10.6,rad(-14),1.05,add=[box(.6,.02,1.2,mat('cua','#7c3a24',.9),(0,-.05,.6),bev=0),box(.5,.02,.5,mat('cs','#5f8fa8',.9),(-.9,-.05,1.3),bev=0),box(.5,.02,.5,mat('cs','#5f8fa8',.9),(.9,-.05,1.3),bev=0)])
    flat_([(-7,0),(-5,2.2),(-3.6,1.3),(-1.4,3.6),(.6,1.9),(2.4,3.1),(5,1.2),(7,0)],'#8fa3b8',0,17,0,1.3)
    flat_([(1.0*math.cos(t)*(1 if k%2 else 1.28),1.0*math.sin(t)*(1 if k%2 else 1.28)+6.4) for k,t in enumerate(np.linspace(0,6.283,33)[:-1])],'#f0b73c',-1.2,16.2)
    tube([(-1.2,16.2,7.4),(-1.2,16.2,14)],.015,mat('day','#d8c8a8',.9))
    for x,y,z in((1.9,15.5,6.6),(-5.0,15.5,6.9)): flat_([(x0*1.0,z+y0) for x0,y0 in [(1.1*math.cos(t)+.25*math.cos(3*t),.5*math.sin(t)+.12*math.sin(5*t)) for t in np.linspace(0,6.283,40)[:-1]]],'#f2efe6',x,y);tube([(x,y,z+.4),(x,y,14)],.012,mat('day','#d8c8a8',.9))
    flat_([(-.34,0),(.34,0),(.26,1.2),(.3,1.45),(.13,1.58),(.15,1.85),(0,1.97),(-.15,1.85),(-.13,1.58),(-.3,1.45),(-.26,1.2)],'#a86a7a',-1.9,9.6,rad(14));flat_([(-.34,0),(.34,0),(.26,1.2),(.3,1.45),(.13,1.58),(.15,1.85),(0,1.97),(-.15,1.85),(-.13,1.58),(-.3,1.45),(-.26,1.2)],'#6a7aa8',2.35,9.0,rad(-22))
    robe((.55,8.0,0),rad(172),1.2,'#6a1f2c','#e0b04a','#4a3a30',arm=(.28,.22,1.15),skin='#a8714a');book(.6,7.0,0,.9,'#3f4f7c',rad(15))
    light('SPOT',(-2.2,-1.5,9),(.55,8.2,.6),3000,'#ffe0b0',.25,spot_size=rad(21),spot_blend=.25);light('AREA',(-8,2,8),(0,13,2),520,'#ffcf9a',4);light('AREA',(8,2,8),(2,13,2),300,'#a9bff0',5)
    box(70,.2,30,mat('rem','#2a1a30',.95),(0,21,10),bev=0);flat('#3a3048',.45);cam((-.3,-4.8,3.3),(.35,10,2.35),27)
def avicenna():
    X,Y,Z=.9,10,3.2;e=robe((X-1.25,Y,Z),rad(0),1.55,'#f0e6d2','#2f6f9a','#1f1814',skin='#a8714a',arm=(.75,.05,1.35));bpy.context.view_layer.update();S=2.05;e.matrix_world=Matrix(((0,0,S,X-1.95),(-.35*S,-.94*S,0,Y),(.94*S,-.35*S,0,Z),(0,0,0,1)))
    b=ring(0,0,0,.125,.03,mat('bang','#b3282d',.8));b.parent=e;b.location=(0,0,1.745)
    r=R(5);g=emis('hon','#ffe0a0',18);obj('hon',lathe('hon',sphere(.10,14),g,18),(X+.65,Y-.66,Z-.13));light('POINT',(X+.5,Y-1.1,Z),(0,0,0),90,'#ffd89a',.2)
    for i,(q,a) in enumerate(((2.6,.9),(3.3,.55),(4.1,.3))): o=ring(0,0,0,q,.014,emis('vg%d'%i,'#9fc4e8',a*1.6));o.location=(X,Y+1,Z);o.rotation_euler=(rad(90),0,0)
    st=mat('manh','#3f5f86',.5,.1);co=[mat('m%d'%i,c,.4) for i,c in enumerate(('#2f6f9a','#d8b45c','#7c2f3a','#e8dcc0'))]
    for _ in range(150):
        a=r.uniform(0,6.28);q=r.uniform(4.3,11);x,z=X+q*math.cos(a),Z+q*.72*math.sin(a);y=Y+r.uniform(-1,8);s=r.uniform(.08,.34);o=obj('sao',lathe('sao',[(.01,.12),(1,.0),(.01,-.12)],r.choice(co),8 if r.random()<.5 else 4,smooth=False),(x,y,z),(r.uniform(0,3),r.uniform(0,3),r.uniform(0,3)),s)
    light('AREA',(-5,2,9),(X,Y,Z),900,'#bcd6ff',4);light('AREA',(7,3,0),(X,Y,Z),260,'#ffb878',4);stars(700);grad('#16324a','#0c1e36','#050c1c',.6);cam((.2,-5,3.0),(.6,10,3.15),28)
def anselm():
    G=stone('co','#8d9a5c','#6c7a44',.4,1,.5,.07);grid('co',-60,60,-6,90,240,240,lambda x,y:.35*(fbm(x/7,y/7,5)-.5)+np.clip(y-18,0,60)*.04,G)
    mountain(4.5,44,-1,24,21,snowy('nuito','#7a6c68','#fdf6ea',9,.3),1.7,200)
    for x,y,r_,h,s in((-24,52,16,8,3.1),(27,60,18,9,5.2),(-9,64,16,7,8.3)): mountain(x,y,-1,r_,h,snowy('n%d'%x,'#8a8290','#eae6ec',7,.4),s,90)
    light('POINT',(4.5,38,24),(0,0,0),2600,'#ffe6b0',1)
    wd=mat('gia','#8a5a34',.7);X,Y=-1.7,8.2
    for a,b in((-.8,-.1),(.8,-.1),(0,1.1)): tube([(X+a,Y+b,0),(X+a*.25,Y+.12,3.0)],.05,wd)
    box(2.1,.16,.08,wd,(X,Y-.06,1.05),bev=.01);box(2.3,.06,1.7,mat('toan','#e9dcc0',.9),(X,Y,1.95),(rad(-7),0,0),bev=.01)
    sk=mat('troive','#9fc0d4',.9);box(2.14,.02,1.54,sk,(X,Y-.045,1.95),(rad(-7),0,0),bev=0)
    def fl(p,c,d): cu=bpy.data.curves.new('f','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=.004;sp=cu.splines.new('POLY');sp.points.add(len(p)-1);[setattr(a,'co',(u,v,0,1)) for a,(u,v) in zip(sp.points,p)];sp.use_cyclic_u=True;cu.materials.append(mat('v'+c,c,.9));obj('f',cu,(X,Y-.06-d,1.95),(rad(83),0,0))
    fl([(-1.07,-.77),(1.07,-.77),(1.07,-.42),(-1.07,-.36)],'#7f8f4c',.0);fl([(-.72,-.42),(-.3,-.05),(-.1,.18),(.12,.5),(.3,.2),(.5,.0),(.86,-.42)],'#7a6c68',.012);fl([(-.1,.18),(.12,.5),(.3,.2),(.16,.24),(.08,.14),(0,.22)],'#fdf6ea',.02)
    robe((.15,7.9,0),rad(150),1.15,'#3a3634','#57504a','#cfc8bc',beard=False,hat='tu',arm=(.45,.35,1.3),skin='#e0b08c');robe((1.7,9.4,0),rad(15),1.05,'#8a6a4a','#6a4f34','#6a4a30',beard=False,hat='tu',arm=(.35,.35,1.85),skin='#e0b08c')
    for x,y,h in((-9,20,4.2),(-7.5,23,4.8),(11,20,4.5),(13,24,5)): tree(x,y,.2,h,1.5,'#6f8a48',5,.15,int(x+40),dens=900)
    day(14,-52,'#ffc98f',4.6,.5,.27,'#d9c0b8',260,'#ffd6b0');cam((-.5,-4.9,3.1),(.5,11,2.95),25)
def ibnrushd():
    M=snowy('nui','#a8764a','#e9d6b0',7.2,.35);mountain(1,20,-.6,15,11.5,M,4.4,240);box(200,200,.2,stone('dat','#c99a62','#a8783f',.2,1,.4,.05),(0,60,-.5),bev=0)
    P=stone('duong','#f2e4c4','#d8c49a',1,.8,.3,.03);top=(1,17.6,9.0)
    X=lambda: None;dep=bpy.context.evaluated_depsgraph_get();bpy.context.view_layer.update();sc=bpy.context.scene
    def zat(x,y): h,l,*_=sc.ray_cast(bpy.context.evaluated_depsgraph_get(),(x,y,60),(0,0,-1));return l.z if h else -.4
    def path(pts,c):
        n=46;out=[]
        for i in range(n):
            t=i/(n-1)*(len(pts)-1);k=min(int(t),len(pts)-2);u=t-k;x=pts[k][0]*(1-u)+pts[k+1][0]*u;y=pts[k][1]*(1-u)+pts[k+1][1]*u;z=zat(x,y);out.append((x,y,z))
        for i,(x,y,z) in enumerate(out): box(1.15-.55*i/n,.55,.5,c,(x,y,z+.02),(0,0,0),.03)
        return out
    a=path([(-7.5,7.2),(-6,9.5),(-7,12),(-4,13.2),(-4.6,15),(-1.6,15.6),(0,17.3)],stone('d1','#e8c46a','#c9a04a',1,.8,.3,.03));b=path([(1.3,6.6),(1.6,9),(.6,11.2),(1.8,13),(1,15),(1.1,17)],P);c=path([(9.6,7.4),(8,9.6),(8.8,12),(5.6,13),(6,15),(3.2,15.8),(1.9,17.4)],stone('d3','#7fb0b8','#5a8f9a',1,.8,.3,.03))
    def on(p,i,*k,**q): x,y,z=p[i];robe((x,y,z+.25),*k,**q)
    on(a,9,rad(-25),.95,'#e8dcc0','#2f6b4a','#1f1814',hat='khan',skin='#a8714a',arm=(.35,.35,1.2));on(b,7,rad(0),1.05,'#2f5f8a','#f0e6d0','#1f1814',hat='khan',skin='#a8714a',arm=(.4,.4,1.7));on(c,9,rad(25),.95,'#8c3a2c','#e6c76a','#3a2a20',skin='#c98f68');on(a,26,rad(-40),.75,'#c9683f','#f0e6d0','#1f1814',hat='khan');on(c,27,rad(45),.75,'#f2e8d4','#3f4f7c','#3a2a20')
    zt=zat(1,18.6);W=marble('da','#f6efdf','#cdbd9f',.7,.35);box(3,2.4,.4,W,(1,18.6,zt+.1),bev=.03)
    for u in(-1,1):
        for v in(-.7,.7): obj('c',lathe('c',[(.11,0),(.1,1.5),(.16,1.7)],W,20),(1+u,18.6+v,zt+.3))
    box(2.6,2.0,.2,W,(1,18.6,zt+2.05),bev=.02);obj('vom',lathe('vom',smoothprof([(1.0,0),(1.02,.4),(.6,1.0),(.01,1.35)],8),mat('men','#2f8f9a',.25),48),(1,18.6,zt+2.1));obj('sg',lathe('sg',sphere(.33,20),emis('sg','#fff0c0',22),28),(1,18.4,zt+1.1));light('POINT',(1,17.0,zt+1.2),(0,0,0),1500,'#ffe2a0',.5)
    day(12,-55,'#ffbf84',4.4,.5,.27,'#e0b898',170,'#ffcfa4');cam((-.4,-5.4,3.9),(1.1,13,4.15),25)
def aquinas():
    F=stone('san','#c9b79a','#a08c6e',.5,.45,.25,.02);box(60,90,.3,F,(0,35,-.15),bev=0);S=stone('cot','#b5a68e','#8f806a',.4,.9,.35,.04)
    for i in range(9):
        y=7+i*6.5
        for s in(-1,1):
            for dx,dy,q in((0,0,.55),(.5,0,.2),(-.5,0,.2),(0,.5,.2),(0,-.5,.2)): obj('c',lathe('c',[(q,0),(q,9)],S,24),(s*7.6+dx,y,0),(0,0,0),(1,1,1))
            tube([(s*7.6*math.cos(t),y,8.6+6.4*math.sin(t)**.9) for t in np.linspace(0,1.571,18)],.22,S);tube([(s*7.6*math.cos(t),y+6.5*t/1.571,8.6+6.4*math.sin(t)**.9) for t in np.linspace(0,1.571,18)],.14,S)
        if i%1==0:
            for s in(-1,1): box(.12,2.6,6.2,emis('ks%d'%(i%3),('#3a62c8','#b8323a','#d8a23c')[i%3],1.0),(s*9.6,y+3.2,5),bev=0)
    box(.6,70,20,S,(-10.2,35,10),bev=0);box(.6,70,20,S,(10.2,35,10),bev=0);box(22,.5,22,S,(0,62,11),bev=0);box(22,70,.4,S,(0,35,15.3),bev=0)
    obj('cua',lathe('cua',[(.01,0),(3.6,0)],emis('cua','#ffedc0',7),60),(0,61.6,8),(rad(90),0,0));light('AREA',(0,58,9),(0,20,0),9000,'#ffe2a8',5)
    D=[stone('d%d'%i,c,c,.8,.7,.3,.02) for i,c in enumerate(('#b5483a','#d8a23c','#3f6f8a','#e6d6b4','#5f7a4a'))];n=24
    for i in range(n):
        t=i/(n-1);y=6.2+t*33;x=1.5+3.2*math.sin(t*5.6)*(1-t*.55);dx=3.2*5.6*math.cos(t*5.6)*(1-t*.55)/33;a=math.atan2(dx,1);h=2.5-.3*t;k=max(0,min(1,(t-.20)/.5));tilt=-rad(62)*k if t<.93 else 0
        e=obj('dm',None,(x,y,0),(0,0,-a));b=box(1.25,.3,h,D[i%5],(0,0,h/2),bev=.03);p=obj('pv',None,(0,-.15,0),(-tilt*1.0,0,0));p.parent=e;b.parent=p;b.location=(0,.15,h/2)
    for x,y,q,c,d in((-2.4,8.4,140,'#2a2724','#f2ead8'),(-3.3,9.7,-150,'#e9dfc8','#2a2724'),(4.9,8.6,-130,'#6a4a30','#4f3722'),(5.4,10.8,-120,'#2a2724','#f2ead8')): robe((x,y,0),rad(q),1.1,c,d,'#4a3324',beard=False,hat='tu',skin='#e0b08c',arm=(.4,.4,1.3))
    light('SPOT',(0,40,13),(1.2,24,0),6000,'#ffe6b4',.6,spot_size=rad(38),spot_blend=.5);light('AREA',(-4,-3,8),(0,10,1),620,'#ffdcb0',5);flat('#4a4660',.4);haze('#8a7a78',120,('haze1','cua'));cam((-.4,-5.2,4.3),(.5,13,2.4),24)
def ockham():
    G=stone('co','#9aa660','#76844a',.5,1,.5,.06);grid('co',-60,60,-6,90,240,240,lambda x,y:.3*(fbm(x/7,y/7,4)-.5)+np.clip(y-20,0,60)*.05,G)
    for x,y,c,s,q in((-4.6,9.6,'#7a4a2a',1.15,0),(-2.0,12.2,'#e9dfcf',1.2,8),(4.9,11.4,'#2a2422',1.2,185),(6.6,8.6,'#c98f4f',1.0,172),(1.9,14.4,'#8f8a86',1.25,-10),(-7.2,13,'#b5673a',1.1,10)): toy(c,(x,y,0),s,rad(q),.2)
    P=[(a/50,b/50) for a,b in __import__('json').load(open(HERE+'/horse.json'))];g=emis('ma','#e8952a',1.5);X,Y,Z,S=1.0,11.5,5.15,2.0
    for dy in(-.35,.35): tube([(X+a*S,Y+dy,Z+b*S) for a,b in P+P[:1]],.035,g)
    for a,b in P[::5]: tube([(X+a*S,Y-.35,Z+b*S),(X+a*S,Y+.35,Z+b*S)],.014,g)
    gl=mat('kinhma','#fff4d8',.3,Alpha=.13);o=horse(gl,(X,Y,Z),S,0,.33)
    rp=mat('day','#d8c8a0',.8);hx,hy=.35,8.1;K=(.62,9.0,2.55)
    tube([(X-.2,Y,Z-1.05),K],.022,rp);tube([(K[0]-.06,K[1]-.15,2.35),(.3,9.6,1.0),(.45,10.2,.12)],.022,rp);box(.5,.5,.3,mat('coc','#6b4528',.9),(.45,10.2,.1))
    robe((-.55,8.5,0),rad(-165),1.3,'#7a5636','#96704a','#5a3c28',beard=False,hat='tu',skin='#e0b08c',arm=(-.62,.28,1.78))
    st=mat('thep','#dfe6ea',.14,1);e=obj('dao',None,(.28,8.25,2.5),(0,rad(-24),0));v=[(0,-.0,-.16),(1.5,0,-.2),(1.62,0,-.06),(1.5,0,.2),(0,0,.16)];b=obj('l',mesh('l',[(a,-.03,c) for a,_,c in v]+[(a,.03,c) for a,_,c in v],[(0,1,2,3,4),(9,8,7,6,5)]+[(i,(i+1)%5,(i+1)%5+5,i+5) for i in range(5)],st),(0,0,0));c=box(.95,.12,.26,mat('can','#4a2a1a',.5),(-.45,0,0),bev=.04);b.parent=e;c.parent=e
    for x,y,h in((-15,26,5),(-11,30,6),(14,27,5.4),(18,31,6),(9,34,5)): tree(x,y,.4,h,2,'#7f9450',5,.18,int(x+50),dens=900)
    for i in range(18): box(.1,.1,1.0,mat('rao','#8a6a48',.9),(-13+i*1.55,18,.5));
    box(27,.06,.1,mat('rao','#8a6a48',.9),(0,18,.75));box(27,.06,.1,mat('rao','#8a6a48',.9),(0,18,.4))
    day(24,-50,'#ffdca8',4.8,.49,.26,'#dcd8c0',400);cam((-.3,-4.8,3.3),(.5,10.5,3.05),25)
if __name__=='__main__': go(sys.argv[4:],globals(),{'augustine':.3,'avicenna':.4,'aquinas':.2})
