"""Cảnh thế kỷ 19. Cách dùng: python industry.py RỘNG CAO SỐ_MẪU tên_cảnh ..."""
import sys,time
from enlight import *
def person(loc,rot=0,s=1,coat='#1c1a1c',hat=True,cane=True):
    c=mat('ao'+coat,coat,.85);e=obj('ng',None,loc,(0,0,rot),s);sk=mat('dan','#b98e70',.6)
    os=[box(.15,.17,.8,c,(q*.1,0,.42),(0,q*.03,0),.05) for q in(-1,1)]+[obj('a',lathe('a',smoothprof([(.01,.55),(.30,.55),(.26,.9),(.20,1.1),(.25,1.42),(.16,1.54),(.07,1.58)],8),c,40,lambda t,z:1+(.05*math.sin(6*t) if z<.8 else 0)),(0,0,0),(0,0,0),(1,.72,1)),box(.12,.13,.66,c,(.27,.02,1.15),(0,rad(-9),0),.05),box(.12,.13,.66,c,(-.27,.02,1.15),(0,rad(9),0),.05),obj('d',lathe('d',sphere(.115,16,1.2),sk,24),(0,0,1.72)),obj('t',lathe('t',sphere(.125,14,1.1),mat('tocd','#3a2a20',.9),20),(0,-.025,1.755))]
    if hat: os.append(obj('m',lathe('m',[(.01,.0),(.21,0),(.215,.02),(.13,.03),(.125,.28),(.01,.29)],c,40),(0,0,1.80)))
    if cane: os.append(tube([(.34,.05,.86),(.42,.22,0)],.014,c))
    for o in os: o.parent=e
    return e
_kc={}
def smoke(loc,h,r,drift=(1,0),n=9,dens=.5,col='#8a8580',seed=0):
    """Khói: một tấm phẳng có ảnh khói tự vẽ (nhanh hơn khối thể tích rất nhiều)."""
    W_,H_=420,520;y,x=np.mgrid[0:H_,0:W_].astype(float);v=y/H_;u=x/W_;dx=abs(drift[0]);cx=.12+.62*v**1.25*min(1,dx/1.3);wd=.030+.20*v**.85
    w1=fbm(u*5+seed*3.7,v*5+seed,5)-.5;w2=fbm(u*5+9+seed,v*5+3,5)-.5;q=(u+.16*w1*v**.5-cx)/wd;nz=fbm(u*9+w2*1.5+seed*2,v*9+w1*1.5,7);a=np.clip(1.15-q*q*.8+(nz-.5)*3.0*(.3+v),0,1)*np.clip((1-v)*2.2,0,1)**1.2*np.clip(v*40,0,1);a=np.clip(a*dens*1.15,0,.96)*np.clip((1-np.abs(u-.5)*2)*12,0,1)
    gy,gx=np.gradient(nz);li=np.clip(.72+gx*26-gy*14-q*.14*np.sign(drift[0] or 1),.30,1.25);im=np.zeros((H_,W_,4),np.float32);im[...,:3]=(np.array(hexc(col)[:3])[None,None]*li[...,None]);im[...,3]=a
    I_=bpy.data.images.new('khoi',W_,H_,alpha=True,float_buffer=True);I_.colorspace_settings.name='Non-Color';I_.pixels.foreach_set(im.astype(np.float32).ravel());m=bpy.data.materials.new('haze0');t=m.node_tree;ti=t.nodes.new('ShaderNodeTexImage');ti.image=I_;em=t.nodes.new('ShaderNodeEmission');df=t.nodes.new('ShaderNodeBsdfDiffuse');ad=t.nodes.new('ShaderNodeAddShader');em.inputs[1].default_value=.42;tr=t.nodes.new('ShaderNodeBsdfTransparent');mx=t.nodes.new('ShaderNodeMixShader');L=t.links;L.new(ti.outputs[0],em.inputs[0]);L.new(ti.outputs[0],df.inputs[0]);L.new(em.outputs[0],ad.inputs[0]);L.new(df.outputs[0],ad.inputs[1]);L.new(ti.outputs[1],mx.inputs[0]);L.new(tr.outputs[0],mx.inputs[1]);L.new(ad.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],t.nodes['Material Output'].inputs[0]);m.name='haze0'
    w=h*1.55*max(.7,min(1.6,dx));sg=1 if drift[0]>=0 else -1;f=w*.12;me=mesh('kh',[(-f*sg,0,0),((w-f)*sg,0,0),((w-f)*sg,0,h*1.25),(-f*sg,0,h*1.25)],[(0,1,2,3)],m);uv=me.uv_layers.new(name='U')
    for l,c in zip(uv.data,[(0,0),(1,0),(1,1),(0,1)]): l.uv=c
    o=obj('khoi',me,loc);o.visible_shadow=False;return o
def clouds(x0,x1,y0,y1,z,amp,sc,col,seed=0,nx=520,ny=520):
    """Biển mây dựng bằng mặt cuộn xốp."""
    m=mat('may',col,1,Subsurface_Weight=.5);m.node_tree.nodes['Principled BSDF'].inputs['Subsurface Radius'].default_value=(3,3,3)
    def hf(x,y):
        wx=x+sc*.5*(fbm(x/sc+seed,y/sc,4)-.5);wy=y+sc*.5*(fbm(x/sc+7,y/sc+seed,4)-.5);b=1-fbm(wx/sc+seed,wy/sc,6,True);return z+amp*(1.5*b-.55)+amp*1.1*(fbm(x/(sc*3.5)+seed,y/(sc*3.5),3)-.5)
    return grid('may',x0,x1,y0,y1,nx,ny,hf,m)
def hip(x,y,z,w,d,h,wl,rf,rot=0):
    """Nhà gạch mái dốc."""
    e=obj('nha',None,(x,y,z),(0,0,rot));a,b=w/2+.3,d/2+.3
    for o in [box(w,d,h,wl,(0,0,h/2),bev=0),obj('m',mesh('m',[(-a,-b,h),(a,-b,h),(a,b,h),(-a,b,h),(-a,0,h+d*.42),(a,0,h+d*.42)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],rf)),box(.7,.7,2.2,wl,(w*.3,d*.12,h+d*.34),bev=0)]: o.parent=e
    return e
def industry():
    br=stone('gach','#94705a','#5a4236',.5,.9,.35,.04);dk=stone('gachden','#5a3c34','#352624',.5,.95,.35,.05);rf=mat('ngoi','#34323a',.7);wn=emis('cso','#ffb14e',7);G=stone('dat','#4a4636','#2c2a22',.2,.95,.7,.2)
    hf=lambda x,y:-9+2.5*(fbm(x/22,y/22,5)-.5)+np.clip((y-100)/90,0,1)*16*(.4+fbm(x/50+4,y/50,4));grid('g',-190,230,-16,290,300,240,hf,G);d=dropf(hf)
    e=obj('cau',None,(12,30,-9),(0,0,rad(-9)));arcade(14,8.2,1.9,13,4.6,br,0,e);box(137,.35,1.0,br,(0,-2.2,13.7),bev=0).parent=e;box(137,.35,1.0,br,(0,2.2,13.7),bev=0).parent=e
    # đầu máy hơi nước và toa
    ir=mat('satden','#15161a',.35,.7);B=mat('dong','#c08a3a',.25,1);rd=mat('do','#8a2418',.4);t=obj('tau',None,(-9,0,13.3),(0,0,math.pi),1.25);t.parent=e;P=[]
    P+=[obj('noi',lathe('n',[(.01,0),(.78,0),(.8,.1),(.8,4.2),(.01,4.2)],ir,40),(1.0,0,1.75),(0,rad(90),0)),obj('ok',lathe('ok',[(.16,0),(.18,.9),(.34,1.25),(.3,1.3),(.01,1.3)],ir,24),(4.5,0,2.45)),obj('vm',lathe('vm',[(.3,0),(.3,.35),(.2,.55),(.01,.62)],B,24),(3.0,0,2.45)),box(6,1.5,.22,rd,(2.8,0,.98),bev=.02),box(1.7,1.8,1.9,ir,(.1,0,1.95),bev=.03),box(2.1,2.1,.1,ir,(.1,0,2.95),bev=.03),obj('dn',lathe('dn',sphere(.16,10),emis('den','#ffe2a0',20),16),(5.35,0,2.3))]
    for q in(1.0,2.35,3.7): P+=[obj('bx',lathe('b',[(.6,-.06),(.7,-.06),(.7,.06),(.6,.06),(.6,-.06)],rd,40),(q,s*.82,.72),(rad(90),0,0)) for s in(-1,1)]+[box(.06,.06,1.2,rd,(q,s*.82,.72),(0,a,0),0) for s in(-1,1) for a in(0,1.05,2.1)]
    for c in range(5): cx=-3.2-c*5.6;P+=[box(5.1,1.8,1.7,mat('toa%d'%c,['#4a3a2c','#5c2a20','#33402f','#4a3a2c','#5c2a20'][c],.5),(cx,0,1.85),bev=.05),box(5.3,2.0,.12,ir,(cx,0,2.76),bev=.03)]+([box(.75,1.84,.7,wn,(cx-1.6+q*1.6,0,2.1),bev=0) for q in range(3)] if c else [])+[obj('bx',lathe('b',[(.01,-.05),(.42,-.05),(.42,.05),(.01,.05)],ir,24),(cx+q,s*.8,.5),(rad(90),0,0)) for q in(-1.7,1.7) for s in(-1,1)]
    for o in P: o.parent=t
    bpy.context.view_layer.update();cm=t.matrix_world@Vector((4.5,0,3.8));smoke(tuple(cm),9,.55,(2.3,-.15),10,1.3,'#f4e4d2',3)
    # nhà máy và ống khói
    for i,(x,y,w,dd,h) in enumerate([(14,66,34,13,15),(52,74,36,14,19),(-24,80,28,12,12),(86,92,34,14,17)]):
        z=d(x,y)-.5;box(w,dd,h,dk if i%2 else br,(x,y,z+h/2),bev=0);n=int(w//5)
        for q in range(n): a=x-w/2+(q+.5)*w/n;s=w/n/2;obj('rc',mesh('rc',[(a-s,y-dd/2,z+h),(a+s,y-dd/2,z+h),(a+s,y+dd/2,z+h),(a-s,y+dd/2,z+h),(a+s*.8,y-dd/2,z+h+2.9),(a+s*.8,y+dd/2,z+h+2.9)],[(0,1,4),(2,3,5),(0,4,5,3),(1,2,5,4)],rf))
        for f in range(int(h//4)):
            for q in range(int(w//2.3)):
                if random.random()<.72: box(1.05,.1,2.0,wn,(x-w/2+1.2+q*2.3,y-dd/2-.06,z+2.3+f*4),bev=0)
    for i,(x,y,h) in enumerate([(2,62,44),(27,73,52),(40,68,40),(66,84,56),(-30,84,38),(-15,76,33),(92,90,48),(12,96,46)]): z=d(x,y)-1;obj('ok',lathe('ok',[(2.1,0),(1.25,h-2),(1.6,h-1.9),(1.6,h-.6),(1.2,h-.5),(1.0,h-.5)],dk if i%2 else br,32),(x,y,z));smoke((x,y,z+h),22,2.0,(1.35,.1),9,.8,'#6a605c',i)
    for i in range(150):
        x=random.uniform(-70,110);y=random.uniform(40,62) if random.random()<.45 else random.uniform(98,170);hip(x,y,d(x,y)-.3,random.uniform(5,8),random.uniform(5,7),random.uniform(4,6.5),dk if i%3 else br,rf,random.choice([0,0,math.pi/2]))
        if random.random()<.7: box(.9,.1,1.2,wn,(x+random.uniform(-1,1),y-3.6,d(x,y)+2.2),bev=0)
    sky(4,-25,.24,1.2,4,clouds=(.6,2.2,0),cover=.42,ctint='#eda070',cst=1.1);sun(8,-28,4.5,'#ffa468',1.5);light('SUN',(-20,-30,25),(0,30,0),.5,'#9fb0e0',5);haze('#9a7c70',300,('cso','den','haze0'));cam((-13,-13,2.8),(-3.5,40,12.5),27)
def hegel():
    sky(2,-30,.22,1,3,clouds=(1.2,.8,0),cover=.43,ctint='#e88a5a',cst=.9)
    S=stone('da','#a59c8c','#6c6458',.5,.9,.5,.05);C=doric(7,.62,S,broken=None)
    X,Y=3.0,3.2
    obj('tru',lathe('tru',[(1.05,0),(1.05,.3),(.9,.34),(.9,.5),(.74,.58)],S,64),(X,Y,-.6));cf=lathe('th',[(.70,0),(.66,2.55),(.6,2.66),(.01,2.7)],S,160,lambda t,z:1-.055*abs(math.sin(t*10))-(.10*max(0,z-2.3)*max(0,math.sin(t*3+1))),False);obj('th',cf,(X,Y,-.05))
    # cú: thân, đầu, đĩa mặt, cánh xếp
    f1=stone('long1','#7c6248','#3f2f22',7,.9,.5,.02);f2=stone('long2','#d8c6a4','#9a8260',9,.9,.4,.02);e=obj('cu',None,(X-.05,Y-.1,2.62),(rad(2),0,rad(-16)),1.25);P=[]
    P.append(obj('tc',lathe('tc',smoothprof([(.01,.02),(.2,.05),(.36,.3),(.40,.62),(.33,.92),(.27,1.05),(.2,1.1)],10),f1,64),(0,0,0),(0,0,0),(1,.86,1)))
    P.append(obj('uc',lathe('uc',smoothprof([(.01,.08),(.2,.16),(.30,.42),(.28,.75),(.15,.98),(.01,1.02)],10),f2,48),(0,-.115,0),(0,0,0),(1,.9,1)))
    P.append(obj('dau',lathe('dau',smoothprof([(.01,-.28),(.24,-.2),(.335,0),(.29,.2),(.14,.29),(.01,.31)],10),f1,64),(0,-.02,1.28),(0,0,0),(1.05,.92,1)))
    ey=mat('mat','#f0a020',.08,Coat_Weight=1);ey.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=hexc('#f09a20');ey.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.9;bk=mat('den','#0c0a0a',.1)
    for q in(-1,1):
        r_=(rad(80),0,rad(q*14));P.append(obj('dm',lathe('dm',[(.01,.035),(.10,.03),(.155,.0),(.165,-.02)],f2,40,lambda t,z:1+.03*math.sin(t*24)),(q*.135,-.30,1.31),r_));P.append(obj('ma',lathe('ma',sphere(.072,14),ey,24),(q*.135,-.325,1.32)));P.append(obj('co',lathe('co',sphere(.036,10),bk,16),(q*.137,-.375,1.325)))
        P.append(obj('tai',lathe('tai',[(.065,0),(.03,.12),(.001,.24)],f1,10),(q*.2,-.05,1.50),(0,rad(q*24),0)))
        V=[];F=[]
        for i in range(15):
            for j in range(9): t=i/14;u=j/8;V.append((q*(.36+.07*math.sin(math.pi*t)-.10*t*t),-.20+.46*u,1.02-1.05*t-.10*(1-u)*t+.03*math.sin(u*25)*t))
        for i in range(14):
            for j in range(8): k=i*9+j;F.append((k,k+1,k+10,k+9))
        o=obj('ca',mesh('ca',V,F,f1,True));m=o.modifiers.new('s','SOLIDIFY');m.thickness=.05;P.append(o)
        for k in range(3): P.append(obj('mo',lathe('mo',[(.035,0),(.025,.1),(.001,.16)],mat('vuot','#c9a24a',.5),8),(q*.14+(k-1)*.055,-.24,.05),(rad(104),0,0)))
    P.append(obj('mo',lathe('mo',[(.045,0),(.03,.08),(.001,.17)],mat('mok','#3a2f24',.4),12),(0,-.34,1.25),(rad(148),0,0)))
    for o in P: o.parent=e
    # đất đá, cột gãy, thành phố trong hoàng hôn
    G=stone('co','#4a4a34','#2c2c20',.5,.95,.8,.2);hf=lambda x,y:-.5+.3*(fbm(x/3,y/3,5)-.5)-np.clip((y-9)/16,0,1)**1.5*14;grid('g',-40,50,-6,44,300,180,hf,G);d=dropf(hf)
    for x,y,r,h in((-3.2,7.2,.2,1.5),(6.6,7.5,0,4.6)): obj('ct',lathe('ct',[(.62,0),(.58,h),(.01,h+.05)],S,100,lambda t,z:1-.055*abs(math.sin(t*10)),False),(x,y,d(x,y)-.1))
    obj('cn',lathe('cn',[(.01,-1.6),(.6,-1.6),(.56,1.6),(.01,1.6)],S,100,lambda t,z:1-.055*abs(math.sin(t*10)),False),(5.5,2.3,d(5.5,2.3)+.42),(rad(90),0,rad(62)))
    for i in range(26): x=random.uniform(-7,9);y=random.uniform(.5,9);obj('dh',lathe('dh',[(.01,-.4),(.7,-.3),(1,.05),(.6,.45),(.01,.5)],S,7,lambda t,z:1+.25*math.sin(3*t+i),False),(x,y,d(x,y)),(random.random(),random.random(),i),random.uniform(.08,.3))
    sl=mat('sil','#2a2530',.9);wn=emis('cso','#ffb050',5)
    for i in range(130):
        x=random.uniform(-150,170);y=random.uniform(105,190);h=random.uniform(6,13);w=random.uniform(6,11);box(w,w,h,sl,(x,y,-15+h/2),bev=0);obj('m',mesh('m',[(x-w/2,y-w/2,h-15),(x+w/2,y-w/2,h-15),(x+w/2,y+w/2,h-15),(x-w/2,y+w/2,h-15),(x-w/2,y,h-11.5),(x+w/2,y,h-11.5)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],sl))
        for k in range(3):
            if random.random()<.5: box(.7,.1,1.0,wn,(x-w/3+k*w/3,y-w/2-.06,-15+random.uniform(3,h-1)),bev=0)
    for x,y,h in((-34,130,34),(-26,130,34),(58,150,42)): box(5,5,h,sl,(x,y,-15+h/2),bev=0);obj('c',lathe('c',[(4.4,0),(2,5),(.5,8),(.01,17)],sl,4,smooth=False),(x,y,h-15),(0,0,math.pi/4))
    box(16,16,18,sl,(22,140,-6),bev=0);obj('v',lathe('v',[(8,0),(8,5)]+[(8*math.cos(t),5+8*math.sin(t)) for t in np.linspace(0,1.45,12)]+[(1,13),(1,16),(.01,19)],sl,48),(22,140,3))
    light('AREA',(-4,-4,5),(3,3,3),330,'#f0b48a',2.5);light('AREA',(7,8,6),(3,3,3.4),420,'#ff8a4a',2);light('AREA',(-5,-6,7),(1,2,1),160,'#8f9fd0',5);haze('#7a5a58',210,('cso',));cam((-1.55,-5.6,2.5),(.75,2,2.95),27,5,9)
def schopenhauer():
    rg=np.random.RandomState(4);wv=[(rg.uniform(-.5,.5)+1.2,L,A,rg.uniform(0,6)) for L,A in((48,2.3),(31,1.45),(19,.9),(12,.55),(7.5,.30),(5,.17),(3.2,.09))]
    def H(x,y):
        z=0
        for a,L,A,p in wv: k=2*np.pi/L;q=(x*math.cos(a)+y*math.sin(a))*k+p+2.2*(fbm(x/L*.7+p,y/L*.7,3)-.5);z=z+A*(2*(1-np.abs(np.sin(q/2)))**1.25-.8)
        return z+.25*(fbm(x*.7,y*.7,5)-.5)
    C=[(x,y,float(H(np.array([[x]],float),np.array([[y]],float))[0,0])) for x in np.linspace(3.6,7.4,16) for y in np.linspace(15,24,26)];bx,by,_=max(C,key=lambda c:c[2]);w=mat('bien','#123238',.08,Specular_IOR_Level=.7);bump(w,noise(w,1.5,8,.65),.3,.12)
    at=N(w,'ShaderNodeAttribute');at.attribute_name='bot';nz=noise(w,1.1,9,.75);m=N(w,'ShaderNodeMath');m.operation='MULTIPLY_ADD';m.inputs[1].default_value=1.0;w.node_tree.links.new(at.outputs['Fac'],m.inputs[0]);w.node_tree.links.new(nz,m.inputs[2]);r=ramp(w,m.outputs[0],[(.62,'#0e2a33'),(.9,'#2a5f60'),(1.0,'#dfe6e0')]);w.node_tree.links.new(r,w.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
    x0,x1,y0,y1,nx,ny=-60,80,-6,190,700,800;xs=np.linspace(x0,x1,nx);ys=y0+(y1-y0)*np.linspace(0,1,ny)**1.7;X,Y=np.meshgrid(xs,ys);Z=H(X,Y)
    fm=np.clip((Z-2.6)/3.2,0,1)*.62+np.clip(np.hypot(np.gradient(Z,axis=1)/((x1-x0)/nx),0)-.55,0,1)*.45
    V=np.stack([X.ravel(),Y.ravel(),Z.ravel()],-1).tolist();F=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)];me=mesh('bien',V,F,w,True);a=me.attributes.new('bot','FLOAT','POINT');a.data.foreach_set('value',fm.ravel().astype(np.float32));obj('bien',me)
    hz=float(H(np.array([[bx]],float),np.array([[by]],float))[0,0]);gx=float((H(np.array([[bx+1.2]]),np.array([[by]]))-H(np.array([[bx-1.2]]),np.array([[by]])))[0,0])/2.4
    # thuyền nhỏ, buồm rách nghiêng, một người giữ lái
    wd=wood('van','#3a2616','#7a5636',(1,5,5),.5);e=obj('tc',None,(bx,by,hz+.55),(rad(13),-math.atan(gx)-.06,rad(12)),1.15);V=[];F=[];n,q=28,14
    for i in range(n+1):
        t=i/n;xx=-3+6.2*t;wdh=1.02*math.sin(math.pi*min(1,(.10+.92*t)))**.6;top=.62+.55*(2*t-1)**2*(1 if t>.5 else .6)
        for j in range(q+1): an=math.pi*j/q;V.append((xx,-wdh*math.cos(an),top-(top+.35)*math.sin(an)**.7))
    for i in range(n):
        for j in range(q): k=i*(q+1)+j;F.append((k,k+1,k+q+2,k+q+1))
    o=obj('v',mesh('v',V,F,wd,True));o.parent=e;so=o.modifiers.new('s','SOLIDIFY');so.thickness=.08
    for o in [obj('cb',lathe('cb',[(.07,0),(.045,6.2)],wd,12),(.55,0,.1)),tube([(.6,0,.95),(-2.3,-.55,1.25)],.045,wd)]: o.parent=e
    V=[];F=[]
    for i in range(23):
        for j in range(23): u=i/22;t=j/22;V.append((.6-u*(1-t*.86)*2.9,-.55*u*(1-t)-.75*math.sin(math.pi*min(1,u*.9+.05))*(1-t*.6),1.05+.25*u*(1-t)+t*4.9-.18*u*t))
    for i in range(22):
        for j in range(22): k=i*23+j;F.append((k,k+23,k+24,k+1))
    o=obj('b',mesh('b',V,F,mat('buom','#d9cdb2',.85),True));o.parent=e;o=person((-1.95,.12,.02),rad(-80),1.0,'#1d2026',False,False);o.parent=e
    for h in((.55,0,6.2,3.1,0,1.2),(.55,0,6.2,-2.9,.0,.9)): o=tube([h[:3],h[3:]],.014,wd);o.parent=e
    stars(500);sky(3,10,.07,1,2,clouds=(2.2,.5,0),cover=.34,ctint='#6f7f9a',cst=.55);mo=emis('trang','#fff4d8',22);c=Vector((.34,1,.27)).normalized();obj('tr',lathe('tr',[(.01,0),(46,0)],mo,64),c*2200,c.to_track_quat('Z','Y').to_euler());sun(19,-16.7+33.4,2.6,'#d8e4ff',.7);light('SUN',(18,60,30),(0,10,0),1.1,'#c8d8f4',3);light('AREA',(-4,2,10),(5,14,1),2600,'#8fa6cc',8);haze('#26343f',170,('trang','star'));cam((-3.2,-4.6,hz+6.3),(bx-4.3,by,hz+2.9),27)
def mill():
    ir=mat('sattrang','#e6e2d4',.45);bl=mat('satxanh','#3f6a7a',.45);rd=mat('satdo','#9a3a2c',.5);gl=mat('kinh','#dfeef4',.02,Transmission_Weight=1,IOR=1.02,Alpha=.25);F=wood('san','#6a5238','#a88a62',(.5,4,4),.5);box(44,90,.2,F,(0,30,-.1),bev=0);G=stone('co','#6f8a42','#4a6328',.3,.95,.7,.15)
    n=11;R=8.5;H=13
    def seg(a,b,r,m): return tube([a,b],r,m)
    for i in range(n):
        y=3+i*6.2
        for s in(-1,1):
            for x in(9.5,15.5): obj('cot',lathe('c',[(.24,0),(.24,.4),(.15,.5),(.13,9.4 if x>10 else H-.4),(.24,9.6 if x>10 else H-.1)],bl if x<10 else ir,12),(s*x,y,0))
            seg((s*9.5,y,9.5),(s*15.5,y,9.5),.10,ir);seg((s*9.5,y,8.3),(s*15.5,y,8.3),.07,ir);seg((s*9.5,y,4.9),(s*15.5,y,4.9),.10,rd)
            for q in range(4): seg((s*(9.5+q*1.5),y,8.3),(s*(10.25+q*1.5),y,9.5),.035,ir);seg((s*(10.25+q*1.5),y,9.5),(s*(11+q*1.5),y,8.3),.035,ir)
        for r,m in((9.5,bl),(8.7,ir)): tube([(r*math.cos(t),y,H+r*math.sin(t)) for t in np.linspace(0,math.pi,40)],.11,m)
        for q in range(18): a=math.pi*(q+.5)/18;b=math.pi*(q+1)/18;c=math.pi*q/18;seg((8.7*math.cos(a),y,H+8.7*math.sin(a)),(9.5*math.cos(c),y,H+9.5*math.sin(c)),.03,ir);seg((8.7*math.cos(a),y,H+8.7*math.sin(a)),(9.5*math.cos(b),y,H+9.5*math.sin(b)),.03,ir)
    L0,L1=3,3+(n-1)*6.2
    for q in range(21): a=math.pi*q/20;seg((9.55*math.cos(a),L0,H+9.55*math.sin(a)),(9.55*math.cos(a),L1,H+9.55*math.sin(a)),.05,ir)
    for s in(-1,1):
        for x,z in((9.5,H),(9.5,9.5),(9.5,4.9),(15.5,9.5),(15.5,4.9),(15.5,2.4),(15.5,7.2)): seg((s*x,L0,z),(s*x,L1,z),.07,ir)
        box(6,L1-L0,.14,F,(s*12.5,(L0+L1)/2,4.85),bev=0);seg((s*9.5,L0,5.9),(s*9.5,L1,5.9),.05,rd)
        for i in range(int((L1-L0)/.62)): seg((s*9.5,L0+i*.62,4.9),(s*9.5,L0+i*.62,5.9),.02,rd)
        for i in range(int((L1-L0)/1.55)): seg((s*15.5,L0+i*1.55,0),(s*15.5,L0+i*1.55,9.5),.035,ir)
    for q in range(13): a=math.pi*q/12;seg((0,L1,H),(9.5*math.cos(a),L1,H+9.5*math.sin(a)),.05,ir);x=-9.5+q*19/12;seg((x,L1,0),(x,L1,H),.06,ir)
    for z in(3,6,9,H): seg((-9.5,L1,z),(9.5,L1,z),.06,ir)
    # cây du lớn giữa nhà kính
    X,Y=2.2,24;obj('bon',lathe('bon',[(5.6,0),(5.6,.7),(5.3,.75),(5.2,.5),(.01,.75)],stone('vien','#cfc3a8','#a3967c',.6,.85,.3,.03),80),(X,Y,0));obj('cob',lathe('cob',[(5.25,.55),(3,.72),(.01,.95)],G,64),(X,Y,0))
    bk=stone('vo','#6b543c','#3c2c1e',1.6,.95,1,.12);pts=[];rg=random.Random(5)
    def br_(p,dr,L,r,k):
        q=[p]
        for i in range(5): dr=(dr+Vector((rg.gauss(0,.12),rg.gauss(0,.12),rg.gauss(.05,.07)))).normalized();q.append(q[-1]+dr*L/5)
        c=bez([tuple(v) for v in q],r,bk,rs=[1-.45*i/5 for i in range(6)])
        if k<=1:
            for v in q[2:]: pts.extend([tuple(v+Vector(np.random.normal(0,[.85,.85,.6]))) for _ in range(330 if k else 420)])
        if k: [br_(q[-1 if j<2 else 3],(dr+Vector((rg.gauss(0,.62),rg.gauss(0,.62),rg.uniform(-.05,.35)))).normalized(),L*.74,r*.56,k-1) for j in range(3)]
    for a in range(6): br_(Vector((X,Y,4.6)),Vector((math.cos(a*1.05)*.75,math.sin(a*1.05)*.75,1)).normalized(),4.3,.30,2)
    bez([(X,Y,.5),(X+.15,Y,2.2),(X-.05,Y,3.8),(X,Y,5.2)],.62,bk,rs=[1.5,1,.92,.8]);
    for a in range(7): bez([(X,Y,1.7),(X+.8*math.cos(a*.9),Y+.8*math.sin(a*.9),.95),(X+1.9*math.cos(a*.9),Y+1.9*math.sin(a*.9),.62)],.26,bk,rs=[1,.8,.3])
    half=len(pts)//2;random.shuffle(pts);obj('l1',leaves('l1',pts[:half],.20,mat('la1','#7fa03c',.55,Transmission_Weight=.15),.3));obj('l2',leaves('l2',pts[half:],.20,mat('la2','#587a2c',.55,Transmission_Weight=.15),.3))
    for i in range(30):
        x=random.choice([random.uniform(-8.5,-3.4),random.uniform(6.9,8.8)]) if i>6 else random.uniform(-7,-2);y=random.uniform(12,60);w=i%2;c=random.choice(['#1c1a1c','#2c2430','#3a2c22','#26323c'])
        if w: person((x,y,0),random.random()*6,1.02,c)
        else: m=mat('vay%d'%i,random.choice(['#7a2c34','#3f5c7c','#a88a4a','#58704a','#6c4a70']),.8);obj('vay',lathe('vay',smoothprof([(.01,0),(.82,.0),(.72,.35),(.42,.8),(.14,1.08),(.19,1.35),(.07,1.48)],8),m,40,lambda t,z:1+.03*math.sin(14*t)),(x,y,0));obj('dd',lathe('dd',sphere(.12,12,1.15),mat('dan%d'%i,'#c89a78',.6),16),(x,y,1.62));obj('mm',lathe('mm',sphere(.155,12,1),m,20),(x,y+.04,1.68))
    obj('pt',lathe('pt',[(1.8,0),(1.8,.5),(1.6,.5),(1.6,.35),(.3,.35),(.15,1.5),(.9,1.9),(.85,2.0),(.1,1.9),(.08,2.7),(.4,2.95),(.01,3.0)],stone('pt','#e8e0cc','#c2b69a',.5,.6,.2,.02),48),(-5.6,40,0))
    grid('vg',-300,300,-20,500,60,60,lambda x,y:-.5+np.clip((y-90)/200,0,1)*12*fbm(x/60,y/60,4),stone('co2','#7f9a4e','#5a7436',.05,.95,.4,.3));OO=olive(mat('lo','#5d7a3a',.7),bk,7000,2.4,'oo');[obj('oo',o,(x_,y_,-.5),(0,0,i),random.uniform(1.6,3)) for i in range(60) for x_,y_ in [(random.choice([-1,1])*random.uniform(22,90),random.uniform(20,150)) if i<45 else (random.uniform(-40,40),random.uniform(80,140))] for o in OO];sky(38,-120,.27,1,1,clouds=(1.1,2.2,0),cover=.5);sun(48,28,5,'#fff0d0',.8);haze('#d4dfe2',260);cam((-4.6,-3.4,2.3),(-1.4,24,8.6),21)
def kierkegaard():
    R_=stone('vach','#4a4c56','#23242c',.14,.95,1.0,.6);rg=lambda x,y,s:fbm(x/9+s,y/9,7,True)
    def cliff(y0,y1,zt,s,x0=-45,x1=50):
        nx,nz=330,190;V=[];F=[];xs=np.linspace(x0,x1,nx);d_=np.linspace(0,1,nz);X,T=np.meshgrid(xs,d_);depth=60;Z=zt-T**1.15*depth+1.2*(fbm(X/8+s,T*0+s,4)-.5)*(1-T);face=y0 if s<5 else y1
        sg=1 if s<5 else -1;Yv=face+sg*(3.2*(fbm(X/7+s,Z/11,6,True)-.5)*np.clip(T*14,0,1)+1.0*(fbm(X/2.2,Z/3.2+s,4)-.5)*np.clip(T*14,0,1)-T*5)
        for j in range(nz):
            for i in range(nx): V.append((xs[i],float(Yv[j,i]),float(Z[j,i])))
        for j in range(nz-1):
            for i in range(nx-1): k=j*nx+i;F.append((k,k+1,k+nx+1,k+nx))
        obj('vach',mesh('v',V,F,R_,False));b=face-sg*40;V=[];F=[];n2=70
        for j in range(n2+1):
            t=j/n2
            for i in range(nx): V.append((xs[i],float(Yv[0,i])*(1-t)+b*t,float(Z[0,i])+1.6*(fbm(np.array(xs[i]/6+s),np.array(t*7),5)-.5)*min(1,t*9)))
        for j in range(n2):
            for i in range(nx-1): k=j*nx+i;F.append((k,k+1,k+nx+1,k+nx))
        obj('mat',mesh('m',V,F,R_,False))
    cliff(8,0,0,1.0);cliff(0,31,1.2,7.0)
    person((3.1,6.4,.1),rad(178),1.15,'#17171c',True,True)
    # bờ bên kia: ánh sáng ấm từ một khung cửa
    lt=emis('sang','#ffc27a',13);X,Y=8.6,42;S=stone('dat','#6a5e54','#40382f',.5,.95,.5,.08);box(5.2,5,4.6,S,(X,Y,3.4),bev=.05);obj('m',mesh('m',[(X-3,Y-2.9,5.6),(X+3,Y-2.9,5.6),(X+3,Y+2.9,5.6),(X-3,Y+2.9,5.6),(X,Y-2.9,9.4),(X,Y+2.9,9.4)],[(0,1,4),(2,3,5),(1,2,5,4),(3,0,4,5)],mat('mai','#1c1c22',.8)));box(1.9,1.9,5,S,(X,Y-.8,10),bev=.04);obj('th',lathe('th',[(1.55,0),(.01,6)],mat('mai2','#1c1c22',.8),4,smooth=False),(X,Y-.8,12.5),(0,0,math.pi/4));box(1.35,.1,2.6,lt,(X,Y-2.55,2.6),bev=0);obj('vc',lathe('vc',[(.01,0),(.675,0)],lt,40),(X,Y-2.56,3.9),(rad(90),0,0));[box(.5,.1,1.3,lt,(X+q*1.75,Y-2.55,3.6),bev=0) for q in(-1,1)]
    light('AREA',(X,Y-3.2,3),(X-1,24,-2),5200,'#ffb868',2.5);light('POINT',(X-.5,Y-5,3.5),(0,0,0),1500,'#ffb868',1)
    clouds(-45,50,7,40,-10.5,3.6,15,'#b4c0dc',2);light('AREA',(6,22,14),(4,20,-10),420,'#a8bcf0',14)
    stars(1400);grad('#3a4668','#141c38','#070a18',.5);light('SUN',(-20,-10,30),(0,20,0),.55,'#9fb4e6',4);light('AREA',(-5,0,8),(3,8,0),520,'#8fa6dc',3);haze('#232c48',130,('star','sang','haze1'));cam((-2.3,-3.2,6.2),(.5,13,2.6),24)
def marx():
    br=stone('gach','#6e3f30','#45261e',.6,.92,.5,.05);F=stone('sanda','#5a5148','#39322c',.7,.7,.5,.05);ir=mat('gang','#1f2126',.35,.85);B=mat('dong','#c48a3a',.22,1);gr=mat('satxanh','#2c4038',.4,.4);wd=wood('go','#2c1a10','#6a4428',(1,4,4),.5);box(40,50,.3,F,(0,10,-.15),bev=0)
    # tường có cửa vòm lớn
    for i in range(5):
        x=-13+i*7.2;obj('aw',archwall(4.4,1.4,6.2,11,.8,br,.5001),(x,16,0));box(4.4,.05,9,emis('troi%d'%i,'#e8c49a',1.25),(x,16.6,4.5),bev=0)
        for k in range(1,5): box(.07,.1,8.6,ir,(x-2.2+k*.88,16,4.3),bev=0)
        for k in range(1,8): box(4.4,.1,.07,ir,(x,16,k*1.1),bev=0)
    for i in range(5): box(40,.35,.5,ir,(0,-4+i*5,9.8),bev=.02)
    for x in(-7.5,9.5):
        for i in range(4): obj('cot',lathe('c',[(.34,0),(.34,.5),(.17,.6),(.15,9.3),(.32,9.7)],ir,16),(x,0+i*5,0))
    # bánh đà và máy hơi nước
    X,Y,Z=4.2,6.2,3.35;R=3.1
    obj('vd',lathe('vd',[(R-.32,-.26),(R,-.26),(R+.03,0),(R,.26),(R-.32,.26),(R-.32,-.26)],gr,140),(X,Y,Z),(rad(90),0,0));obj('vn',lathe('vn',[(R-.31,-.30),(R-.05,-.30),(R-.05,-.265)],B,140),(X,Y,Z),(rad(90),0,0));obj('tr',lathe('tr',[(.01,-.9),(.24,-.9),(.24,-.5),(.55,-.4),(.55,.4),(.24,.5),(.24,2.2),(.01,2.2)],ir,40),(X,Y,Z),(rad(90),0,0))
    for k in range(6): a=k*math.pi/3+.35;bez([(X+.45*math.cos(a),Y,Z+.45*math.sin(a)),(X+1.6*math.cos(a+.10),Y,Z+1.6*math.sin(a+.10)),(X+(R-.25)*math.cos(a),Y,Z+(R-.25)*math.sin(a))],.14,gr)
    for s in(-1,1): box(.9,.5,2.5,ir,(X,Y+s*.95,1.25),bev=.06);box(.75,.55,.9,ir,(X,Y+s*.95,2.95),bev=.08)
    a=.9;px,pz=X+.95*math.cos(a),Z+.95*math.sin(a);tube([(X,Y-1.15,Z),(px,Y-1.15,pz)],.17,B);cx,cz=X-5.2,Z;tube([(px,Y-1.3,pz),(cx+2.1,Y-1.3,cz)],.10,B);obj('xl',lathe('xl',[(.01,0),(.72,0),(.78,.06),(.78,.2),(.64,.26),(.64,1.9),(.78,1.96),(.78,2.1),(.2,2.16),(.2,2.5),(.09,2.52),(.09,3.1),(.01,3.1)],ir,48),(cx-1.6,Y-1.3,cz),(0,rad(90),0));box(3.2,1.3,2.5,br,(cx-.5,Y-1.3,1.25),bev=.04);box(1.9,.18,.18,ir,(cx+2.3,Y-1.3,cz-.35),bev=.02);box(1.9,.18,.18,ir,(cx+2.3,Y-1.3,cz+.35),bev=.02)
    for t in range(9): an=t*2*math.pi/9;obj('bl',lathe('bl',sphere(.06,8),B,10),(cx-1.55+.02,Y-1.3+.66*math.cos(an),cz+.66*math.sin(an)))
    tube([(cx-.6,Y-1.3,cz+.6),(cx-.6,Y-1.3,cz+3.2),(cx-.6,Y+4,cz+3.9),(cx-.6,Y+9,cz+3.9)],.2,B)
    # dây cu-roa lên trục truyền và các máy dệt
    lt=mat('da','#4a3222',.7);tube([(-15,10.5,8.6),(17,10.5,8.6)],.09,ir)
    for x in(-5,-1.5,8,12): obj('pu',lathe('pu',[(.01,-.15),(.7,-.15),(.7,.15),(.01,.15)],wd,40),(x,10.5,8.6),(0,rad(90),0));[box(.24,.02,6.4,lt,(x,10.5+q*.55,5.5),(q*.03,0,0),0) for q in(-1,1)]
    cl=mat('vai','#e6dcc4',.9)
    for x in(-5,-1.5,8,12): box(2.3,.14,1.3,ir,(x-1.0,10.5,2.2),bev=.02);box(2.3,1.9,.12,ir,(x-1.0,10.5,1.4),bev=.02);obj('cv',lathe('cv',[(.01,-1),(.34,-1),(.34,1),(.01,1)],cl,32),(x-1.0,9.6,1.1),(0,rad(90),0));o=box(2.0,1.3,.03,cl,(x-1.0,10.1,1.62),(rad(12),0,0),0);[box(.1,.1,1.4,ir,(x-1.0+q,9.8+r_,.7),bev=.01) for q in(-1.05,1.05) for r_ in(0,1.4)]
    for i,(x,y,r) in enumerate([(-6.2,8.4,.5),(-2.5,8.2,2.9),(7.2,8.5,-.6),(1.1,2.4,2.5)]): person((x,y,0),r,1.05,['#3a2f28','#2c3038','#40332a','#26231f'][i],False,False)
    for i in range(5): smoke((cx+.3*i,Y-1.1,cz+.5),3.6,.28,(.3+.2*i,-.1),5,1.1,'#f2e6d6',i+20) if i<2 else None
    bpy.context.scene['eye']=(-3.4,-6.4,2.9)
    for i,x in enumerate((-5.8,1.4,8.6)): beam((x,15.6,7.2),(x-4.2,2.2,.3),2.3,3.4,'#ffd0a0',.10)
    light('AREA',(-3,15.2,5.5),(-3,0,1),1500,'#ffcf9c',6);light('AREA',(6,15.2,5.5),(4,0,1),1500,'#ffcf9c',6);light('AREA',(-4,-5,6),(3,5,2.5),900,'#c0c4d8',5);light('POINT',(X-4,Y-4.4,1.2),(0,0,0),40,'#ff7a30',.5);flat('#2a2c38',.18);haze('#5a4436',60,tuple(f'troi{i}' for i in range(5))+('beam','haze0'));cam((-3.4,-6.4,2.9),(.6,6,3.7),26)
def nietzsche():
    R_=stone('nui','#5a5560','#2e2c36',.10,.95,1.0,.7);rk=lambda x,y:-3.2+5.6*np.exp(-(((x-4.6)/4.2)**2+((y-8.5)/3.6)**2))+2.6*(fbm(x/4,y/4,7,True)-.45)*np.clip(1.3-np.hypot((x-4.6)/9,(y-8.5)/8),0,1)-np.clip(np.hypot((x-4.2)/8,(y-7)/8)-.6,0,3)**1.4*9
    grid('mom',-16,26,-7,34,420,420,rk,R_);d=dropf(rk);ps=[(x,y,d(x,y)) for x in np.linspace(3.4,6,14) for y in np.linspace(7.2,9.6,12)];px,py,pz=max(ps,key=lambda p:p[2]);person((px,py-.05,pz-.1),rad(170),1.15,'#1d1a20',False,True)
    F_=stone('dinh','#6a6878','#34333f',.02,.95,.8,3)
    for s,(cx,cy,w,h) in enumerate([(-46,150,40,26),(20,190,55,40),(78,165,46,33),(-110,260,70,46),(130,300,90,60),(40,340,90,66),(-40,380,90,60)]):
        hf=lambda x,y:-34+(h+34)*np.exp(-(np.hypot((x-cx)/w,(y-cy)/w)**1.25)*1.5)*(.55+.75*fbm(x/w*1.6+s*3,y/w*1.6,7,True));grid('dinh',cx-w*1.9,cx+w*1.9,cy-w*1.6,cy+w*1.6,240,200,hf,F_)
    clouds(-330,390,16,560,-9,8.5,30,'#f4e6dc',3,620,700)
    sky(5,14,.26,1,2.4,clouds=(3.1,2.7,0),cover=.47,ctint='#ffb884',cst=1.35);sun(8,17,7,'#ffae70',1.2);light('SUN',(-20,-30,30),(0,10,0),.9,'#a8bcf0',5);haze('#dfae92',520,('haze1',));cam((-1.9,-4.6,3.6),(1.3,10,3.2),27)
X={'industry':.25,'hegel':.35,'schopenhauer':.3,'mill':-.45,'kierkegaard':.55,'marx':.35,'nietzsche':.05}
if __name__=='__main__':
    for a in sys.argv[4:]:
        reset();t=time.time();globals()[a]();render(f'{HERE}/out/{a}.png',int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),X.get(a,0),bounces=8);print('DONE',a,round(time.time()-t),flush=True)
