"""Cảnh thế kỷ 20. Cách dùng: python modern.py RỘNG CAO SỐ_MẪU tên_cảnh ..."""
import sys,time
from industry import *
def img(name,a):
    """Mảng numpy (cao, rộng, 3 hoặc 4) 0..1 → ảnh Blender."""
    h,w=a.shape[:2];I=bpy.data.images.new(name,w,h,alpha=True);b=np.ones((h,w,4),np.float32);b[...,:a.shape[2]]=a;I.pixels.foreach_set(b.ravel());return I
def texmat(name,a,rough=.6,emit=0,**kw):
    m=mat(name,'#ffffff',rough,**kw);t=N(m,'ShaderNodeTexImage');t.image=img(name,a);p=m.node_tree.nodes['Principled BSDF'];m.node_tree.links.new(t.outputs[0],p.inputs['Base Color'])
    if emit: m.node_tree.links.new(t.outputs[0],p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=emit
    return m
def uvbox(w,d,h,m,loc,su,sv):
    """Hộp có toạ độ ảnh quanh bốn mặt bên: su, sv là số đơn vị mỗi lần lặp ảnh."""
    a,b=w/2,d/2;V=[(-a,-b,0),(a,-b,0),(a,b,0),(-a,b,0),(-a,-b,h),(a,-b,h),(a,b,h),(-a,b,h)];me=mesh('ub',V,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],m);uv=me.uv_layers.new(name='U');o=random.randrange(40)/40;L=[w,d,w,d]
    for f in range(4):
        for k,(u,v) in enumerate([(0,0),(1,0),(1,1),(0,1)]): uv.data[f*4+k].uv=(o+u*round(L[f]/su*40)/40,v*h/sv)
    for k in range(4): uv.data[16+k].uv=(.001,.001)
    return obj('ub',me,loc)
def winmat(name,wall,lit=.45,seed=0,emit=3.0,pal=('#ffd48a','#ffc066','#ffe9bd','#cfe4ff')):
    """Lưới cửa sổ sáng tối ngẫu nhiên: mỗi ảnh 40 x 40 ô."""
    g=np.random.RandomState(seed);c=12;n=40;a=np.zeros((n*c,n*c,3),np.float32);a[:]=np.array(hexc(wall)[:3]);e=np.zeros_like(a)
    for j in range(n):
        fl=g.rand()<.12
        for i in range(n):
            s=(slice(j*c+3,j*c+c-1),slice(i*c+2,i*c+c-2));on=g.rand()<(lit if not fl else .95);q=np.array(hexc(pal[g.randint(len(pal))])[:3])*g.uniform(.35,1);a[s]=q if on else np.array(hexc('#0c121c')[:3]);e[s]=q if on else 0
    m=mat(name,'#ffffff',.35);t=N(m,'ShaderNodeTexImage');t.image=img(name,a);u=N(m,'ShaderNodeTexImage');u.image=img(name+'e',e);p=m.node_tree.nodes['Principled BSDF'];m.node_tree.links.new(t.outputs[0],p.inputs['Base Color']);m.node_tree.links.new(u.outputs[0],p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=emit;return m
def chair(loc,rot,m,seat=None,kind=0,s=1):
    """Vài kiểu ghế khác nhau."""
    e=obj('ghe',None,loc,(0,0,rot),s);seat=seat or m;P=[]
    if kind==0: P=[box(.07,.07,1.0 if y<0 else 2.1,m,(x,y,.5 if y<0 else 1.05),bev=.01) for x in(-.42,.42) for y in(-.42,.42)]+[box(.98,.98,.08,seat,(0,0,1.0),bev=.03)]+[box(.84,.05,.14,m,(0,.42,z),bev=.01) for z in(1.4,1.7,2.0)]
    if kind==1:
        P=[tube([(.46*math.cos(a)*1.1,.46*math.sin(a)*1.1,0),(.40*math.cos(a),.40*math.sin(a),.98)],.035,m) for a in(.8,2.35,3.9,5.5)]+[obj('m',lathe('m',[(.01,0),(.5,0),(.52,.04),(.5,.08),(.01,.06)],seat,48),(0,0,.96))]
        P+=[tube([(r*math.cos(t),.40+.0*t,1.0+h*math.sin(t)) for t in np.linspace(0,math.pi,30)],.032,m) for r,h in((.46,1.15),(.28,.85))]
    if kind==2: P=[box(1.0,.95,.5,seat,(0,0,.75),bev=.14),box(1.0,.25,1.2,seat,(0,.42,1.4),(rad(-7),0,0),.12)]+[box(.2,.95,.45,seat,(x,0,1.1),bev=.09) for x in(-.55,.55)]+[box(.08,.08,.5,m,(x,y,.25),bev=.01) for x in(-.4,.4) for y in(-.36,.36)]
    if kind==3: P=[tube([(x,-.5,.03),(x,.45,.03),(x,-.45,.95),(x,.40,1.0),(x,.55,2.0)][1:] if 0 else [(x,.45,.03),(x,-.48,.03),(x,-.45,.98),(x,.38,1.0),(x,.52,1.95)],.03,m) for x in(-.45,.45)]+[box(.9,.9,.05,seat,(0,-.03,1.02),bev=.02),box(.9,.05,.5,seat,(0,.48,1.7),(rad(-8),0,0),.02)]
    if kind==4: P=[obj('d',lathe('d',[(.01,.92),(.44,.92),(.46,1.0),(.01,1.02)],seat,40))]+[tube([(.5*math.cos(a),.5*math.sin(a),0),(.28*math.cos(a),.28*math.sin(a),.93)],.04,m) for a in(.5,2.6,4.7)]
    for o in P: o.parent=e
    return e
def cup(loc,s=1,fill='#2a140a',m=None,rot=0):
    m=m or mat('sutrang','#f6f1e6',.1,Coat_Weight=1);e=obj('tach',None,loc,(0,0,rot),s)
    for o in [obj('dia',lathe('dia',smoothprof([(.01,.0),(.22,.0),(.40,.05),(.46,.09)],6)+[(.45,.11),(.22,.03),(.01,.03)],m,64)),obj('t',lathe('t',smoothprof([(.01,.04),(.13,.04),(.16,.08),(.26,.26),(.29,.42)],8)+[(.275,.42),(.24,.26),(.14,.1),(.01,.08)],m,64)),obj('cf',lathe('cf',[(.01,0),(.265,0)],mat('caphe',fill,.08),48),(0,0,.36)),tube([(.25+.15*math.sin(t),0,.27+.11*math.cos(t)) for t in np.linspace(.15,math.pi-.1,16)],.026,m)]: o.parent=e
    return e
def modern():
    sea(mat('song','#0e1a2c',.05),2000,0,.9,.22);g=random.Random(8);ms=[winmat('w%d'%i,c,l,i,e) for i,(c,l,e) in enumerate([('#2b3240',.42,3.2),('#3a3038',.5,3.0),('#20303c',.34,3.4),('#4a4038',.4,2.6)])]
    box(700,420,3,mat('kem','#1a1d26',.9),(30,290,.2),bev=0);lp=emis('dn','#ffcf8a',14)
    for i in range(70): obj('d',lathe('d',sphere(.34,6),lp,8),(-170+i*6,79.6,3.4))
    for r in range(8):
        for i in range(34):
            x=-180+i*11.5+g.uniform(-2,2);y=90+r*19+g.uniform(-4,4);c=math.exp(-((x-34)/44)**2);h=g.uniform(9,24)+c*g.uniform(22,78)*(1 if r else .35);w=g.uniform(7,10.5);m=g.choice(ms);uvbox(w,w,h,m,(x,y,1.5),42,76)
            if h>44: q=w*.68;uvbox(q,q,h*.22,m,(x,y,1.5+h),42,76);uvbox(q*.55,q*.55,h*.1,m,(x,y,1.5+h*1.22),42,76)
    # tháp Art Deco cao nhất
    X,Y=30,120;z=1.5
    for w,h in((17,58),(13,30),(9,18),(6,9)): uvbox(w,w,h,ms[3],(X,Y,z),42,76);z+=h
    sp=mat('chop','#c8d0da',.2,1)
    for k in range(6): obj('ch',lathe('ch',[(3.2-k*.5,0),(3.0-k*.5,2.2),(.01,2.4)],sp,24),(X,Y,z+k*2.0))
    obj('kim',lathe('kim',[(.35,0),(.04,20)],sp,8),(X,Y,z+12));light('AREA',(X-10,Y-22,z-4),(X,Y,z+6),9000,'#ffdca8',8)
    # cầu treo
    br=mat('cau','#2a2c36',.6)
    for x in(-96,-28): [box(2.6,3,44,br,(x,72+q,22),bev=.1) for q in(-4,4)];[box(2.2,8,2,br,(x,72,zz),bev=.1) for zz in(18,32,43)]
    box(190,9,1.0,br,(-82,72,15),bev=0)
    for q in(-4.4,4.4):
        for a,b,s in((-96,-28,1),(-164,-96,0),(-28,30,0)):
            pts=[]
            for t in np.linspace(0,1,30): x=a+(b-a)*t;zz=17+27*(2*t-1)**2 if s else (17+27*(t**2 if a<-100 else (1-t)**2));pts.append((x,72+q,zz))
            tube(pts,.28,br);[tube([p,(p[0],p[1],15)],.06,br) for p in pts[1:-1]]
    for i in range(42): obj('d',lathe('d',sphere(.28,6),lp,8),(-172+i*4.6,67.2,16.6))
    sky(1.5,-25,.16,1,3,clouds=(1.9,3.3,0),cover=.44,ctint='#e0708a',cst=.75);light('SUN',(-30,-40,40),(0,60,0),.5,'#8fa4e0',5);haze('#50446a',620,('dn','w0','w1','w2','w3'));cam((-20,-62,9),(1,80,31),27)
def husserl():
    W=mat('tuong','#e9e2d2',.95);box(30,.2,14,W,(0,8,7),bev=0);tb=mat('ban','#f2ece0',.6);box(12,5,.2,tb,(3.4,1.2,1.7),bev=.05);G=mat('guong','#ffffff',.005,1);fr=mat('kh','#2b5d8c',.4);rd=mat('do','#c9341f',.1,Coat_Weight=1);yl=mat('vang','#f0b822',.5);X,Y=2.9,.9
    for a,r in((-52,2.6),(0,2.5),(52,2.6)):
        an=rad(a);x=X+r*math.sin(an);y=Y+r*math.cos(an)*.95;e=obj('g',None,(x,y,3.35),(0,0,-an));[setattr(o,'parent',e) for o in [box(1.95,.06,2.9,G,(0,-.04,0),bev=0),box(2.15,.1,3.1,fr,(0,.04,0),bev=.03)]]
    cup((X,Y,1.8),1.45,'#2a140a',rd,-.5)
    obj('cau',lathe('cau',sphere(.3,24),yl,48),(5.7,-.2,2.1));box(.55,.55,.55,mat('xanh','#2f7f78',.5),(.45,.1,2.08),(0,0,.5),.02);obj('non',lathe('non',[(.3,0),(.01,.72)],mat('den','#1d1b1a',.5),48),(5.0,-.75,1.8))
    light('AREA',(-4,-3,7),(3,1,2),420,'#fff2dc',2.5);light('AREA',(8,-4,6),(3,1,2),130,'#bcd4ff',4);light('AREA',(3,2,9),(3,1,2),160,'#ffffff',5);flat('#c8c4bc',.25);cam((-.9,-6.3,3.9),(1.3,1,2.65),29,6,7.2)
def russell():
    # Trái đất nhìn từ quỹ đạo
    e=mat('dat','#1a4a7a',.35);n=noise(e,1.15,12,.62);c=ramp(e,n,[(.49,'#0c2f5c'),(.515,'#1d6a86'),(.53,'#8a8a50'),(.6,'#4f6a34'),(.72,'#a88a5c')]);p=e.node_tree.nodes['Principled BSDF'];e.node_tree.links.new(c,p.inputs['Base Color']);R=60;loc=(46,118,-44);o=obj('td',lathe('td',sphere(1,96),e,160),loc,(.4,.3,1.2),R)
    cl=bpy.data.materials.new('may');t=cl.node_tree;L=t.links;tc=t.nodes.new('ShaderNodeTexCoord');nz=t.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=2.2;nz.inputs['Detail'].default_value=13;nz.inputs['Roughness'].default_value=.64;nz.inputs['Distortion'].default_value=1.3;L.new(tc.outputs['Object'],nz.inputs['Vector']);rp=t.nodes.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].position=.5;rp.color_ramp.elements[1].position=.68;L.new(nz.outputs[0],rp.inputs[0]);df=t.nodes.new('ShaderNodeBsdfDiffuse');df.inputs[0].default_value=(1,1,1,1);tr=t.nodes.new('ShaderNodeBsdfTransparent');mx=t.nodes.new('ShaderNodeMixShader');L.new(rp.outputs[0],mx.inputs[0]);L.new(tr.outputs[0],mx.inputs[1]);L.new(df.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],t.nodes['Material Output'].inputs[0]);obj('may',lathe('may',sphere(1,96),cl,160),loc,(0,.5,0),R*1.008)
    at=bpy.data.materials.new('kq');t=at.node_tree;L=t.links;lw=t.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;rp=t.nodes.new('ShaderNodeValToRGB');E=rp.color_ramp.elements;E[0].position=.55;E[0].color=(0,0,0,1);E[1].position=1;E[1].color=(0,0,0,1);x=E.new(.80);x.color=(.16,.40,1,1);L.new(lw.outputs['Facing'],rp.inputs[0]);em=t.nodes.new('ShaderNodeEmission');em.inputs[1].default_value=1.0;L.new(rp.outputs[0],em.inputs[0]);tr=t.nodes.new('ShaderNodeBsdfTransparent');ad=t.nodes.new('ShaderNodeAddShader');L.new(em.outputs[0],ad.inputs[0]);L.new(tr.outputs[0],ad.inputs[1]);L.new(ad.outputs[0],t.nodes['Material Output'].inputs[0]);obj('kq',lathe('kq',sphere(1,64),at,120),loc,(0,0,0),R*1.045)
    # ấm trà sứ
    w_,h_=1600,420;yy,xx=np.mgrid[0:h_,0:w_]/h_;a=np.ones((h_,w_,3),np.float32)*np.array([.93,.92,.88]);bl=np.array([.02,.10,.42]);u=(xx*2)%1-.5;
    for k in range(8): th=k*math.pi/4;dx=u-.27*math.cos(th)*.55;dy=(yy-.5)-.27*math.sin(th)*.55;r=np.hypot(dx*math.cos(th)+dy*math.sin(th),(-dx*math.sin(th)+dy*math.cos(th))*1.9);a[r<.115]=bl;a[r<.07]=(.35,.5,.85)
    a[np.hypot(u,yy-.5)<.055]=(.85,.55,.10);[a.__setitem__(np.abs(yy-v)<w2,bl) for v,w2 in((.10,.018),(.16,.007),(.88,.018),(.82,.007))];a[(np.abs(yy-.94-.018*np.sin(xx*60))<.01)]=bl
    sv=texmat('su',a,.08,Coat_Weight=1);prof=smoothprof([(.35,0),(.62,.08),(1.0,.45),(1.08,.85),(.9,1.28),(.56,1.52),(.5,1.56)],9);me=lathe('am',prof,sv,128);uv=me.uv_layers.new(name='U');li=np.zeros(len(me.loops),int);me.loops.foreach_get('vertex_index',li);co=np.zeros(len(me.vertices)*3);me.vertices.foreach_get('co',co);co=co.reshape(-1,3);U=np.stack([(np.arctan2(co[:,1],co[:,0])/(2*np.pi))%1,co[:,2]/1.56],-1)[li];
    for f in range(len(me.polygons)):
        s=slice(f*4,f*4+4);q=U[s,0]
        if len(q)==4 and q.max()-q.min()>.5: U[s,0]=np.where(q<.5,q+1,q)
    U[:,0]=U[:,0]*(h_*3/w_*1.27)*1.0;uv.data.foreach_set('uv',U.ravel())
    e=obj('amt',None,(3.3,6.2,2.15),(rad(-20),rad(24),rad(-28)),1.0);wh=mat('sut','#efece2',.08,Coat_Weight=1);gd=mat('vangk','#d6a23a',.15,1)
    for o in [obj('am',me),obj('nap',lathe('nap',smoothprof([(.52,1.55),(.42,1.68),(.15,1.80),(.07,1.84),(.13,1.94),(.01,2.02)],8),wh,64)),bez([(.9,0,.5),(1.35,0,.68),(1.55,0,1.15),(1.86,0,1.48)],.16,wh,rs=[1.5,1.05,.75,.62]),bez([(-.78,0,1.36),(-1.25,0,1.45),(-1.62,0,1.05),(-1.42,0,.60),(-.98,0,.46)],.085,wh),obj('v',lathe('v',[(.55,1.53),(.58,1.55),(.55,1.58)],gd,64)),obj('v2',lathe('v2',[(.36,-.01),(.40,.01),(.36,.03)],gd,64))]: o.parent=e
    stars(3600);flat('#02040a',.25);light('SUN',(-30,10,26),(20,60,-10),6.5,'#fff4e0',.5);light('AREA',(7,3,-3),(3.3,6.2,2.8),60,'#5f8fe0',3);cam((-.9,-3.6,2.6),(.9,6,2.35),33)
def wittgenstein():
    wd=wood('banmoc','#5a3a20','#a87a48',(.5,5,5),.6);hw=wood('canb','#8a5a2c','#d0a066',(5,5,.6),.4);st=mat('thep','#a8adb4',.28,1);dk=mat('thepd','#3a3d42',.4,1);rd=mat('son','#b4301c',.35,Coat_Weight=.4);B=mat('dong','#c0923c',.25,1);W=stone('tuong','#5d7a74','#43605a',.5,.95,.25,.03);box(30,.3,12,W,(0,4.6,4),bev=0);box(14,5,.35,wd,(3,1.5,1.3),bev=.04);T=1.48
    # thùng đồ nghề
    X,Y=3.5,2.5;e=obj('th',None,(X,Y,T),(0,0,rad(-9)));P=[box(3.6,1.4,.08,hw,(0,0,.05),bev=.01)]+[box(3.6,.09,.75,hw,(0,q*.66,.42),bev=.02) for q in(-1,1)]+[box(.1,1.4,1.1 ,hw,(q*1.76,0,.55),bev=.02) for q in(-1,1)]+[box(.1,.5,.7,hw,(q*1.76,0,1.3),bev=.05) for q in(-1,1)]+[obj('tc',lathe('tc',[(.01,-1.85),(.07,-1.85),(.07,1.85),(.01,1.85)],wd,20),(0,0,1.5),(0,rad(90),0))]
    # dụng cụ dựng trong thùng
    def driver(x,y,rx,ry,c): q=obj('tv',None,(x,y,.2),(rx,ry,0));[setattr(o,'parent',q) for o in [obj('c',lathe('c',[(.035,0),(.035,.9)],st,16)),obj('g',lathe('g',smoothprof([(.05,.85),(.10,.95),(.11,1.25),(.08,1.45),(.01,1.5)],6),mat('cantv'+c,c,.25,Coat_Weight=1),24,lambda t,z:1+.07*math.cos(6*t)))]];return q
    P+=[driver(-1.2,.1,-.15,-.14,'#d8a41c'),driver(-.95,-.25,.1,.05,'#1f5f8a')]
    V=[];F=[];n=34
    for i in range(n+1): x=i/n*2.1;V+=[(x,0,.0-(.05 if i%2 else 0)),(x,0,.28+.32*(1-i/n))]
    F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)];o=obj('cua',mesh('cua',V,F,st),(-.45,.25,.62),(0,rad(-24),0));so=o.modifiers.new('s','SOLIDIFY');so.thickness=.02;P.append(o);o=box(.62,.1,.72,wd,(-.68,.25,.72),(0,rad(-24),0),.1);P.append(o)
    for o in P: o.parent=e
    # búa, kìm, thước, đinh, hũ keo trên bàn
    b=obj('bua',None,(1.95,.05,T+.14),(0,0,rad(28)),1.1);[setattr(o,'parent',b) for o in [obj('cb',lathe('cb',smoothprof([(.05,0),(.085,.4),(.06,1.4),(.06,2.1),(.01,2.12)],6),hw,20),(0,0,0),(0,rad(90),0)),obj('db',lathe('db',[(.01,-.40),(.15,-.40),(.16,-.28),(.11,-.2),(.11,.15),(.01,.15)],dk,24),(2.0,0,0),(rad(90),0,0))]+[bez([(2.0,.1,0),(2.0+q*.05,.35,.02),(2.0+q*.10,.62,-.08)],.06,dk,rs=[1.5,1,.4]) for q in(-1,1)]]
    k=obj('kim',None,(4.55,-.05,T+.08),(0,0,rad(-150)),1.0);[setattr(o,'parent',k) for o in [bez([(0,0,0),(-.55,q*.20,0),(-1.25,q*.26,0)],.075,rd,rs=[1,1.1,.9]) for q in(-1,1)]+[bez([(-.05,q*.04,0),(.25,q*.10,0),(.62,q*.02,0)],.085,st,rs=[1.3,1.2,.5]) for q in(-1,1)]+[obj('dt',lathe('dt',[(.01,-.1),(.14,-.1),(.14,.1),(.01,.1)],st,24))]]
    a=np.ones((60,1200,3),np.float32)*np.array([.90,.70,.22]);[a.__setitem__((slice(60-(34 if i%10==0 else 24 if i%5==0 else 15),60),slice(i*10,i*10+2)),0) for i in range(120)];tm=texmat('thuoc',a,.5);me=mesh('tc',[(0,0,0),(3.1,0,0),(3.1,.24,0),(0,.24,0)],[(0,1,2,3)],tm);uv=me.uv_layers.new(name='U');[setattr(l,'uv',c) for l,c in zip(uv.data,[(0,0),(1,0),(1,1),(0,1)])];obj('tc',me,(2.5,-.62,T+.03),(0,0,rad(5)));box(3.1,.24,.025,hw,(2.5+1.55*math.cos(rad(5))-.12*math.sin(rad(5)),-.62+1.55*math.sin(rad(5))+.12*math.cos(rad(5)),T+.013),(0,0,rad(5)),0)
    obj('hu',lathe('hu',smoothprof([(.01,0),(.3,.0),(.34,.1),(.34,.5),(.3,.6),(.33,.66)],6)+[(.29,.64),(.28,.5),(.01,.5)],mat('men','#2f7f78',.2,Coat_Weight=1),48),(6.1,.7,T));tube([(6.05,.7,T+.4),(6.35,.62,T+1.35)],.045,hw)
    for i in range(18): x=random.gauss(.95,.35);y=random.gauss(-.35,.25);a=random.random()*6;tube([(x,y,T+.03),(x+.32*math.cos(a),y+.32*math.sin(a),T+.03)],.016,dk);obj('md',lathe('md',[(.01,-.01),(.04,-.01),(.04,.01),(.01,.01)],dk,12),(x,y,T+.045),(0,rad(90),a))
    for i,(x,z) in enumerate([(-1.0,5.2),(.4,5.0),(5.8,5.3)]): tube([(x,4.4,z),(x,4.3,z+.1)],.03,dk)
    light('AREA',(-3,-3,7),(3,1.5,1.6),420,'#ffe6bd',1.8);light('AREA',(8,-2,6),(3,1.5,1.6),150,'#a8c8ff',3);flat('#56605e',.22);cam((-.6,-5.2,4.4),(1.55,1.4,2.0),29,5.5,7)
def fir(m,mt,h=9,n=5200):
    p=[]
    for _ in range(n):
        u=random.random()**.7;z=h*(.1+.9*u);k=(z*1.25)%1;r=h*.21*(1-u)**.9*(.45+.55*(1-k))+.05;rr_=r*random.random()**.45;a=random.random()*6.28;p.append((rr_*math.cos(a),rr_*math.sin(a),z-.22*rr_))
    return leaves('linh',p,.20,m,-.2),tube_mesh(h,mt)
def tube_mesh(h,mt): return lathe('tl',[(.16,-.5),(.10,h*.5),(.01,h)],mt,8)
def heidegger():
    S=mat('tuyet','#eef3fb',.8,Subsurface_Weight=.15);hf=lambda x,y:np.clip((y-6)/34,0,1)**1.4*9+1.3*(fbm(x/12,y/12,5)-.5)+np.clip((np.abs(x-4)-9)/30,0,1)*5-np.exp(-(((x-5)/5)**2+((y-20)/4)**2))*.4;grid('g',-60,70,-8,110,420,400,hf,S);d=dropf(hf);X,Y=5.2,20;z=d(X,Y)+.1
    wl=wood('go','#3a2416','#7a5232',(4,4,.4),.7);tr=mat('trang','#dfe5ea',.6);wn=emis('cso','#ffb85a',9);S2=stone('mong','#8a8a88','#5e5e60',.7,.9,.5,.06)
    box(8.4,5.6,.9,S2,(X,Y,z+.2),bev=.04);box(8,5.2,2.6,wl,(X,Y,z+1.9),bev=.02);[box(8.06,5.26,.03,mat('khe','#20140c',.9),(X,Y,z+.9+i*.26),bev=0) for i in range(8)]
    a,b,h=5.1,4.0,z+3.1;obj('mai',mesh('mai',[(X-a,Y-b,h-.5),(X+a,Y-b,h-.5),(X+a,Y+b,h-.5),(X-a,Y+b,h-.5),(X-a+1.6,Y,h+2.9),(X+a-1.6,Y,h+2.9)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],wl));o=obj('tm',mesh('tm',[(X-a-.05,Y-b-.05,h-.42),(X+a+.05,Y-b-.05,h-.42),(X+a+.05,Y+b,h-.42),(X-a-.05,Y+b,h-.42),(X-a+1.6,Y,h+3.0),(X+a-1.6,Y,h+3.0)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],S));so=o.modifiers.new('s','SOLIDIFY');so.thickness=.38;so.offset=1;bv=o.modifiers.new('b','BEVEL');bv.width=.16;bv.segments=3
    for x in(-2.7,-.9,2.4): box(1.0,.1,1.0,wn,(X+x,Y-2.63,z+2.0),bev=0);[box(.06,.14,1.1,tr,(X+x+q,Y-2.66,z+2.0),bev=0) for q in(-.52,0,.52)];[box(1.1,.14,.06,tr,(X+x,Y-2.66,z+2.0+q),bev=0) for q in(-.52,0,.52)];light('AREA',(X+x,Y-2.9,z+2),(X+x,Y-8,z-1),70,'#ffb055',1)
    box(.95,.1,2.0,mat('cua','#3f6a4a',.6),(X+.85,Y-2.62,z+1.6),bev=.01);box(.8,.8,1.7,S2,(X+1.4,Y+.9,h+2.9),bev=.04);smoke((X+1.4,Y+.9,h+3.7),9,.3,(-.9,0),9,.75,'#c8ccd8',4)
    # giếng nước với ngôi sao gỗ
    gx,gy=.2,15.2;gz=d(gx,gy);box(1.9,.7,.6,wl,(gx,gy,gz+.35),bev=.04);box(.22,.22,1.9,wl,(gx,gy+.45,gz+.95),bev=.02);box(.1,.5,.1,wl,(gx,gy+.2,gz+1.5),bev=.01);o=box(.34,.34,.34,mat('sao','#d8b070',.6),(gx,gy+.45,gz+2.1),(rad(45),rad(35),0),.01)
    f=[fir(mat('la%d'%i,c,.8),mat('thanl','#3a2a20',.9)) for i,c in enumerate(['#1e3a30','#28483a','#183028'])];sn=leaves('tt',[(r*math.cos(a),r*math.sin(a),zz) for _ in range(1500) for u in [random.random()] for a in [random.random()*6.28] for zz in [9*(.12+.88*u)] for r in [(9*.21*(1-u)**.9*(.45+.55*(1-(zz*1.25)%1)))*random.uniform(.8,1.02)]],.24,S,.9)
    k=0
    while k<230:
        x=random.uniform(-46,60);y=random.uniform(6,78)
        if abs(x-4)<9+max(0,(y-26))*-.35 and y<32 or (x>-9 and y<15) : continue
        s=random.uniform(.9,1.75);zz=d(x,y);r=random.random()*6
        for o in random.choice(f)+(sn,): obj('l',o,(x,y,zz-.2),(0,0,r),s)
        k+=1
    for i in range(9): x=-.9+i*.42+.15*(i%2);y=3+i*1.25;obj('dc',lathe('dc',[(.01,0),(.17,.0),(.19,.03)],mat('dcm','#9fb4d8',.9),16),(x,y,d(x,y)+.015),(0,0,0),(.8,1.4,1))
    stars(1900);grad('#5a78b8','#1c3270','#0a1230',.62);light('SUN',(-24,-16,34),(6,20,0),1.15,'#a8c0f4',2);haze('#4a62a0',260,('star','cso','haze0'));cam((-2.5,-7.5,d(-2.5,-7.5)+3.0),(1.1,16,4.2),28)
def sartre():
    F=stone('via','#5c6070','#3a3e4c',.7,.55,.4,.04);box(60,60,.2,F,(0,15,-.1),bev=0);n=mat('mach','#20222c',.9)
    for i in range(20): box(60,.03,.01,n,(0,-4+i*1.4,.005),bev=0)
    wl=mat('tg','#2c4a3e',.5,Coat_Weight=.3);wn=emis('cso','#ffb866',1.5);X0=-7
    for i in range(6):
        x=X0+i*3.6;box(.35,.4,5.2,wl,(x,8,2.6),bev=.03);box(3.3,.1,3.3,wn,(x+1.8,8.1,2.75),bev=0);box(3.3,.3,1.0,wl,(x+1.8,8,.5),bev=.03);[box(.06,.2,3.3,wl,(x+1.8+q,7.95,2.7),bev=0) for q in(-.8,.8)]
    box(24,.5,1.1,wl,(3.5,7.9,5.2),bev=.04);aw=[mat('bat0','#c93a22',.9),mat('bat1','#f2e6ca',.9)]
    for i in range(44): x=-7+i*.5;obj('b',mesh('b',[(x,7.7,5.1),(x+.5,7.7,5.1),(x+.5,4.9,4.05),(x,4.9,4.05),(x+.5,4.88,3.7),(x,4.88,3.7)],[(0,1,2,3),(3,2,4,5)],aw[i%2]))
    gl=emis('chucaf','#ffd99a',5);
    # bàn tròn cẩm thạch
    mb=marble('mb','#efe8da','#9a9088',1.6,.12);ir=mat('satb','#16181c',.4,.7);tx,ty=3.0,1.0
    def tab(x,y): obj('mt',lathe('mt',[(.01,1.62),(1.0,1.62),(1.03,1.67),(1.0,1.72),(.01,1.72)],mb,72),(x,y,0));obj('vn',lathe('v',[(1.02,1.62),(1.06,1.64),(1.06,1.70),(1.02,1.72)],mat('dongv','#c8963c',.2,1),72),(x,y,0));obj('ch',lathe('ch',smoothprof([(.5,0),(.42,.06),(.09,.16),(.07,.9),(.09,1.5),(.3,1.62)],6),ir,32),(x,y,0))
    tab(tx,ty);cn=mat('may','#8a4a22',.45);st=mat('mayd','#d8b070',.7);chair((1.35,1.15,0),rad(95),cn,st,1,1.08);chair((4.7,1.5,0),rad(-62),cn,st,1,1.08)
    for x,y in((8.0,3.6),(-2.6,5.0),(5.2,5.4)): tab(x,y);chair((x-1.5,y+.2,0),rad(95),cn,st,1,1.05);chair((x+1.4,y+.5,0),rad(-80),cn,st,1,1.05)
    cup((tx-.35,ty-.3,1.72),.78,rot=2.2);obj('ly',lathe('ly',[(.16,0),(.17,.02),(.13,.5),(.145,.55),(.135,.55),(.12,.05),(.01,.04)],mat('tt','#ffffff',0,Transmission_Weight=1,IOR=1.45),48),(tx+.35,ty+.25,1.72));pp=mat('giay','#f2e8d0',.9);o=box(.62,.85,.05,mat('so','#22324a',.6),(tx+.25,ty-.42,1.75),(0,0,-.3),.01);box(.58,.8,.01,pp,(tx+.25,ty-.42,1.782),(0,0,-.3),0);tube([(tx+.05,ty-.3,1.81),(tx+.45,ty-.62,1.81)],.018,mat('but','#0e0e10',.2))
    obj('gt',lathe('gt',smoothprof([(.01,0),(.2,0),(.24,.05),(.22,.09)],5)+[(.19,.04),(.01,.03)],mat('gt','#c93a22',.3,Coat_Weight=1),48),(tx-.35,ty+.45,1.72));tube([(tx-.5,ty+.45,1.81),(tx-.22,ty+.5,1.79)],.02,pp);smoke((tx-.52,ty+.45,1.82),1.5,.05,(.25,0),6,.55,'#d8dce4',9)
    # đèn đường, phố đêm
    ld=emis('dd','#ffe0a8',16);obj('cd',lathe('cd',smoothprof([(.24,0),(.2,.3),(.08,.7),(.06,4.9)],6),ir,20),(-1.6,3.2,0));obj('bd',lathe('bd',sphere(.24,14),ld,24),(-1.6,3.2,5.1));light('POINT',(-1.6,2.8,4.7),(0,0,0),420,'#ffd59a',.3)
    light('AREA',(4,7.2,3),(3.5,0,.5),900,'#ffbf70',6);light('AREA',(-4,-4,6),(3,1,1),220,'#7fa0e8',3);flat('#16203c',.35);haze('#1a2340',45,('cso','dd'));cam((-.9,-5.0,3.5),(1.05,1.6,2.2),27,3.5,6.6)
def arendt():
    F=stone('san','#cfc6b4','#a89f8e',.5,.45,.25,.02);box(60,60,.2,F,(0,10,-.1),bev=0);W=stone('tg','#b9c4cc','#93a2ae',.4,.95,.2,.02)
    obj('tuong',lathe('tuong',[(24,0),(24,16)],W,160),(3.5,9,0));X,Y=3.6,4.2;wd=wood('ban','#6a3c1e','#b87a44',(.5,5,5),.3);obj('mt',lathe('mt',[(.01,1.66),(2.55,1.66),(2.62,1.72),(2.55,1.80),(.01,1.80)],wd,128),(X,Y,0));obj('ch',lathe('ch',smoothprof([(1.1,0),(.9,.12),(.28,.35),(.34,.9),(.24,1.3),(.9,1.66)],8),wd,64),(X,Y,0))
    c=[('#1d1b1a','#c93a22',0),('#8a4a22','#d8b070',1),('#5a3a22','#17324d',2),('#b8bcc2','#f0b822',3),('#a87a48','#a87a48',4),('#2f7f78','#2f7f78',0),('#e8e0d0','#d8d0be',1),('#5a3a22','#7c1f2a',2),('#1d1b1a','#8a9a3c',3),('#c8963c','#e6d8b8',0)]
    for i,(a,b,k) in enumerate(c): an=i*2*math.pi/10+.22;R=3.75+random.uniform(-.1,.25);chair((X+R*math.cos(an),Y+R*math.sin(an),0),an-math.pi/2+random.gauss(0,.1),mat('k%d'%i,a,.4,.8 if k==3 else 0),mat('s%d'%i,b,.7),k,1.08)
    pp=mat('giay','#f6efdc',.9);[box(.5,.7,.012,pp,(X+1.55*math.cos(a)+random.gauss(0,.1),Y+1.55*math.sin(a),1.81+.012*(i%3)),(0,0,a+random.random()),0) for i,a in enumerate(np.linspace(0,6.1,13))];obj('bn',lathe('bn',smoothprof([(.01,0),(.3,0),(.42,.18),(.5,.4)],6)+[(.46,.4),(.3,.06),(.01,.05)],mat('men','#2b5d8c',.15,Coat_Weight=1),64),(X,Y,1.8))
    for i in range(7): a=i*1.0;obj('cam',lathe('cam',sphere(.15,14),mat('cam%d'%i,['#e8862a','#d8a41c'][i%2],.5),24),(X+.22*math.cos(a)*(i>0),Y+.22*math.sin(a)*(i>0),2.02+(.14 if i==0 else 0)))
    for i,(x,y) in enumerate([(2.0,-.9),(5.9,-.6),(6.8,1.2)]): cup((X+1.9*math.cos(i*2.2-2),Y+1.9*math.sin(i*2.2-2),1.8),.55)
    light('SPOT',(X+.5,Y+1,13),(X,Y,0),9500,'#fff0d4',spot_size=rad(58),spot_blend=.55,shadow_soft_size=.9);light('AREA',(-7,-5,8),(3,4,1),420,'#a8c0ec',5);flat('#3a4458',.35);haze('#46566c',90);cam((-3.4,-8.6,6.6),(.5,4.3,1.9),26)
def beauvoir():
    W=stone('tg','#7c3a3e','#5e282e',.4,.95,.25,.02);wd=wood('go2','#3a2012','#8a552e');wt=mat('trang','#e9dfcc',.5);x0,x1=.7,6.3;F=wood('san','#2e1e12','#6a4628',(.5,4,4),.45);box(24,18,.3,F,(0,-2,-.15),bev=0)
    for a,b in((-12,x0),(x1,12)): box(b-a,.5,10,W,((a+b)/2,4,5),bev=.02)
    box(x1-x0,.5,1.5,W,((x0+x1)/2,4,.75),bev=0);box(x1-x0,.5,2.2,W,((x0+x1)/2,4,8.9),bev=0)
    for x in(x0,(x0+x1)/2,x1): box(.16,.5,6.4,wt,(x,3.9,4.65),bev=.02)
    for z in(1.5,3.4,7.8): box(x1-x0+.2,.5,.14,wt,((x0+x1)/2,3.9,z),bev=.02)
    # máy chữ
    bl=mat('mc','#15191e',.22,Coat_Weight=1);ch=mat('crom','#c8ccd0',.15,1);key=mat('phim','#f4ecd8',.35);box(6.6,2.4,.16,wd,(3.5,.7,1.7),bev=.04);[box(.18,.18,1.65,wd,(x,y,.82),bev=.03) for x in(.4,6.6) for y in(-.3,1.7)]
    e=obj('mchu',None,(3.0,.75,1.78),(0,0,rad(16)),1.25);P=[box(1.55,1.35,.16,bl,(0,0,.1),bev=.06),box(1.5,.62,.50,bl,(0,.28,.38),bev=.1),box(1.5,.5,.22,bl,(0,-.02,.28),(rad(24),0,0),.06),obj('ql',lathe('ql',[(.01,-.86),(.115,-.86),(.115,.86),(.01,.86)],mat('cs','#0c0c0e',.5),40),(0,.40,.78),(0,rad(90),0))]+[obj('nm',lathe('nm',[(.01,-.07),(.13,-.07),(.13,.07),(.01,.07)],bl,24,lambda t,z:1+.05*math.cos(14*t)),(q*.95,.40,.78),(0,rad(90),0)) for q in(-1,1)]+[box(1.9,.05,.06,ch,(0,.55,.70),bev=.01),tube([(-.95,.40,.84),(-1.08,.22,.98)],.025,ch)]
    for r in range(4):
        for k in range(10 if r<3 else 1):
            if r<3: x=-.58+k*.128+r*.035-.02;y=-.28-r*.135;z=.34-r*.055;P+=[obj('ph',lathe('ph',[(.01,.0),(.047,0),(.05,.02),(.01,.026)],key,20),(x,y,z)),obj('vp',lathe('vp',[(.047,-.01),(.056,.0),(.05,.022)],ch,20),(x,y,z)),tube([(x,y,z),(x,y+.14,z-.07)],.010,ch)]
            else: P.append(box(.8,.07,.03,bl,(0,-.70,.16),bev=.012))
    pp=mat('giay','#fbf5e6',.9);V=[];Fq=[]
    for i in range(19): t=i/18;V+=[(-.5,.36+.30*t*t+.02,.88+.95*t),(.5,.36+.30*t*t+.02,.88+.95*t)]
    Fq=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(18)];P.append(obj('tg',mesh('tg',V,Fq,pp,True)));ik=mat('muc','#3a3430',.9)
    for i in range(8): t=.28+i*.085;P.append(box(.74 if i%4!=3 else .4,.004,.014,ik,(0 if i%4!=3 else -.17,.36+.30*t*t+.008,.88+.95*t),(rad(-25*t),0,0),0))
    for o in P: o.parent=e
    for i in range(16): box(.85,1.15,.011,pp,(4.85+random.gauss(0,.02),.75+random.gauss(0,.02),1.79+i*.012),(0,0,-.12+random.gauss(0,.05)),0)
    cup((1.35,.35,1.78),.75,rot=2.6);books((5.95,1.0,1.78),5,.75,1.0,21);obj('lo',lathe('lo',smoothprof([(.01,0),(.16,0),(.2,.2),(.1,.5),(.12,.62)],6),mat('mlo','#2b5d8c',.15,Coat_Weight=1),40),(1.0,1.45,1.78))
    for i in range(7): a=i*.9;bez([(1.0,1.45,2.3),(1.0+.1*math.cos(a),1.45+.1*math.sin(a),2.75),(1.0+.34*math.cos(a),1.45+.26*math.sin(a),3.0+.1*(i%3))],.016,mat('cg','#4f7a3a',.7));[obj('ch',lathe('ch',smoothprof([(.01,0),(.09,.05),(.13,.16),(.06,.13),(.01,.08)],6),mat('hoa%d'%(i%2),['#e6b822','#f4ead0'][i%2],.7),16,lambda t,z:1+.15*math.cos(5*t)),(1.0+.34*math.cos(a),1.45+.26*math.sin(a),2.95+.1*(i%3)))]
    # mái nhà Paris và tháp Eiffel
    zn=mat('kem','#5a6a80',.45,.3);sw=stone('tp','#d8c8aa','#b8a688',.4,.9,.2,.02);wn=emis('cso','#ffc476',4);ck=mat('ong','#b0603c',.8);g=random.Random(3)
    for i in range(90):
        r=i//15;x=-46+(i%15)*9.5+g.uniform(-1,1);y=26+r*15;w=9;h=g.uniform(10,13);z=-17-r*.6;box(w,8,h,sw,(x,y,z+h/2),bev=0);a,b=w/2+.2,4.2;t=z+h;obj('mai',mesh('m',[(x-a,y-b,t),(x+a,y-b,t),(x+a,y+b,t),(x-a,y+b,t),(x-a,y-b+1.1,t+3.2),(x+a,y-b+1.1,t+3.2),(x+a,y+b-1.1,t+3.2),(x-a,y+b-1.1,t+3.2),(x-a,y,t+4.2),(x+a,y,t+4.2)],[(0,1,5,4),(4,5,9,8),(2,3,7,6),(6,7,8,9),(1,2,6,5),(5,6,9),(3,0,4,7),(7,4,8)],zn))
        for k in(-2.6,0,2.6): box(1.2,.9,1.7,sw,(x+k,y-b+.55,t+1.5),bev=.02);box(.75,.06,1.15,wn if g.random()<.5 else mat('kd','#26303c',.1),(x+k,y-b+.08,t+1.5),bev=0)
        box(2.4,.9,1.9,sw,(x+g.uniform(-3,3),y,t+4.6),bev=.02);[obj('oc',lathe('oc',[(.16,0),(.13,.8)],ck,10),(x+g.uniform(-3,3),y,t+5.4)) for _ in range(3)]
    ei=mat('ei','#4a3a34',.6);EX,EY,EZ=47,190,-24;wf=lambda z:.5+15.5*(1-z/78)**2.6 if z<78 else .5
    for sx in(-1,1):
        for sy in(-1,1):
            tube([(EX+sx*wf(z),EY+sy*wf(z),EZ+z) for z in np.linspace(0,78,30)],.55,ei)
            for k in range(26): z=k*3;tube([(EX+sx*wf(z),EY+sy*wf(z),EZ+z),(EX-sx*wf(z+3)*(1 if z>24 else -.45),EY+sy*wf(z+3),EZ+z+3)],.22,ei)
    for z,w in((20,1.15),(36,1.25),(76,2.6)): box(2*wf(z)*w,2*wf(z)*w,1.5,ei,(EX,EY,EZ+z),bev=0)
    tube([(EX,EY,EZ+78),(EX,EY,EZ+90)],.3,ei)
    sky(5,20,.17,1,2.4,clouds=(2.4,1.4,0),cover=.44,ctint='#f4a078',cst=1.1);sun(9,22,3,'#ffb27a',1);light('AREA',(3.5,3.3,5),(3,-1,1.5),380,'#ffd0a8',4);light('AREA',(-4,-5,6),(2.5,0,2),330,'#ffe0c0',3.5);haze('#c89a94',420,('cso',));cam((-.95,-5.4,3.75),(1.2,1,2.95),28,5,6.4)
def rawls():
    F=marble('san','#cfd6da','#9aa6ae',.5,.10);box(60,60,.2,F,(0,15,-.1),bev=0);V=[];Fq=[];nx,nz=420,70;X0,X1,H=-9,15,9.5
    for i in range(nx+1):
        x=X0+(X1-X0)*i/nx
        for j in range(nz+1): t=j/nz;f=.30*math.sin(x*3.1+1.3*math.sin(x*.7))+.13*math.sin(x*7.3+2*t)+.25*t*math.sin(x*1.1+3);V.append((x+.1*math.sin(x*5)*t,6+f*(.55+.6*t),H-t*(H+.03)))
    for i in range(nx):
        for j in range(nz): k=i*(nz+1)+j;Fq.append((k,k+nz+1,k+nz+2,k+1))
    vm=bpy.data.materials.new('man');t=vm.node_tree;L=t.links;tl=t.nodes.new('ShaderNodeBsdfTranslucent');tl.inputs[0].default_value=hexc('#f4f0e6');df=t.nodes.new('ShaderNodeBsdfDiffuse');df.inputs[0].default_value=hexc('#eef0ee');mx=t.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.25;L.new(tl.outputs[0],mx.inputs[1]);L.new(df.outputs[0],mx.inputs[2]);tr=t.nodes.new('ShaderNodeBsdfTransparent');m2=t.nodes.new('ShaderNodeMixShader');m2.inputs[0].default_value=1;L.new(tr.outputs[0],m2.inputs[1]);L.new(mx.outputs[0],m2.inputs[2]);L.new(m2.outputs[0],t.nodes['Material Output'].inputs[0]);obj('man',mesh('man',V,Fq,vm,True));tube([(X0-1,6,H+.02),(X1+1,6,H+.02)],.07,mat('thanh','#c8963c',.2,1))
    # bóng sau màn: người và nhà, lớn nhỏ khác nhau
    bk=mat('bong','#14202a',.9);ys=7.1
    def fig(x,s,kind):
        os=[obj('d',lathe('d',sphere(.2,14,1.15),bk,20),(0,0,1.78)),obj('t',lathe('t',smoothprof([(.01,.7),(.27,.72),(.22,1.1),(.28,1.42),(.09,1.56)],6),bk,24),(0,0,0),(0,0,0),(1,.5,1))]
        if kind=='v': os.append(obj('v',lathe('v',[(.52,0),(.24,.9)],bk,24),(0,0,.05),(0,0,0),(1,.4,1)))
        elif kind=='x': os+=[obj('bx',lathe('bx',[(.40,-.03),(.46,-.03),(.46,.03),(.40,.03),(.40,-.03)],bk,40),(0,0,.46),(rad(90),0,0)),box(.6,.1,.1,bk,(.1,0,.75),bev=0),box(.1,.1,.9,bk,(-.28,0,1.1),bev=0),box(.12,.1,.5,bk,(.45,0,.45),bev=0)]
        else: os+=[box(.18,.1,.85,bk,(q*.13,0,.42),bev=.02) for q in(-1,1)]
        if kind=='h': os.append(obj('mu',lathe('mu',[(.33,0),(.33,.03),(.2,.05),(.19,.36),(.01,.37)],bk,24),(0,0,1.95)))
        if kind=='g': os.append(tube([(.34,0,1.2),(.42,0,0)],.03,bk))
        e=obj('e',None,(x,ys,0),(0,0,0),s)
        for o in os: o.parent=e
    for x,s,k in((.1,1.55,'n'),(1.7,1.45,'v'),(3.1,.95,'n'),(4.5,1.5,'x'),(6.1,1.6,'h'),(7.7,1.35,'g'),(8.9,.8,'v'),(-1.5,1.5,'g')): fig(x,s,k)
    # bàn và chiếc bánh chưa chia
    rd=mat('do','#c93a22',.4);X,Y=3.5,1.9;wd=wood('b','#3a2012','#8a552e');obj('mt',lathe('mt',[(.01,1.5),(1.45,1.5),(1.5,1.56),(1.45,1.62),(.01,1.62)],wd,96),(X,Y,0));obj('ch',lathe('ch',smoothprof([(.7,0),(.55,.1),(.14,.25),(.16,1.1),(.5,1.5)],6),wd,40),(X,Y,0));obj('dd',lathe('dd',smoothprof([(.35,0),(.3,.03),(.08,.08),(.08,.25),(.9,.32),(.93,.36)],5)+[(.01,.35)],mat('su','#f4efe2',.1,Coat_Weight=1),80),(X,Y,1.62));obj('bk',lathe('bk',[(.01,0),(.72,0),(.74,.05),(.74,.46),(.68,.54),(.01,.55)],mat('kem','#f6ead2',.5,Subsurface_Weight=.2),96),(X,Y,1.97))
    for i in range(12): a=i*math.pi/6;obj('dau',lathe('dau',sphere(.085,12),mat('ch%d'%(i%1),'#b8241c',.15,Coat_Weight=1),20),(X+.58*math.cos(a),Y+.58*math.sin(a),2.57));obj('kx',lathe('kx',smoothprof([(.01,-.04),(.11,-.03),(.07,.04),(.01,.07)],5),mat('kemt','#ffffff',.5),16),(X+.74*math.cos(a+.26),Y+.74*math.sin(a+.26),2.03))
    kn=mat('dao','#c8ccd0',.12,1);o=box(.95,.015,.11,kn,(X-.55,Y-1.0,1.68),(rad(80),0,.25),.004);o=box(.42,.05,.08,mat('cando','#1d1b1a',.3),(X-1.18,Y-1.16,1.68),(rad(80),0,.25),.02)
    light('AREA',(4,20,4.0),(3.5,6,2.5),9000,'#ffd69a',1.0);light('AREA',(-2,-5,8),(3.5,2,1.5),150,'#a8c4ec',4);light('AREA',(7,-3,7),(3.5,2,1.5),170,'#fff0d8',2);flat('#3a5060',.28);cam((-2.3,-6.6,3.5),(.8,3,2.75),26)
def foucault():
    S=stone('tg','#a8a294','#7a7568',.4,.9,.35,.04);dk=mat('toi','#0e0f12',.95);ir=mat('sat','#1a1c20',.4,.8);X,Y,R=4.5,30,26;n=44;fl=4.3;F_=4
    obj('san',lathe('san',[(.01,0),(R+6,0)],stone('sn','#8a8578','#5e5a50',.3,.8,.3,.04),120),(X,Y,0))
    wn=[emis('o0','#ffe2b0',1.9),emis('o1','#ffd08a',1.2)]
    def face(a0,a1,r,z0,z1,m): return mesh('fc',[(r*math.cos(a0),r*math.sin(a0),z0),(r*math.cos(a1),r*math.sin(a1),z0),(r*math.cos(a1),r*math.sin(a1),z1),(r*math.cos(a0),r*math.sin(a0),z1)],[(0,1,2,3)],m)
    P_=lathe('ng',smoothprof([(.01,0),(.3,0),(.26,.8),(.30,1.35),(.1,1.5),(.17,1.68),(.13,1.9),(.01,1.95)],5),dk,12)
    for f in range(F_):
        z=f*fl;obj('sl',lathe('sl',[(R-1.3,z+fl-.35),(R+5,z+fl-.35),(R+5,z+fl),(R-1.3,z+fl),(R-1.3,z+fl-.35)],S,176),(X,Y,0))
        for r_,h in((R-1.25,.95),(R-1.25,.5)): obj('lc',lathe('lc',[(r_-.03,z+h),(r_+.03,z+h),(r_+.03,z+h+.06),(r_-.03,z+h+.06)],ir,176),(X,Y,0)) if f else None
        for i in range(n):
            a=i*2*math.pi/n;c,s=math.cos(a),math.sin(a);o=box(4.6,.5,fl,S,(X+(R+2.3)*c,Y+(R+2.3)*s,z+fl/2),(0,0,a),0);am=a+math.pi/n
            if math.sin(am)<-.55: continue
            obj('tg',face(a,a+2*math.pi/n,R+4.6,z,z+fl,S),(X,Y,0));w=.045;obj('cs',face(am-w*.75,am+w*.75,R+4.5,z+1.5,z+3.3,wn[(i*7+f)%2]),(X,Y,0))
            rr_=R+.15
            for k in range(8): b=a+(2*math.pi/n)*(k+.5)/8;tube([(X+rr_*math.cos(b),Y+rr_*math.sin(b),z),(X+rr_*math.cos(b),Y+rr_*math.sin(b),z+fl-.35)],.035,ir)
            for h in(1.3,2.7): tube([(X+rr_*math.cos(a),Y+rr_*math.sin(a),z+h),(X+rr_*math.cos(a+2*math.pi/n),Y+rr_*math.sin(a+2*math.pi/n),z+h)],.03,ir)
            if random.random()<.62: b=am+random.gauss(0,.02);obj('p',P_,(X+(R+2.0)*math.cos(b),Y+(R+2.0)*math.sin(b),z),(0,0,0),1.05)
            if f and i%2==0: tube([(X+(R-1.25)*c,Y+(R-1.25)*s,z),(X+(R-1.25)*c,Y+(R-1.25)*s,z+.98)],.03,ir)
    # tháp canh ở giữa: cửa sổ tối, không biết có ai bên trong
    T=stone('th','#d8d0bc','#b0a890',.5,.85,.3,.03);obj('th',lathe('th',[(3.0,0),(3.0,.8),(2.3,1.1),(2.1,7.6),(3.0,8.4),(3.3,8.5),(3.3,9.0),(2.9,9.0),(2.9,9.9)],T,96),(X,Y,0));obj('kt',lathe('kt',[(2.75,9.9),(2.75,12.2)],mat('kinhden','#07090d',.04,Coat_Weight=1),96),(X,Y,0))
    for i in range(16): a=i*math.pi/8;box(.16,.2,2.3,T,(X+2.85*math.cos(a),Y+2.85*math.sin(a),11.05),(0,0,a),.02)
    obj('mm',lathe('mm',[(2.9,12.2),(3.6,12.2),(3.6,12.6),(3.1,12.8),(1.2,14.6),(.3,15.1),(.25,16),(.01,16.6)],mat('mai','#3a4048',.5,.5),96),(X,Y,0));obj('dp',lathe('dp',sphere(.35,10),emis('pha','#fff2cc',30),16),(X,Y-3.3,12.95))
    light('SPOT',(X-.4,Y-3.9,12.9),(-4,5,0),30000,'#fff0cc',spot_size=rad(24),spot_blend=.4,shadow_soft_size=.3);beam((X-.6,Y-4.2,12.8),(-3.5,7,0),.6,5.0,'#fff0cc',.16)
    light('AREA',(X,Y-4,22),(X,Y+4,0),3600,'#9fb4d8',14);flat('#242c3a',.5);haze('#3a4250',95,('o0','o1','pha','beam'));bpy.context.scene['eye']=(-1.5,6.6,7.4);cam((-1.5,6.6,7.4),(.6,30,7.9),20)
X={'modern':.35,'husserl':-.1,'russell':.1,'wittgenstein':.65,'heidegger':.5,'sartre':.3,'arendt':.15,'beauvoir':-.05,'rawls':.2,'foucault':.9}
if __name__=='__main__':
    for a in sys.argv[4:]:
        reset();t=time.time();globals()[a]();render(f'{HERE}/out/{a}.png',int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),X.get(a,0),bounces=8);print('DONE',a,round(time.time()-t),flush=True)
