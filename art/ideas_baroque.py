"""Cảnh tư tưởng thế kỷ 17. python ideas_baroque.py RỘNG CAO SỐ_MẪU tên ..."""
from ideas_renaissance import *
import ideas_renaissance as _r
fire=None
def flame(x,y,z,s=1,p=130):
    wd=mat('cui','#3c2618',.9)
    for i in range(6): a=i/6*6.28;tube([(x+.4*s*math.cos(a),y+.4*s*math.sin(a),z+.05),(x,y,z+.35*s)],.06*s,wd)
    for i,(c,e,h) in enumerate((('#ff5a14',1.6,1.1),('#ffb03a',2.6,.75))):
        for k in range(3): a=k*2.1+i;obj('lu',lathe('lu',smoothprof([(.01,0),(.2,.18),(.17,.45),(.06,.8),(.005,1.0)],6),emis('lu%d'%i,c,e),16),(x+.11*s*math.cos(a),y+.11*s*math.sin(a),z+.05),(0,rad(6*(k-1)),0),(s,s,h*s))
    light('POINT',(x,y-.3,z+.8),(0,0,0),p,'#ff9440',.3)
def bacon():
    F=marble('san','#3a2c26','#5a4336',.6,.25);box(60,60,.3,F,(0,20,-.15),bev=0);W=stone('tuong','#6b4a3a','#4d3328',.4,.9,.4,.04);S=marble('da','#d8c4a0','#a88e68',.7,.4);g=mat('vg','#d9a44a',.28,1);dk=mat('hoc','#1f1613',.9)
    X=[-6.0,-2.0,2.0,6.0];box(40,.6,16,W,(0,16,8),bev=0)
    for x in X:
        box(3.3,.1,4.2,dk,(x,15.66,2.6),bev=0);obj('vc',lathe('vc',[(.01,0),(1.65,0),(1.65,.1)],dk,60),(x,15.71,4.7),(rad(90),0,0));[box(.3,.6,4.7,S,(x+q*1.72,15.4,2.35),bev=.03) for q in(-1,1)];ring(x,15.4,4.7,1.72,.16,S,rad(90));box(3.9,1.6,.5,S,(x,14.9,.25),bev=.03)
        obj('dau',lathe('dau',sphere(.3,18,1.25),g,28),(x,15.1,7.25));obj('co',lathe('co',smoothprof([(.5,0),(.42,.15),(.12,.3),(.12,.45)],6),g,28),(x,15.1,6.55));[obj('m',lathe('m',sphere(.045,8),dk,10),(x+q*.1,14.83,7.32)) for q in(-1,1)]
        light('SPOT',(x,9,8),(x,15,2.3),1300,'#ffd9a0',.3,spot_size=rad(36),spot_blend=.7)
    x=X[0];V=[];n=40;Fc=[]
    for i in range(n+1):
        for j in range(n+1): u,v=i/n-.5,j/n;V.append((x+u*2.0,14.7+.32*math.sin(v*11)+.16*math.sin(u*8),.7+v*3.3))
    for i in range(n):
        for j in range(n): k=i*(n+1)+j;Fc.append((k,k+n+1,k+n+2,k+1))
    obj('g',mesh('g',V,Fc,mat('guong','#eef4f6',.03,1)));[box(.16,.3,3.6,g,(x+q*1.06,14.7,2.35)) for q in(-1,1)];[box(2.28,.3,.16,g,(x,14.7,z)) for z in(.62,4.1)];robe((x-.2,12.9,0),rad(8),1.05,'#3f6fa0','#e0b04a')
    x=X[1];rk=stone('hang','#6d5c50','#3c312b',.6,.95,.9,.3);r=R(2)
    for i in range(26): a=math.pi*i/25;q=1.15+r.uniform(-.06,.12);obj('d',lathe('d',sphere(r.uniform(.34,.5),14,.9),rk,18),(x+q*math.cos(a),15+r.uniform(-.3,.2),.6+2.5*math.sin(a)))
    robe((x-.3,15,.5),rad(150),.95,'#a8402c','#d9a441',sit=True,hair='#8d8378');flame(x+.5,14.8,.5,.55,70)
    x=X[2];wd=mat('go','#7a4a28',.7);[box(.1,.1,3.0,wd,(x+a*1.3,14.9+b*.5,2.0)) for a in(-1,1) for b in(-1,1)];box(2.8,1.1,.9,wd,(x,14.9,.95))
    for k in range(6): obj('bt',mesh('bt',[(x-1.5+k*.5,14.1,3.2),(x-1.0+k*.5,14.1,3.2),(x-1.0+k*.5,15.4,3.9),(x-1.5+k*.5,15.4,3.9)],[(0,1,2,3)],mat('v%d'%(k%2),('#b23a2a','#efe4cc')[k%2],.9)))
    for i,c in enumerate(('#3f8fa0','#d9a441','#b4562c')): jar(x-.8+i*.8,14.8,1.4,.62,c)
    for i,(a,b) in enumerate(((-.8,2.75),(.1,2.55),(.85,2.85))): obj('bb',lathe('bb',sphere(.27,16,.72),emis('bb','#f6efdf',.9),24),(x+a,14.1,b));obj('b2',lathe('b2',[(.1,0),(.01,.24)],emis('bb','#f6efdf',.9),8),(x+a-.08,14.1,b-.15),(rad(180),rad(20),0))
    robe((x-.75,13.0,0),rad(-25),1.0,'#4f7a4a','#f4ecd8','#5a3a24',False,'be');robe((x+.75,13.0,0),rad(25),1.0,'#7a3a5a','#f4ecd8','#2a1c14',True,'be')
    x=X[3];rd=mat('man','#a81f26',.8);box(3.0,1.0,.25,wd,(x,14.9,.62))
    for q in(-1,1):
        for k in range(5): tube([(x+q*(1.4-k*.15),14.5,3.9),(x+q*(1.38-k*.17),14.45,2.4),(x+q*(1.45-k*.06),14.5,.8)],.11,rd)
    for k in range(11): obj('mn',lathe('mn',sphere(.2,12,1.5),rd,16),(x-1.4+k*.28,14.45,4.0))
    obj('sun',lathe('sun',[(.01,0),(.5,0),(.5,.05)],emis('mts','#ffcf5a',1.4),32),(x+.5,15.4,3.0),(rad(90),0,0));cut([(-1.2,0),(-.9,.7),(-.4,.45),(0,1.1),(.5,.5),(.9,.8),(1.2,0)],'#4f6f9a',(x,15.2,.75));robe((x-.3,14.8,.75),rad(165),.85,'#f0e2c0','#3f5fa0','#d9cdb8',arm=(.5,.3,1.7))
    for a,c in((-.6,'#4b3a4a'),(.1,'#3a4a4f'),(.8,'#5a3f2a')): robe((x+a,12.9,0),rad(5),.92,c,None,'#2a1c14')
    robe((.0,9.3,0),rad(168),1.35,'#231f26','#f4ecd8','#5a3d28',True,'cao',arm=(.55,.4,1.35));lx,ly=-.76,8.75;box(.34,.34,.05,g,(lx,ly,1.5));box(.34,.34,.05,g,(lx,ly,2.0));[box(.03,.03,.5,g,(lx+a*.15,ly+b*.15,1.75),bev=0) for a in(-1,1) for b in(-1,1)];lamp(lx,ly,1.55,210,'#ffb458',.14)
    light('AREA',(0,-2,12),(0,13,2),2600,'#ffe0bc',8);light('AREA',(-9,4,6),(-4,14,3),900,'#ffc890',4);light('AREA',(9,4,6),(4,14,3),900,'#b8c8ff',4);flat('#8a7868',.6);cam((0,-4.6,4.4),(0,13,3.35),32)
def hobbes():
    Gm=mat('dong','#8fa050',1);hf=lambda x,y:.5*(fbm(x/9+1,y/9,5)-.5)+np.clip((y-20)/16,0,1)*3.2*fbm(x/7,y/9+3,5)
    grid('dat',-45,45,-4,46,260,180,hf,Gm);r=R(9);z=dropf(hf)
    cs=['#8c3a2c','#d2a04a','#3f5f7c','#5a7a4a','#7a4a6a','#c98a5a','#e2d3b0','#2f3a44'];sk=mat('dd','#d8a583',.7);ms=[mat('n%d'%i,c,.8) for i,c in enumerate(cs)]
    a=lathe('ng',[(.01,0),(.2,0),(.16,.42),(.05,.55)],ms[0],8);h=lathe('ngd',sphere(.11,8),sk,10);bod=[]
    for m in ms: b=a.copy();b.materials[0]=m;bod.append(b)
    X,Y=.6,33
    def mini(x,y,zz,q,tx=0,ty=0): obj('ng',r.choice(bod),(x,y,zz),(tx,ty,0),q);obj('nd',h,(x,y-.08*q,zz+.62*q),(0,0,0),q)
    prof=smoothprof([(4.9,-1),(5.0,2.6),(4.7,5.0),(3.6,6.5),(1.2,7.3)],12);B=mat('than','#4a3a34',.95);obj('th',lathe('th',prof,B,60),(X,Y,2),(0,0,0),(1,.55,1))
    zs=np.linspace(-.6,6.9,21)
    for zz in zs:
        R0=float(np.interp(zz,[p[1] for p in prof],[p[0] for p in prof]));n=int(R0*math.pi/.5)
        for i in range(n): t=math.pi*(1.02+.96*i/max(1,n-1));mini(X+R0*math.cos(t),Y+R0*.55*math.sin(t)-.1,2+zz-.15+r.uniform(-.06,.06),r.uniform(.78,.95))
    def armp(P,w):
        P=smoothprof(P,10) if 0 else P
        tube(P,w,B)
        for p,q in zip(P,P[1:]):
            L=math.dist(p,q)
            for k in range(int(L/.42)):
                t=k/(L/.42);c=[p[i]+(q[i]-p[i])*t for i in range(3)]
                for s in(-1,0,1): mini(c[0]+s*.45*w,c[1]-w*(1-.25*abs(s)),c[2]-.35+s*.35*w,.78)
    armp([(X-3.9,Y,8.0),(X-6.4,Y-1.2,7.0),(X-8.2,Y-2.6,8.8)],.85);armp([(X+3.9,Y,8.0),(X+6.4,Y-1.2,7.0),(X+8.2,Y-2.6,8.8)],.85)
    H=mat('mat','#dba987',.6);hr=mat('toc','#5a3d28',.95);hz=11.3
    for q in(-1,1): obj('t',lathe('t',sphere(.72,18),H,24),(X+q*8.3,Y-2.8,9.3))
    obj('co',lathe('co',[(1.0,0),(.85,1.4)],H,30),(X,Y,8.9));obj('dau',lathe('dau',sphere(1.45,30,1.25),H,48),(X,Y-.2,hz));obj('tc',lathe('tc',sphere(1.6,30,1.2),hr,40),(X,Y+.35,hz+.25));[obj('tl',lathe('tl',sphere(.62,18,2.0),hr,24),(X+q*1.35,Y-.1,hz-.9)) for q in(-1,1)]
    obj('mui',lathe('mui',sphere(.24,14,1.6),H,18),(X,Y-1.68,hz-.05));dk=mat('den','#1b1512',.4);[obj('e',lathe('e',sphere(.13,10),dk,14),(X+q*.5,Y-1.52,hz+.25)) for q in(-1,1)];[tube([(X+q*.22,Y-1.66,hz+.55),(X+q*.5,Y-1.62,hz+.66),(X+q*.82,Y-1.42,hz+.55)],.07,hr) for q in(-1,1)];[tube([(X,Y-1.72,hz-.5),(X+q*.35,Y-1.62,hz-.48),(X+q*.62,Y-1.5,hz-.34)],.085,hr) for q in(-1,1)];obj('rau',lathe('rau',sphere(.2,12,1.7),hr,16),(X,Y-1.45,hz-1.35))
    crown((X,Y-.1,hz+1.35),2.5)
    st=mat('thep','#dfe6ec',.15,1);g=mat('vang','#e0a93c',.25,1);sx,sy=X-8.4,Y-3.3
    obj('kiem',mesh('k',[(-.34,0,0),(0,-.1,0),(.34,0,0),(0,.1,0),(-.28,0,7),(0,-.08,7),(.28,0,7),(0,.08,7),(0,0,8.2)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,8),(5,6,8),(6,7,8),(7,4,8)],st,),(sx,sy,10.0));box(2.6,.34,.34,g,(sx,sy,10.0));tube([(sx,sy,8.1),(sx,sy,10)],.17,g);obj('c',lathe('c',sphere(.32,12),g,16),(sx,sy,8.0))
    sx=X+8.4;tube([(sx,sy,6.5),(sx,sy,14.5)]+[(sx+.95-.95*math.cos(t),sy,14.5+1.25*math.sin(t)) for t in np.linspace(.2,math.pi*1.15,14)]+[(sx+1.35,sy,14.2)],.17,g)
    wl=['#efe3cc','#e2cfb0','#d8bfa0','#f0e6d4']
    for i in range(26):
        x=r.uniform(-10,11);y=r.uniform(13,21)
        if abs(x-.3)<1.7 and y<17: continue
        house(x,y,z(x,y)-.1,r.uniform(1.0,1.5),r.uniform(.9,1.3),r.uniform(.9,1.5),r.choice(wl),r.choice(['#b4563a','#8c4030','#5f6674']),rad(r.uniform(-18,18)))
    for x,y in((4.3,16.4),): zz=z(x,y);box(1.2,1.2,3.6,mat('tg','#e2cfb0',.95),(x,y,zz+1.7));obj('c',lathe('c',[(.95,0),(.01,2.4)],mat('mg','#5f6674',.8),4,smooth=False),(x,y,zz+3.45),(0,0,.785))
    for i in range(16): x=r.choice([-1,1])*r.uniform(5,13);y=r.uniform(9,18);tree(x,y,z(x,y),r.uniform(1.4,2.3),r.uniform(.5,.8),r.choice(['#6d8a3c','#7f9440','#55783c']),4,.13,i,dens=500)
    for i,(x,y,q,c,d,hh) in enumerate([(-1.4,8.6,-60,'#8c3a2c','#f4ecd8','be'),(-.4,9.5,-20,'#3f5f7c','#f4ecd8','cao'),(.8,9.5,20,'#d2a04a','#5a3a24',None),(1.9,8.5,60,'#5a7a4a','#f4ecd8','cao'),(1.2,7.4,130,'#7a4a6a','#e0b04a','nun'),(-.6,7.4,-130,'#2f3a44','#f4ecd8','cao')]): robe((x,y,z(x,y)),rad(q),1.05,c,d,'#4a3020',i%2==0,hh,arm=(-.1,.55,1.3) if 0 else (.25,.6,1.25))
    day(22,-50,'#ffd6a0',4.6,.52,.27,'#dcd2c4',330,'#ffe2c0');cam((.2,-5.5,4.6),(.6,24,7.1),27)
def descartes():
    fl=mat('go','#8a5a34',.6);w2=mat('go2','#5f3820',.7);wal=mat('tuong','#c9a878',.9);g=mat('vg','#d9a44a',.3,1);r=R(6)
    for i in range(9):
        for j in range(7):
            x,y=-2.4+i*.62,8.2+j*.62;d=math.hypot(x-.1,y-10)
            if d<1.9: box(.58,.58,.14,fl,(x,y,-.07),bev=.01)
            else: k=(d-1.9);box(.56,.56,.14,fl,(x*(1+.28*k),10+(y-10)*(1+.25*k),-.07-.5*k*r.uniform(.2,1.4)),(r.uniform(-.5,.5)*k,r.uniform(-.5,.5)*k,r.uniform(-.3,.3)*k),bev=.01)
    chair_=box(.95,.8,.12,w2,(.1,10.2,.78));box(.95,.12,1.5,w2,(.1,10.62,1.4));[box(.1,.1,.78,w2,(.1+a*.4,10.2+b*.33,.39)) for a in(-1,1) for b in(-1,1)]
    robe((.1,10.1,.0),rad(176),1.3,'#a8402c','#f4ecd8','#2a1c14',True,'toc',arm=(.28,.46,.98),sit=True);candle_=(-.36,9.35)
    obj('nen',lathe('nen',[(.07,0),(.07,.35)],mat('sap','#f6ecd4',.6),16),(candle_[0],candle_[1],1.28));lamp(candle_[0],candle_[1],1.66,330,'#ffbe6a',.09);obj('dia',lathe('dia',[(.01,0),(.2,0),(.22,.05)],g,24),(candle_[0],candle_[1],1.25))
    e=obj('giuong',None,(-5.2,12.4,2.4),(rad(12),rad(-14),rad(18)));o=[box(1.7,3.0,.3,w2,(0,0,0)),box(1.6,2.8,.3,mat('nem','#f0e6d4',.95),(0,0,.28),bev=.08),box(1.64,1.9,.2,mat('chan','#3f5f8c',.9),(0,-.45,.46),bev=.08),box(1.7,.14,1.3,w2,(0,1.5,.5)),box(1.1,.5,.25,mat('goi','#fbf4e6',.95),(0,1.05,.52),bev=.09),obj('h',lathe('h',sphere(.24,16,1.1),mat('da','#d8a583',.6),22),(0,.95,.78)),obj('hh',lathe('hh',sphere(.26,16,1.1),mat('toc','#2a1c14',.95),22),(0,1.06,.78)),obj('th',lathe('th',sphere(.42,16,1.0),mat('chan','#3f5f8c',.9),20),(0,0,.42),(0,0,0),(1.2,2.4,.7))]
    for q in o: q.parent=e
    tb=table(5.2,11.6,2.0,1.6,1.1,.9,'#7a4a28',rad(-16));gl=bpy.data.materials.new('tt');gl.use_nodes=True;b=gl.node_tree.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.02;b.inputs['Transmission Weight'].default_value=1;b.inputs['IOR'].default_value=1.33
    obj('coc',lathe('coc',[(.01,0),(.26,0),(.3,.85),(.27,.85),(.01,.84)],gl,40),(5.2,11.5,2.97));st=mat('que','#e0a93c',.6);tube([(5.28,11.5,3.45),(5.72,11.5,4.5)],.045,st);tube([(5.02,11.3,3.02),(5.13,11.3,3.5)],.045,st)
    sb=[('#c8553a','2'),('#3f7f8a','+'),('#d9a441','3'),('#7a5a8a','='),('#4f7a4a','5')]
    for i,(c,t) in enumerate(sb):
        x,y,z=-2.9+i*1.5,13.6,5.6+.55*math.sin(i*1.7);rot=(rad(8*math.sin(i*2)),rad(14*math.cos(i*3)),rad(10*math.sin(i)));bx=box(.9,.9,.9,mat('kh'+c,c,.6),(x,y,z),rot,.06)
        cu=bpy.data.curves.new('chu','FONT');cu.body=t;cu.size=.85;cu.extrude=.03;cu.align_x='CENTER';cu.align_y='CENTER';cu.materials.append(mat('trang','#f6efdf',.7));tt=obj('chu',cu,(0,-.47,0),(rad(90),0,0));tt.parent=bx
    for q,c in((-1,'#6a5a7c'),(1,'#6a5a7c')): pass
    D=mat('ma','#171226',.75);E=emis('mm','#ff7a3a',7);dx,dy=.3,22
    obj('dt',lathe('dt',smoothprof([(9.5,-7),(8.6,2),(6.4,6),(2.2,8.0),(1.5,8.6)],10),D,64),(dx,dy,0),(0,0,0),(1,.5,1));obj('dd',lathe('dd',sphere(2.5,30,1.2),D,48),(dx,dy-1.5,9.9));[tube([(dx+q*1.3,dy-1.5,12.0),(dx+q*2.3,dy-1.5,13.4),(dx+q*2.1,dy-1.5,14.8)],.42,D) for q in(-1,1)];[obj('mm',lathe('mm',sphere(.34,14,.5),E,20),(dx+q*.95,dy-3.75,10.2),(0,rad(-q*18),0)) for q in(-1,1)]
    tube([(dx-1.1,dy-3.7,8.95),(dx-.4,dy-3.95,8.65),(dx+.4,dy-3.95,8.65),(dx+1.1,dy-3.7,8.95)],.09,E)
    sl=mat('day','#e8dcc4',.6)
    for q,T in((-1,[(-5.9,12.0,3.1),(-4.5,13.4,3.6),(-2.9,13.6,6.0)]),(1,[(4.7,11.6,3.0),(5.8,11.6,3.0),(3.1,13.6,6.0)])):
        hx_,hy,hz=dx+q*6.3,17.0,8.7;tube([(dx+q*7.0,dy-1,5.2),(dx+q*8.2,19,6.8),(hx_,hy+.4,hz+.3)],.95,D);obj('bt',lathe('bt',sphere(.95,18,.8),D,26),(hx_,hy,hz))
        for k in range(4): a=-.8+k*.52;f=(hx_+.9*math.sin(a),hy-.5,hz-.95-.2*math.cos(a));tube([(hx_+.55*math.sin(a),hy-.3,hz-.3),f],.24,D);(k<3 and tube([f,T[k]],.018,sl))
    light('AREA',(0,15,16),(0,22,8),2600,'#7a68c8',9);light('AREA',(-9,4,8),(-5,12,3),420,'#8f9ae0',4);light('AREA',(9,4,8),(5,12,3),420,'#8f9ae0',4);light('SPOT',(.1,7,9),(.1,10,1),900,'#ffe2b0',.4,spot_size=rad(34),spot_blend=.8);light('AREA',(.3,14,20),(.3,20,9),1400,'#b09aff',6)
    stars(500);grad('#2c2450','#171233','#080614',.8);cam((.1,-4.9,4.2),(.25,12,4.1),25)
def spinoza():
    r=R(8)
    def hf(x,y):
        d=np.clip((y-8)/40,0,1);w=.5*np.sin(x*.75+.5*y+2*fbm(x/5,y/5,3))*np.clip((9-x)/9,.0,1)*np.clip((y-1)/6,.2,1)+.25*np.sin(x*1.9-y*.8+1)*np.clip((6-x)/8,0,1)
        m=8.5*np.exp(-((x-8)/5.2)**2-((y-31)/7)**2)*(1.15-.9*np.abs(fbm(x/4+1,y/4,6)-.5)*2)+5.2*np.exp(-((x-16)/5)**2-((y-34)/7)**2)*(1.1-.8*np.abs(fbm(x/4+7,y/4,6)-.5)*2)
        big=2.5*np.exp(-((y-21-.16*x)/2.4)**2)*np.clip((-x+1)/7,0,1)+1.8*np.exp(-((y-29-.1*x)/2.6)**2)*np.clip((-x+3)/9,0,1);return w+m+big+.16*(fbm(x/1.6,y/1.6,4)-.5)
    M=water('mot','#1f7f92',.16,1.2,.22);P=M.node_tree.nodes['Principled BSDF'];nt=M.node_tree;ge=N(M,'ShaderNodeNewGeometry');s=N(M,'ShaderNodeSeparateXYZ');nt.links.new(ge.outputs['Position'],s.inputs[0]);a=N(M,'ShaderNodeMapRange');a.inputs[1].default_value=-1;a.inputs[2].default_value=8;nt.links.new(s.outputs[2],a.inputs[0]);c=N(M,'ShaderNodeValToRGB');e=c.color_ramp.elements;e[0].color=hexc('#0f4f6a');e[1].color=hexc('#f4efe0');q=e.new(.3);q.color=hexc('#2f9a9f');q=e.new(.6);q.color=hexc('#8fd0c0');nt.links.new(a.outputs[0],c.inputs[0]);nt.links.new(c.outputs[0],P.inputs['Base Color']);P.inputs['Roughness'].default_value=.22
    grid('bien',-34,36,-3,60,420,380,hf,M);z=dropf(hf)
    def all_(f,*k,**kw):
        b=set(bpy.data.objects);f(*k,**kw)
        for o in set(bpy.data.objects)-b:
            if o.type in('MESH','CURVE'):
                d=o.data.copy();o.data=d
                for i in range(max(1,len(d.materials))): d.materials[i]=M2
    M2=mat('mot2','#3fa6a6',.22)
    x,y=-.9,10.6;all_(robe,(x,y,z(x,y)-.25),rad(170),1.55,'#ffffff','#ffffff',hat='toc',arm=(.4,.45,1.35))
    x,y=3.4,11.8;all_(tree,x,y,z(x,y)-.2,4.0,1.5,'#6d8a3c',7,.2,2,dens=1100)
    x,y=6.9,13.2;all_(house,x,y,z(x,y)-.2,2.1,1.8,1.9,rot=rad(-14));x,y=-4.3,12.0;all_(toy,'#888888',(x,y,z(x,y)-.3),1.35,rad(20),.2)
    def cat(x,y,zz):
        m=M2;obj('b',lathe('b',smoothprof([(.01,0),(.34,.02),(.32,.3),(.2,.62),(.14,.72)],8),m,28),(x,y,zz),(0,0,0),(1,1.2,1));obj('h',lathe('h',sphere(.2,16,.9),m,24),(x,y-.1,zz+.86));[obj('t',lathe('t',[(.08,0),(.01,.17)],m,10),(x+q*.11,y-.1,zz+.99)) for q in(-1,1)];tube([(x+.2,y+.2,zz+.1),(x+.55,y+.1,zz+.08),(x+.68,y-.1,zz+.2),(x+.6,y-.15,zz+.4)],.06,m)
    cat(1.35,8.6,z(1.35,8.6)-.1)
    F=mat('ca','#3fa6a6',.22)
    for x,y,h_,t in((-7.2,15.5,1.7,-20),(-5.6,16.6,2.3,10)): cut([(-1.0,0),(-.5,.42),(.2,.45),(.75,.12),(1.2,.45),(1.1,0),(1.2,-.45),(.75,-.12),(.2,-.42),(-.5,-.38)],'#3fa6a6',(x,y,z(x,y)+h_),rad(t),.9,.3,F).rotation_euler[1]=rad(28)
    for i in range(7): x0=-9+i*1.2;y0=24+r.uniform(-1,1);z0=8.5+1.2*math.sin(i);tube([(x0-.5,y0,z0+.25),(x0-.2,y0,z0+.32),(x0,y0,z0),(x0+.2,y0,z0+.32),(x0+.5,y0,z0+.25)],.06,F)
    day(13,-50,'#ffc27a',5.2,.5,.3,'#f0cfa8',230,'#ffd2a0');light('AREA',(-6,-2,7),(0,11,1),500,'#ffdcb0',5);cam((-.2,-5.2,4.6),(.6,13,2.5),25)
def locke():
    P=mat('giay','#fbf0d8',.95)
    hf=lambda x,y:np.clip((y-19)/9,0,3)**2*6.5+.05*np.sin(x*.7)*np.sin(y*.5)+np.clip((np.abs(x-.5)-15)/8,0,2)**2*2
    grid('g',-24,25,-4,36,200,200,hf,P);hb=mat('nen','#b98a5a',.9);box(200,200,.2,hb,(0,50,-.6),bev=0)
    robe((-.3,9.0,.02),rad(200),1.05,'#e85a3a',None,'#6a4528',False,None,arm=(.42,.5,1.35),skin='#e6b596')
    ink=mat('muc','#2b2a3a',.5)
    def draw(pts,w=.05,m=None,h=.05): tube([(a,b,h) for a,b in pts],w,m or ink)
    foot=[(3.3-.47*i,5.4+.5*i*.9+.12*(-1)**i) for i in range(8)]
    for i,(x,y) in enumerate(foot): obj('ch',lathe('ch',[(.01,.02),(.13,.02),(.13,0)],ink,16),(x,y,.02),(0,0,rad(40)),(.8,1.35,1))
    def rise(f,x,y,c): obj('vet',lathe('v',[(.01,.012),(1.35,.012),(1.5,0)],mat('vt'+c,c,.9),40,lambda t,z:1+.12*math.sin(5*t)+.07*math.sin(9*t+1)),(x,y,.02));f()
    x,y=4.2,10.2
    def dua():
        m=mat('dua','#e0a02c',.55);bump(m,noise(m,9,2,.5),.6,.05);obj('d',lathe('d',sphere(.72,24,1.35),m,36,lambda t,z:1+.03*math.sin(11*t+z*12)*1),(x,y,.98));lf=mat('ld','#4f8a3c',.6)
        for k in range(14): a=k*2.4;q=.15+.045*k;tube([(x,y,1.85),(x+q*.55*math.cos(a),y+q*.55*math.sin(a),2.35),(x+q*1.35*math.cos(a),y+q*1.35*math.sin(a),2.85-.04*k)],.055,lf)
    rise(dua,x,y,'#f6d06a')
    rise(lambda:tree(-4.6,11.2,0,3.6,1.3,'#5f9a44',6,.17,4,dens=1100),-4.6,11.2,'#a8d080')
    def lua(): flame(1.9,13.0,.05,1.0,120)
    rise(lua,1.9,13.0,'#f0a060');rise(lambda:toy('#a8643a',(-2.3,13.8,.05),1.15,rad(170),.2),-2.3,13.8,'#d8b48c')
    def chuong():
        g=mat('vang','#e0a93c',.25,1);w=mat('go','#7a4a28',.7);[box(.12,.12,2.3,w,(7.1+q*.8,12.9,1.15)) for q in(-1,1)];box(1.9,.14,.14,w,(7.1,12.9,2.3));obj('c',lathe('c',smoothprof([(.6,0),(.48,.2),(.38,.7),(.2,.95),(.05,1.0)],8),g,36),(7.1,12.9,1.15))
    rise(chuong,7.1,12.9,'#f0d080')
    def bien():
        for k in range(4): tube([(-8.6+.16*i,12.2+k*.6,.06+.13*(1+math.sin(i*.9+k))) for i in range(20)],.1,mat('s','#3f8fb0',.3))
    rise(bien,-7.0,13.2,'#a8d4e0')
    cw=[(a,20.5) for a in(0,)]
    def wallz(y): return float(hf(np.array([[0.]]),np.array([[y]]))[0,0])
    sm=mat('ve','#e8862c',.8);yy=lambda t:19+9*math.sqrt(max(0,t)/6.5)
    def wl(pts,m,w=.09): tube([(a,yy(b)-.12,b+.02) for a,b in pts],w,m)
    wl([(5.6+1.15*math.cos(t),5.4+1.15*math.sin(t)) for t in np.linspace(0,6.3,40)],sm,.13)
    for k in range(10): a=k*.628;wl([(5.6+1.55*math.cos(a),5.4+1.55*math.sin(a)),(5.6+2.1*math.cos(a),5.4+2.1*math.sin(a))],sm,.12)
    b_=mat('ve2','#3f6fa8',.8);wl([(-8+.25*i,4.2+.5*math.sin(i*.55)+.9*math.exp(-((i-14)/6)**2)) for i in range(30)],b_);wl([(-7.0,3.2),(-7.0,1.6),(-4.8,1.6),(-4.8,3.2),(-5.9,4.1),(-7.0,3.2)],mat('ve3','#b4403a',.8))
    e=obj('but',None,(6.3,7.2,2.6),(rad(-22),rad(32),0));q=mat('long','#f4f6fa',.8)
    o=[obj('l',mesh('l',[(0,0,-1),(.34,0,.4),(.42,0,1.8),(.1,0,3.4),(-.3,0,2.2),(-.26,0,.5)],[(0,1,2,3,4,5)],q)),tube([(0,0,-2.5),(0,0,3.3)],.045,mat('ong','#d8c8a0',.5)),obj('n',lathe('n',[(.01,-2.9),(.09,-2.4),(.05,-2.3)],ink,12))]
    for u in o: u.parent=e
    day(38,-48,'#ffe2b4',5.2,.5,.3,'#efe0c4',420,skip=('lu0','lu1'));cam((.0,-4.6,5.2),(.2,11.5,2.2),28)
def leibniz():
    Gm=mat('co','#8fa85a',1);hf=lambda x,y:.25*(fbm(x/6,y/6,4)-.5);grid('dat',-60,60,-6,110,200,200,hf,Gm);X,Y=.4,13.5;r=R(12)
    isl=stone('nen','#d8c6a4','#b09a78',.6,.9,.3,.04);obj('n',lathe('n',[(.01,.25),(4.0,.25),(4.1,0)],isl,64),(X,Y,0));W=stone('tl','#c9b08a','#a08a68',.7,.9,.4,.04)
    for i in range(10):
        a=i/10*6.283+.1
        if i in(7,): continue
        x,y=X+3.75*math.cos(a),Y+3.75*math.sin(a);obj('th',lathe('th',[(.34,0),(.3,1.2),(.4,1.25),(.4,1.5)],W,20),(x,y,.2));obj('m',lathe('m',[(.42,0),(.01,.6)],mat('mx','#5a6a7c',.8),20),(x,y,1.7));b=a+6.283/20;q=3.62;box(2.2,.16,.8,W,(X+q*math.cos(b),Y+q*math.sin(b),.6),(0,0,b+math.pi/2)) if i!=6 else None
    for i in range(30):
        a=r.uniform(0,6.283);q=r.uniform(.9,3.1);x,y=X+q*math.cos(a),Y+q*math.sin(a)
        if y<Y-2.4 and abs(x-X)<.6: continue
        house(x,y,.22,r.uniform(.5,.8),r.uniform(.5,.7),r.uniform(.6,1.2),r.choice(['#f0e4cc','#e8c8a4','#e0a888','#dcd8c4','#b8c8c8']),r.choice(['#b4563a','#98442f','#c46a42']),r.uniform(-.5,.5))
    ch=mat('nt','#f2e8d4',.9);box(1.0,1.5,1.7,ch,(X,Y,1.0));box(.72,.72,3.2,ch,(X,Y-.9,1.8));obj('c',lathe('c',[(.58,0),(.01,2.0)],mat('ngoc','#4f9a8a',.5),4,smooth=False),(X,Y-.9,3.38),(0,0,.785));obj('dm',lathe('dm',smoothprof([(.62,0),(.58,.35),(.3,.7),(.01,.82)],8),mat('ngoc','#4f9a8a',.5),30),(X,Y+.2,1.85))
    mi=mat('guong','#f4f8ff',.015,1);g=mat('vang','#e0a93c',.25,1);n=11
    for i in range(n):
        a=rad(-205+ i*(230/(n-1)));q=6.7;x,y=X+q*math.cos(a),Y+.3+5.4*math.sin(a);s=(.95,.7,.82)[i%3];zz=(1.5,3.1,2.2)[i%3]+(1.1 if y>Y else 0);obj('dt',lathe('dt',sphere(s,48),mi,96),(x,y,zz));ring(x,y,zz,s+.1,.03,g,rad(20*(i%3-1)))
    obj('dt',lathe('dt',sphere(1.25,56),mi,110),(-2.6,6.9,1.75));ring(-2.6,6.9,1.75,1.38,.035,g,rad(18))
    for x,y,z_,s in((-7.5,23,6.4,1.1),(-2.0,27,7.6,1.3),(5.4,25,7.0,1.15),(10.5,22,5.6,1.0),(1.9,21,6.0,.6),(-4.8,19,5.2,.55),(7.8,19,4.4,.5)): obj('dt',lathe('dt',sphere(s,40),mi,80),(x,y,z_));ring(x,y,z_,s+.1,.03,g,rad(15))
    robe((2.0,6.9,0),rad(160),1.15,'#3a2f5a','#e0b04a','#2a1a12',False,'toc',arm=(.5,.45,1.4))
    for i in range(14): x=r.choice([-1,1])*r.uniform(8,18);y=r.uniform(14,34);tree(x,y,0,r.uniform(1.8,3),r.uniform(.7,1.1),r.choice(['#6d8a3c','#7f9440']),4,.16,i,dens=500)
    day(26,-48,'#ffdcaa',4.6,.5,.27,'#dcd4c8',300);cam((.1,-5.4,5.1),(.3,12.5,2.95),29)
if __name__=='__main__': go(sys.argv[4:],globals())
