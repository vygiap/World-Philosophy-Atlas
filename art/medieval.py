"""Cảnh thời Trung cổ. Cách dùng: python medieval.py RỘNG CAO SỐ_MẪU tên_cảnh ..."""
import sys,time
import rome as R
from rome import *

# ---------- vòm nhọn ----------
def pointed(w,k=1.0):
    """Nửa vòm nhọn rộng w: trả về hàm cao theo x (0 ở giữa). k>=1, càng lớn càng nhọn."""
    r=w*k;c=r-w/2
    return lambda x: np.sqrt(np.maximum(r*r-(np.abs(x)+c)**2,0))
def archwall(span,pier,spring,h,depth,m,k=1.0,K=24,name='aw'):
    """Một nhịp tường có lỗ vòm nhọn, trục x, cao h."""
    f=pointed(span,k);xs=np.linspace(-span/2,span/2,K+1);v=[];q=[]
    for y in(-depth/2,depth/2):
        for x in xs: v+=[(x,y,spring+float(f(x))),(x,y,h)]
    o=2*(K+1)
    for i in range(K): q+=[(2*i,2*i+2,2*i+3,2*i+1),(o+2*i,o+2*i+1,o+2*i+3,o+2*i+2),(2*i,o+2*i,o+2*i+2,2*i+2)]
    return mesh(name,v,q,m)
def tube(pts,r,m,name='tb'):
    c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=3;s=c.splines.new('POLY');s.points.add(len(pts)-1)
    for p,co in zip(s.points,pts): p.co=(*map(float,co),1)
    c.materials.append(m);return obj(name,c)
def archrib(span,spring,r,m,y=0,x=0,k=1.0,rot=0,n=30):
    f=pointed(span,k);p=[(t,0,spring+float(f(t))) for t in np.linspace(-span/2,span/2,n)];o=tube(p,r,m);o.location=(x,y,0);o.rotation_euler=(0,0,rot);return o

# ---------- kính màu ----------
def glass(path,w=512,h=1024,pal=('#1a3fae','#c4202c','#e9b53a','#1f7a50','#6b2f93','#2b6fd0','#f0e2b0'),seed=1,n=420,bands=1):
    """Tranh kính: ô màu có viền chì, lưu PNG."""
    from PIL import Image
    from scipy.spatial import cKDTree
    g=np.random.RandomState(seed);yy,xx=np.mgrid[0:h,0:w].astype(float);P=g.rand(n,2)*[h,w]
    d,i=cKDTree(P).query(np.stack([yy,xx],-1),k=2);C=np.array([[int(c[j:j+2],16) for j in(1,3,5)] for c in pal],float)
    # vòng tròn lớn xếp dọc, mỗi vòng một bảng màu
    R_=w*.36;cy=np.arange(h/(2*bands),h,h/bands);ry=np.abs(yy[...,None]-cy).min(-1);rr=np.hypot(ry,xx-w/2)
    zone=np.where(rr<R_*.45,0,np.where(rr<R_,1,2));own=np.array([0]*n);col=np.zeros((h,w,3))
    sets=[[2,1,6,2],[0,5,1,0,3],[0,0,5,4,1]]
    for z in range(3): pick=np.array(sets[z])[g.randint(0,len(sets[z]),n)];col=np.where((zone==z)[...,None],C[pick[i[...,0]]],col)
    col*=(.65+.6*g.rand(n))[i[...,0]][...,None]
    lead=(d[...,1]-d[...,0]<4.5)|(np.abs(rr-R_)<7)|(np.abs(rr-R_*.45)<6)|(np.abs(xx-w/2)<4)&(rr>R_)|(xx%(w-1)<9)|(xx>w-10)
    col[lead]=6;Image.fromarray(np.clip(col,0,255).astype('uint8')).save(path);return path
def glassmat(path,st):
    m=bpy.data.materials.new('kinh');t=m.node_tree;e=t.nodes.new('ShaderNodeEmission');i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(path);e.inputs[1].default_value=st
    t.links.new(i.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],t.nodes['Material Output'].inputs[0]);return m
def lancet(w,spring,h0,m,k=1.0,n=20,name='lan'):
    """Ô cửa sổ nhọn phẳng trong mặt xz, đáy ở h0."""
    f=pointed(w,k);top=spring+float(f(0));v=[];q=[];uv=[]
    for x in np.linspace(-w/2,w/2,n+1):
        for z in(h0,spring+float(f(x))): v.append((x,0,z));uv.append((x/w+.5,(z-h0)/(top-h0)))
    for i in range(n): q.append((2*i,2*i+2,2*i+3,2*i+1))
    d=mesh(name,v,q,m);u=d.uv_layers.new(name='U')
    for p in d.polygons:
        for l in p.loop_indices: u.data[l].uv=uv[d.loops[l].vertex_index]
    return d
def beam(a,b,w0,w1,col,st):
    """Vệt sáng mờ từ cửa sổ a xuống nền b."""
    m=bpy.data.materials.new('beam');t=m.node_tree;L=t.links;tc=t.nodes.new('ShaderNodeTexCoord');sp=t.nodes.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['UV'],sp.inputs[0])
    def M(op,a,b=None):
        n=t.nodes.new('ShaderNodeMath');n.operation=op;n.use_clamp=op=='SUBTRACT'
        for k,v in enumerate((a,b)):
            if v is None: continue
            if isinstance(v,(int,float)): n.inputs[k].default_value=v
            else: L.new(v,n.inputs[k])
        return n.outputs[0]
    u=M('SINE',M('MULTIPLY',sp.outputs[0],math.pi));fac=M('MULTIPLY',M('POWER',u,2.0),M('POWER',M('SUBTRACT',1,sp.outputs[1]),1.3));e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=hexc(col);L.new(M('MULTIPLY',fac,st),e.inputs[1])
    ad=t.nodes.new('ShaderNodeAddShader');tr=t.nodes.new('ShaderNodeBsdfTransparent');L.new(e.outputs[0],ad.inputs[0]);L.new(tr.outputs[0],ad.inputs[1]);L.new(ad.outputs[0],t.nodes['Material Output'].inputs[0])
    a=Vector(a);b=Vector(b);d=(b-a).normalized();c=bpy.context.scene.get('eye') or (0,0,0);s=d.cross((a+b)/2-Vector(c)).normalized()
    me=mesh('beam',[a-s*w0/2,a+s*w0/2,b+s*w1/2,b-s*w1/2],[(0,1,2,3)],m);uv=me.uv_layers.new(name='U')
    for li,co in zip(range(4),[(0,0),(1,0),(1,1),(0,1)]): uv.data[li].uv=co
    o=obj('beam',me);o.visible_shadow=False;o.visible_diffuse=False;o.visible_glossy=False
def codex(loc,rot=0,s=1,ink='#3a2415',gold='#c9982e'):
    """Sách chép tay mở."""
    pg=mat('pg','#ecdcb6',.8);cv=mat('cv','#5e1f1a',.6);e=obj('bk',None,loc,(0,0,rot),s);o=box(1.75,1.2,.05,cv,(0,0,.03),bev=.02);o.parent=e
    for q in(-1,1):
        f=lambda x,y,q=q: .07+.13*np.sin(np.clip(np.abs(x)/.82,0,1)*math.pi)**.7*(1-.35*np.abs(x)/.82)
        o=grid('pg',0 if q>0 else -.82,.82 if q>0 else 0,-.55,.55,40,4,f,pg);o.parent=e
        g=random.Random(3+q)
        for c in(0,1):
            x0=q*(.13 if q>0 else .74)+c*.33 if q>0 else -.74+c*.33
            for i in range(15):
                y=.42-i*.058;w=.27*(1 if i%5!=4 else g.uniform(.4,.8));big=c==0 and i<4
                if big and i==0:
                    m_=mat('gl',gold,.25,1);xx=x0+.055;o=box(.13,.2,.006,m_,(xx,y-.085,float(f(xx,0))+.012),bev=0);o.parent=e
                xa=x0+(.14 if big else 0);ww=w-(.14 if big else 0);xm=xa+ww/2;sl=(float(f(xa+ww,0))-float(f(xa,0)))/ww
                o=box(ww,.02,.002,bpy.data.materials.get('ink') or mat('ink',ink,.9),(xm,y,float(f(xm,0))+.007),(0,-math.atan(sl),0),0);o.parent=e
    return e
def candle(loc,h=.5,r=.06,pw=18):
    wx=mat('sap','#efe0b8',.5,Subsurface_Weight=.4);obj('cd',lathe('cd',[(r,0),(r,h-.02),(r*.8,h),(r*.5,h-.03),(.01,h-.03)],wx,32),loc);glowvol((loc[0],loc[1],loc[2]+h-.005),.24,.035,20,loc[0]);light('POINT',(loc[0],loc[1],loc[2]+h+.1),(0,0,0),pw,'#ffa858',.03)

# ---------- các cảnh ----------
def gothic():
    S=stone('da','#c9b598','#9c8669',.35,.85,.35,.05);F=stone('nen','#8a7a68','#584c42',.6,.35,.15,.02);eye=(-1.6,-9.5,2.5);bpy.context.scene['eye']=eye
    W=13;L=7.2;nb=8;sp=6.3;ar=pointed(L-1.5,1.05);H1=12.5;H2=23
    box(60,120,.4,F,(0,45,-.2),bev=0)
    flut=lambda t,z: 1+.17*abs(math.cos(4*t))**.6
    P=lathe('tru',[(1.02,0),(1.02,.35),(.82,.55),(.8,.7),(.74,.8),(.74,sp-.5),(.95,sp-.1),(1.0,sp)],S,96,flut);V=lathe('ng',[(.2,0),(.2,13.2),(.34,13.7)],S,20)
    A=archwall(L-1.5,1.5,sp,H1,1.3,S,1.05);up=archwall(4.9,2.3,17.6,H2,.9,S,1.1,name='up')
    g=[glassmat(glass(f'{HERE}/out/_kinh{i}.png',seed=i+2,bands=3),2.2) for i in range(3)];LN=[lancet(2.15,18.7,13.9,x,1.05) for x in g]
    for s in(-1,1):
        x=s*W/2
        for i in range(-1,nb):
            y=i*L+L/2
            o=obj('a',A,(x,y,0),(0,0,math.pi/2));archrib(L-1.5,sp,.16,S,y,x-s*.62,1.05,math.pi/2);archrib(L-1.5+.9,sp,.1,S,y,x-s*.68,1.0,math.pi/2)
            box(1.3,1.5,H2-sp,S,(x,y-L/2,(H2+sp)/2),bev=.05);box(1.5,L,.28,S,(x-s*.1,y,H1+.1),bev=.08)
            obj('u',up,(x,y,0),(0,0,math.pi/2));
            for q in(-1,1): obj('gl',LN[(i+q+s)%3],(x+s*.12,y+q*1.2,0),(0,0,math.pi/2))
            tube([(x,y,13.6),(x,y,21.5)],.13,S);box(1.0,4.9,.3,S,(x,y,13.7),bev=.05)
            obj('p',P,(x,y-L/2,0))
            for q in(-.42,0,.42): obj('v',V,(x-s*(.72+.12*(q==0)),y-L/2+q,sp),(0,0,0))
            o=box(.6,L,14,S,(s*(W/2+7.5),y,7),bev=0);obj('glb',lancet(2.6,6.6,2.2,g[(i+s)%3],1.05),(s*(W/2+7.15),y,0),(0,0,math.pi/2));tube([(s*(W/2+7.0),y-L/2,0),(s*(W/2+7.0),y-L/2,9.5)],.3,S)
            if 0<=i: light('AREA',(s*(W/2+5.5),y,9),(0,y+2,0),420,'#ffe3b0',5)
    for s in(-1,1): box(7.5,64,.3,S,(s*(W/2+4),26,11.6),bev=0)
    f1=pointed(W,1.0);f2=pointed(L,1.0);top=H2-3.2
    for i in range(-1,nb):
        y=i*L+L/2;n=36;hf=lambda a,b: top+np.maximum(f1(a),f1(0)*f2(b)/f2(0))
        o=grid('vom',-W/2,W/2,-L/2,L/2,60,n,hf,S);o.location=(0,y,0);archrib(W,top,.22,S,y-L/2)
        for q in(-1,1):
            p=[(a,y+q*a*L/W,float(top+f1(a))) for a in np.linspace(-W/2,W/2,40)];tube(p,.16,S)
        obj('boss',lathe('b',sphere(.42),S,24),(0,y,top+float(f1(0))-.05))
    ye=nb*L;rs=glassmat(glass(f'{HERE}/out/_hoa.png',1024,1024,seed=9,n=900,bands=1),3.2)
    box(W+2,.6,H2+12,S,(0,ye+1.0,H2/2+6),bev=0);M_=128;v=[(0,0,0)]+[(4.7*math.cos(a*2*math.pi/M_),0,4.7*math.sin(a*2*math.pi/M_)) for a in range(M_)];d=mesh('hoa',v,[(0,1+k,1+(k+1)%M_) for k in range(M_)],rs);u=d.uv_layers.new(name='U')
    for p in d.polygons:
        for l in p.loop_indices: c=v[d.loops[l].vertex_index];u.data[l].uv=(.5+c[0]/9.4,.5+c[2]/9.4)
    obj('hoa',d,(0,ye+.6,19.5))
    for r in(4.75,2.0): tube([(r*math.cos(a),ye+.5,19.5+r*math.sin(a)) for a in np.linspace(0,2*math.pi,90)],.2,S)
    for k in range(12): a=k*math.pi/6;tube([(2*math.cos(a),ye+.5,19.5+2*math.sin(a)),(4.7*math.cos(a),ye+.5,19.5+4.7*math.sin(a))],.11,S)
    for k in range(5): obj('lc',lancet(1.5,10.5,4.5,g[k%3],1.05),((k-2)*2.1,ye+.6,0))
    for i,c in zip(range(0,nb),['#ffd890','#9fc0ff','#ffb0a0','#ffe0a0','#a8c8ff','#ffc890','#ffd890','#b0c0ff']):
        y=i*L+L/2
        for q in(-1.2,1.2): beam((W/2-.2,y+q,17.2),(-W/2+2.5,y+q-1.5,.1),2.2,3.0,c,.11)
        l=light('SPOT',(W/2-.4,y,17),(-W/2+3,y-1.5,0),5200,c,.6);l.data.spot_size=rad(26);l.data.spot_blend=.8
    b=mat('ghe','#4a2d1a',.6)
    for s in(-1,1):
        for i in range(13): box(3.9,.12,.95,b,(s*2.95,3+i*1.9,.55),bev=.03);box(3.9,.55,.09,b,(s*2.95,2.68+i*1.9,.5),bev=.02)
    flat('#4a5a80',.35);light('AREA',(-3,-8,10),(0,20,8),1500,'#ffdcb0',6);light('AREA',(0,ye-6,8),(0,ye,10),1500,'#ffe0b0',5);haze('#8a7c78',210,('kinh','beam'));cam(eye,(-.1,20,9.3),21)
def augustine():
    G=stone('co','#7c8848','#4c5a2c',.3,.95,.6,.12);hf=lambda x,y:.8*(fbm(x/14+2,y/14,5)-.5)+np.clip((y-22)/20,0,2)*-5
    grid('g',-60,70,-14,70,420,300,hf,G);sea(col='#2b5f78',z=-7)
    M=stone('tg','#d9b98a','#a78660',.8,.9,.5,.04);box(40,.55,1.35,M,(4,7.5,.5),bev=.06);box(40,.75,.16,M,(4,7.5,1.22),bev=.04)
    ml=mat('la','#6f8a35',.5);mt=mat('th','#5b4331',.9);T=olive(ml,mt,15000,2.5,'le');T2=olive(ml,mt,12000,2.3,'le2')
    for o in T: obj('t',o,(4.3,4.6,0),(0,0,.5),1.18)
    for x,y,s in [(-7,15,1.2),(10.5,12,1.3),(1,17,1.1),(16,18,1.3),(-14,20,1.2)]:
        for o in T2: obj('t',o,(x,y,float(hf(np.array([[x]],float),np.array([[y]],float))[0,0])),(0,0,x),s)
    pe=[mat('le1','#d8b23a',.4,Subsurface_Weight=.1),mat('le2','#b9b545',.4,Subsurface_Weight=.1),mat('le3','#d99a3a',.4,Subsurface_Weight=.1)];cu=mat('cu','#4a3018',.8)
    D=[lathe('qle',smoothprof([(.01,-.14),(.09,-.13),(.15,-.05),(.14,.05),(.075,.15),(.05,.21),(.01,.235)],7),m,36) for m in pe];st=lathe('cg',[(.012,.2),(.01,.34)],cu,8)
    def pear(p,r,s=1): q=random.randrange(3);obj('q',D[q],p,r,s);obj('c',st,p,r,s)
    for i in range(95):
        a=random.random()*6.28;e=random.uniform(-.55,.5);pear((4.3+2.65*math.cos(a)*math.cos(e),4.6+2.3*math.sin(a)*math.cos(e),3.35+1.5*math.sin(e)),(random.uniform(-.2,.2),.2,i),.95)
    B=stone('ban','#e0c69c','#b2936a',.9,.8,.35,.03);box(3.6,1.5,.2,B,(2.3,-.9,1.0),bev=.05)
    for x in(.9,3.7): box(.4,1.1,.95,B,(x,-.9,.45),bev=.05)
    codex((1.85,-1.0,1.1),rad(10),1.0)
    for p,r in [((3.15,-.75,1.24),(0,0,0)),((3.45,-.95,1.24),(.1,0,1)),((3.3,-1.25,1.22),(1.45,0,.6)),((3.72,-.62,1.24),(0,.1,2)),((3.42,-.72,1.47),(.2,.1,2)),((2.95,-1.38,1.22),(1.5,0,2.3))]: pear(p,r,1.02)
    for i in range(40): x=random.gauss(4.2,1.8);y=random.gauss(3.6,1.4);pear((x,y,float(hf(np.array([[x]],float),np.array([[y]],float))[0,0])+.12),(1.5,random.random()*3,random.random()*6),.95)
    gr=mat('gr','#8b9650',.8);V=[]
    for i in range(26000): x=random.uniform(-16,18);y=random.uniform(-7,16);V.append((x,y,0))
    a=np.array(V);a[:,2]=hf(a[:,0],a[:,1])+.05+.12*np.random.rand(len(a));obj('gr',leaves('gr',a,.09,gr))
    w=mat('wn','#e8d2ac',.9);rf=mat('ng','#b5603a',.9)
    for i in range(38): x=random.uniform(-95,-15);y=random.uniform(95,130);s=random.uniform(3,7);z=-7;box(s,s,random.uniform(3,8),w,(x,y,z+2),bev=.03);obj('rf',lathe('rf',[(s*.74,0),(.01,1.5)],rf,4,smooth=False),(x,y,z+5),(0,0,math.pi/4))
    I=stone('isl','#8b8fa6','#666a82',.02,.95,.2,1);grid('far',-900,900,500,900,300,90,lambda x,y:-15+170*np.maximum(fbm(x/260+4,y/250,7,True)-.45,0)*1.6*np.exp(-((y-700)/140)**2),I)
    sky(14,-50,.22,1,1.8,clouds=(2.2,1.2,0),cover=.48);sun(17,-62,7.5,'#ffc07a',.7);haze('#ecc9a4',700);cam((-.3,-6.4,2.6),(.95,2,1.85),29,5,6.2)
def tile(name,a,b,c,scale=3.2):
    """Gạch men hoa văn sao tám cánh, vẽ bằng numpy."""
    from PIL import Image
    n=512;y,x=np.mgrid[0:n,0:n]/n*2-1;p=lambda q:tuple(int(q[i:i+2],16) for i in(1,3,5))
    s=np.minimum(np.maximum(abs(x),abs(y)),(abs(x)+abs(y))/1.414);d=s-.62;im=np.zeros((n,n,3));im[:]=p(a)
    im[d<0]=p(b);im[np.abs(d)<.045]=p(c);r=np.hypot(x,y);t=np.arctan2(y,x);fl=r<.34*(1+.35*np.cos(8*t));im[fl]=p(c);im[r<.13]=p(a)
    cx,cy=1-abs(x),1-abs(y);q=(cx+cy)<.42;im[q]=p(c);im[(cx+cy)<.3]=p(b);f=f'{HERE}/out/_{name}.png';Image.fromarray(im.astype('uint8')).save(f)
    m=mat(name,a,.18,Coat_Weight=.5);N_=N(m,'ShaderNodeTexImage');N_.image=bpy.data.images.load(f);tc=N(m,'ShaderNodeTexCoord');mp=N(m,'ShaderNodeMapping');mp.inputs['Scale'].default_value=(scale,)*3;L=m.node_tree.links
    L.new(tc.outputs['Object'],mp.inputs[0]);N_.projection='BOX';N_.projection_blend=.1;L.new(mp.outputs[0],N_.inputs[0]);L.new(N_.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Base Color']);return m
def avicenna():
    B=stone('gach','#d8ae78','#a87d4e',.5,.85,.35,.03);T=tile('men','#0f5d86','#1fa0a8','#f3ead0',.55);F=stone('nen','#c9a982','#9b7d5c',.6,.5,.2,.02);IN=emis('den','#ffb562',3.2)
    box(90,90,.4,F,(0,20,-.2),bev=0);Y=22;X0=5.5
    def iwan(x,y,w,h,rot,s=1):
        e=obj('iw',None,(x,y,0),(0,0,rot),s);sp=h*.52;f=pointed(w*.62,1.08);top=sp+float(f(0))
        a=obj('a',archwall(w*.62,0,sp,h,1.0,T,1.08),(0,0,0));a.parent=e
        for q in(-1,1): o=box(w*.19,1.0,h,T,(q*w*.405,0,h/2),bev=.04);o.parent=e;o=box(.25,1.1,h,B,(q*w*.305,0,h/2),bev=.04);o.parent=e;o=box(.3,1.15,h+.3,B,(q*w*.5,0,h/2),bev=.04);o.parent=e
        o=box(w+.3,1.15,.4,B,(0,0,h+.2),bev=.05);o.parent=e;r=archrib(w*.62,sp,.13,B,-.5,0,1.08);r.parent=e
        o=box(w*.62,.2,top,B,(0,3.2,top/2),bev=0);o.parent=e;d=obj('d',lancet(w*.2,sp*.55,0,IN,1.08),(0,3.05,0));d.parent=e;o=box(w*.62,3,.1,B,(0,1.7,top),bev=0);o.parent=e
        return top
    iwan(X0,Y,13,15,0)
    for s in(-1,1):
        for i in range(4): iwan(X0+s*(9.3+i*5.4),Y+.6,5.2,7.4,0)
        for i in range(5): iwan(X0+s*20,Y-3.6-i*5.4,5.2,7.4,-s*math.pi/2)
    dm=lathe('vom',smoothprof([(5.4,0),(5.4,2.4),(5.9,3.4),(5.95,4.6),(5.2,7.2),(3.3,9.8),(1.2,11.4),(.25,12.2),(.01,12.6)],14),tile('men2','#178a98','#0f6f92','#eddfae',.42),128,lambda t,z:1+(.018*abs(math.cos(16*t)) if z>2.6 else 0));obj('vom',dm,(X0,Y+9,14.2));obj('ch',lathe('ch',smoothprof([(.05,0),(.05,.5),(.3,.8),(.05,1.1),(.2,1.4),(.03,1.7),(.01,2.6)],6),mat('vg','#d9a63a',.25,1),24),(X0,Y+9,26.6))
    for s in(-1,1):
        o=lathe('tp',[(1.25,0),(1.0,18),(1.5,18.4),(1.5,19.6),(1.0,19.7),(.95,22),(1.1,22.3),(.01,24.6)],B,48);obj('tp',o,(X0+s*9.5,Y+4,0));obj('tpx',lathe('tpx',[(1.13,10),(1.09,14)],T,48),(X0+s*9.5,Y+4,.0),(0,0,0),(1.02,1.02,1))
    sea(mat('nuoc','#0c2f3c',.03),.5,.06,3,.06).scale=(11,26,1);bpy.data.objects['sea'].location=(X0,5.5,0)
    for q in(-1,1): box(.5,26.8,.22,B,(X0+q*5.7,5.5,.1),bev=.05)
    for q in(-1,1): box(11.9,.5,.22,B,(X0,5.5+q*13.2,.1),bev=.05)
    cy=cypress(mat('cy','#1d3327',.7))
    for s in(-1,1):
        for i in range(0 if s>0 else 1,4): obj('cy',cy,(X0+s*8.4,-2+i*5.2,0),(0,0,i),(1,1,.85))
    for s in(-1,1):
        for i in range(4): light('POINT',(X0+s*(9.3+i*5.4),Y+2,2.6),(0,0,0),160,'#ffa050',.3)
    light('POINT',(X0,Y+1.7,4.5),(0,0,0),900,'#ffa858',.5);stars(1300);grad('#e79a72','#5c6aa8','#101a44',.55);light('SUN',(-30,-16,22),(0,0,0),1.1,'#ffc9a8',2);haze('#a98aa0',330,('star','den'));cam((-3.2,-16.5,3.6),(1.9,10,7.1),25)
def anselm():
    S=stone('cat','#ead9b0','#c9ae7c',.4,.95,.3,.03);R_=stone('dao','#7f9a55','#8b7a5c',.16,.95,.7,.4)
    hh=lambda x,y:-3+17*np.exp(-(((x-9)/15)**2+((y-62)/13)**2))+20*np.exp(-(((x-16)/8)**2+((y-68)/8)**2))*(fbm(x/9,y/9,6,True)+.3)+3*(fbm(x/7,y/7,5)-.5)
    grid('dao',-30,55,30,105,420,380,hh,R_);grid('cat',-26,48,34,94,260,200,lambda x,y:-2.3+4*np.exp(-(((x-9)/19)**4+((y-60)/17)**4)),S)
    drop=lambda x,y:float(hh(np.array([[x]],float),np.array([[y]],float))[0,0]);ml=mat('la','#4f7434',.6);mt=mat('th','#5b4331',.9)
    O=[olive(ml,mt,7000,name='o%d'%i) for i in range(2)];P=[pine(mat('la2','#3f6230',.6),mt,5000,'pn')];cy=cypress(mat('cy','#2c4a2a',.7))
    k=0
    while k<210:
        x=random.uniform(-14,34);y=random.uniform(42,88);z=drop(x,y)
        if z<2.2 or z>17: continue
        k+=1;c=random.random()
        if c<.45:
            for p in O[k%2]: obj('o',p,(x,y,z-.1),(0,0,k),random.uniform(.5,.85))
        elif c<.7:
            for p in P[0]: obj('o',p,(x,y,z-.1),(0,0,k),random.uniform(.4,.7))
        else: obj('o',cy,(x,y,z-.1),(0,0,k),random.uniform(.6,1))
    M=marble('mar','#f4ecdd','#c8b8a0',.7,.35)
    for a in(0,1,2):
        pass
    C=doric(4.2,.36,M);zt=drop(4,54)
    for i in range(9):
        a=i*2*math.pi/9;put_col(C,(4+3.2*math.cos(a),54+3.2*math.sin(a),zt),4.2,.36,M)
    obj('st',lathe('st',[(4.4,-3),(4.4,0),(4.0,0),(4.0,.25),(.01,.25)],M,64),(4,54,zt-.1));obj('en',lathe('en',[(2.9,0),(3.6,0),(3.6,.6),(3.8,.75),(3.0,1.7),(1.4,2.6),(.01,2.95)],M,64),(4,54,zt+4.2))
    sea(col='#14607a',scale=.28,strength=.5);w=marble('lan','#e8ddc8','#b6a68c',.9,.4);box(9,.5,1.0,w,(-3.2,-4.2,.0),bev=.05)
    ship((-7.5,30,0),rad(200),.42)
    I=stone('isl','#9aa0b8','#7a8098',.02,.95,.2,1);grid('far',-1100,1100,700,1100,320,90,lambda x,y:-15+190*np.maximum(fbm(x/260+9,y/250,7,True)-.47,0)*1.7*np.exp(-((y-900)/150)**2),I)
    sky(18,-70,.22,1,1.4,clouds=(.3,2.1,0),cover=.46);sun(22,-85,7,'#ffd29a',.7);haze('#e6cdb8',700);cam((-6.5,-8,5.2),(-.6,40,6.4),34)
def ibnrushd():
    red=stone('do','#a8382a','#7c241b',1.2,.85,.3,.02);wh=stone('tr','#e9d9b8','#c6ae84',1.2,.85,.3,.02);M=marble('mar','#cdb9a4','#8a7668',1.4,.3);gd=mat('dau','#dcc59a',.6);F=stone('nen','#b98f68','#8d6847',.5,.28,.12,.02)
    A=4.0;nx=9;ny=11;zc=3.0
    def vous(r0,r1,z,a0,a1,n,depth,s=1.0):
        """Các viên vòm đỏ trắng xen nhau."""
        G=[([],[]),([],[])]
        for i in range(n):
            v,f=G[i%2];k=6
            for j in range(k):
                t0=a0+(a1-a0)*(i+j/k)/n;t1=a0+(a1-a0)*(i+(j+1)/k)/n;b=len(v)
                for y in(-depth/2,depth/2):
                    for t,r in((t0,r0),(t1,r0),(t1,r1),(t0,r1)): v.append((r*math.cos(t),y,z+r*math.sin(t)))
                f+=[(b,b+1,b+2,b+3),(b+7,b+6,b+5,b+4),(b,b+4,b+5,b+1),(b+2,b+6,b+7,b+3)]
        return [mesh('vs',v,f,m) for (v,f),m in zip(G,(red,wh))]
    lo=vous(1.55,2.12,zc+1.75,rad(-22),rad(202),17,.5);hi=vous(1.62,2.2,zc+3.6,0,math.pi,15,.62)
    col=lathe('cot',smoothprof([(.3,0),(.3,.12),(.24,.2),(.23,.3),(.2,2.35),(.23,2.4)],6),M,40);cap=lathe('dc',smoothprof([(.23,2.4),(.27,2.55),(.25,2.68),(.42,2.95),(.46,3.0)],6),gd,40,lambda t,z:1+.06*math.cos(8*t))
    fill=wh
    for i in range(nx):
        for j in range(ny):
            x=(i-3.1)*A;y=j*3.6;obj('c',col,(x,y,0));obj('d',cap,(x,y,0));box(.8,.8,.2,gd,(x,y,3.08),bev=.03);box(.55,.52,3.6,wh,(x,y,4.9),bev=.02)
            for d in lo+hi: obj('v',d,(x+A/2,y,0))
            box(A+.02,.5,.6,wh,(x+A/2,y,zc+6.0),bev=0)
    w=mat('go','#5b3a22',.8);zt=zc+6.35;box(60,60,.2,w,(0,18,zt+.35),bev=0)
    for j in range(40): box(50,.16,.28,w,(0,-4+j*1.15,zt+.1),bev=.02)
    box(70,70,.3,F,(0,20,-.15),bev=0)
    wl=stone('tg','#b08a62','#7d5d40',.5,.9,.3,.03);box(60,.4,12,wl,(0,ny*3.6,5),bev=0)
    for q in(-16,26): box(.4,60,12,wl,(q,18,5),bev=0)
    br=mat('bz','#b9842f',.25,1);g=emis('den','#ffcf8a',14)
    for i in range(0,nx,1):
        for j in range(1,ny,2):
            x=(i-2.6)*A;y=j*3.6+1.8;obj('l',lathe('l',smoothprof([(.02,-.3),(.16,-.24),(.2,-.05),(.1,.12),(.03,.2)],5),br,24),(x,y,3.9));obj('f',lathe('f',sphere(.09,12),g,16),(x,y,4.1));tube([(x,y,4.1),(x,y,zt)],.012,br)
            light('POINT',(x,y,4.35),(0,0,0),70,'#ffad5c',.12)
    light('AREA',(-20,6,7),(4,10,0),2600,'#ffe2b8',5);light('AREA',(2,46,6),(2,20,2),1700,'#ffd9a0',8);l=light('SPOT',(-9,-5,8.6),(5,7,0),9000,'#ffe0b0',.25);l.data.spot_size=rad(34);l.data.spot_blend=.5
    flat('#3a4560',.28);haze('#7a5238',75,('den',));cam((1.5,-7.4,2.3),(.6,8,3.9),23)
def aquinas():
    S=stone('da','#b7a283','#86725a',.4,.9,.45,.05);w=mat('oak','#5a3820',.5);o=noise(w,2.2,10,.65,'Object',(.35,5,5));w.node_tree.links.new(ramp(w,o,[(.3,'#2e1a0f'),(.65,'#7a4e2b')]),w.node_tree.nodes['Principled BSDF'].inputs['Base Color']);bump(w,o,.3,.02)
    bpy.context.scene['eye']=(-.4,-5.6,2.9);X0=2.1
    a=obj('aw',archwall(3.0,0,4.1,9.5,1.1,S,1.05),(X0,3.2,0));archrib(3.0,4.1,.12,S,2.65,X0,1.05)
    for x0,x1 in[(-12,X0-1.5),(X0+1.5,12)]: box(x1-x0,1.1,9.5,S,((x0+x1)/2,3.2,4.75),bev=.02)
    box(3.0,1.1,2.2,S,(X0,3.2,1.1),bev=.02);g=glassmat(glass(f'{HERE}/out/_kinh_a.png',seed=5,bands=3,n=520),2.6);obj('gl',lancet(3.0,4.1,2.2,g,1.05),(X0,3.35,0));tube([(X0,3.2,2.2),(X0,3.2,6.6)],.07,S)
    for z in(3.2,4.2): tube([(X0-1.5,3.25,z),(X0+1.5,3.25,z)],.03,mat('ch','#15100c',.6))
    box(24,14,.3,S,(0,-3,-.15),bev=0);box(.6,14,9.5,S,(7.2,-3,4.75),bev=0)
    for i in range(3): box(7.0,.72,.14,w,(2.3,-1.2+i*.74,1.55),bev=.02)
    codex((2.0,-.75,1.63),rad(6),1.08)
    e=codex((4.35,-.1,1.63),rad(-28),.0001)
    cv=['#5e1f1a','#23405e','#5b4a24','#2f4a33','#6a2c20']
    for i,(x,y,r) in enumerate([(4.35,.05,.1),(4.3,.02,-.12),(4.4,.06,.05),(4.32,.0,.2)]):
        z=1.62+i*.25;box(1.05,1.35,.24,mat('pgs','#dcc89c',.9),(x,y,z+.12),(0,0,r),.01)
        for q in(0,1): box(1.14,1.42,.035,mat('bi',cv[i],.6),(x,y,z+.02+q*.21),(0,0,r),.01)
        box(.06,1.42,.25,mat('bi',cv[i],.6),(x-.57*math.cos(r),y-.57*math.sin(r),z+.12),(0,0,r),.02)
    for i,(x,y,h) in enumerate([(.1,.35,.5),(.5,.55,.72),(.92,.62,.94),(1.36,.6,.66),(3.25,.62,.82)]): candle((x,y,1.63),h,.065,9)
    ik=mat('sg','#2a1d14',.3);obj('ik',lathe('ik',smoothprof([(.12,0),(.14,.1),(.1,.2),(.07,.24)],5)+[(.05,.24),(.05,.1)],ik,32),(3.3,-.75,1.63))
    c=mat('long','#f2ead8',.7);v=[];f=[]
    for i in range(21):
        t=i/20;wd=.07*math.sin(math.pi*min(1,.15+t*.95))**.6;z=.25+t*.95;xx=.25*t*t;k=len(v);v+=[(xx-wd,0,z),(xx,.012,z+.02),(xx+wd*.7,0,z)]
        if i: f+=[(k-3,k-2,k+1,k),(k-2,k-1,k+2,k+1)]
    o=obj('q',mesh('q',v,f,c,True),(3.3,-.75,1.63),(rad(8),rad(8),.3))
    for i,(x,cl) in enumerate([(-.7,'#ffd890'),(0,'#9fb8ff'),(.7,'#ffb090')]): beam((X0+x,3.0,4.4),(X0+x-1.9,-1.6,1.6),.9,1.5,cl,.2)
    l=light('SPOT',(X0+2.0,2.4,5.6),(1.7,-.8,1.6),900,'#ffe2b0',.3);l.data.spot_size=rad(50);l.data.spot_blend=.6
    flat('#2a3452',.35);light('AREA',(-5,-4,6),(2,2,2.5),170,'#8a9ad8',2.5);cam((-.4,-5.6,2.95),(1.15,1,2.45),31,4,5.3)
def ockham():
    W=stone('voi','#e2d6bd','#bba98a',.35,.95,.4,.04);F=stone('nen','#a08a6c','#75624a',.8,.8,.3,.03);w=mat('go','#6b4526',.6);o=noise(w,2.2,10,.65,'Object',(5,5,.4));w.node_tree.links.new(ramp(w,o,[(.3,'#3a2314'),(.65,'#865832')]),w.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
    bpy.context.scene['eye']=(-.5,-7.5,2.4)
    box(20,.5,8,W,(0,4,4),bev=0);box(14,13,.3,F,(0,-2,-.15),bev=0)
    for y0,y1 in[(-10,.4),(1.5,4)]: box(.6,y1-y0,8,W,(6.3,(y0+y1)/2,4),bev=0)
    box(.6,1.1,3.3,W,(6.3,.95,1.65),bev=0);a=obj('aw',archwall(1.1,0,5.0,8,.6,W,1.05),(6.3,.95,0),(0,0,math.pi/2))
    sun(38,78,16,'#ffe0ae',.35);beam((6.0,.95,4.9),(1.3,-.1,.05),1.0,1.25,'#ffe6bf',.4)
    X0=2.0;Y0=.2
    obj('ghe',lathe('g',[(.01,.92),(.56,.92),(.58,.96),(.58,1.02),(.55,1.05),(.01,1.05)],w,64),(X0,Y0,0))
    for i in range(3):
        t=i*2.094+.4;p=Vector((.52*math.cos(t),.52*math.sin(t),0));q=Vector((.3*math.cos(t),.3*math.sin(t),.95));d=q-p;obj('ch',lathe('ch',[(.045,0),(.06,.5),(.045,d.length)],w,20),p+Vector((X0,Y0,0)),d.to_track_quat('Z','Y').to_euler())
    cv=mat('bi','#5e1f1a',.6);box(.72,.5,.13,mat('pgs','#e6d5ab',.9),(X0,Y0,1.125),(0,0,.3),.01)
    for q in(0,1): box(.78,.55,.025,cv,(X0,Y0,1.063+q*.137),(0,0,.3),.01)
    dk=mat('sat','#2b2722',.5,.8);box(.09,.05,1.5,w,(-.4+4.6,3.7,4.9),bev=.01);box(.8,.05,.09,w,(-.4+4.6,3.7,5.2),bev=.01)
    flat('#8fa6c8',.16);light('AREA',(-4,-6,6.5),(1,2,1.5),110,'#b8c8ea',4);cam((-.5,-7.5,2.4),(.75,1,1.95),30,5,7.9)
X={'gothic':.35,'augustine':0,'avicenna':.45,'anselm':-.1,'ibnrushd':.4,'aquinas':.55,'ockham':.6}
if __name__=='__main__':
    for a in sys.argv[4:]:
        reset();t=time.time();globals()[a]();render(f'{HERE}/out/{a}.png',int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),X.get(a,0),bounces=8);print('DONE',a,round(time.time()-t),flush=True)
