"""Cảnh thế kỷ 17. Cách dùng: python baroque.py RỘNG CAO SỐ_MẪU tên_cảnh ..."""
import sys,time
from renaissance import *
def bez(pts,r,m,cyc=False,rs=None,name='bz'):
    c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=5;c.use_fill_caps=True;s=c.splines.new('BEZIER');s.bezier_points.add(len(pts)-1);s.use_cyclic_u=cyc
    for i,(bp,co) in enumerate(zip(s.bezier_points,pts)): bp.co=co;bp.handle_left_type=bp.handle_right_type='AUTO';bp.radius=rs[i] if rs else 1
    c.materials.append(m);return obj(name,c)
def dutchwin(x,y,z,w,h,rot,fr,st=4,col='#e6eeff',nx=3,ny=5,light_to=None,pw=300):
    """Cửa sổ kính chì. Mặt phẳng xz, quay quanh z."""
    e=obj('cs',None,(x,y,z),(0,0,rot));P=lambda o:setattr(o,'parent',e);P(box(w,.03,h,emis('troi',col,st),(0,.12,0),bev=0))
    for i in range(nx+1): P(box(.07 if i in(0,nx) else .035,.1,h,fr,(-w/2+i*w/nx,0,0),bev=.008))
    for i in range(ny+1): P(box(w,.1,.07 if i in(0,ny) else .035,fr,(0,0,-h/2+i*h/ny),bev=.008))
    if light_to: n=Vector((math.sin(rot),-math.cos(rot),0))*.35;light('AREA',(x+n.x,y+n.y,z),light_to,pw,'#fff0d6',min(w,h)*.9)
def quillpen(loc,rz=.3,s=1):
    c=mat('long','#f2ead8',.7);v=[];f=[]
    for i in range(21):
        t=i/20;wq=.07*math.sin(math.pi*min(1,.15+t*.95))**.6;z=.2+t*.95;xx=.25*t*t;k=len(v);v+=[(xx-wq,0,z),(xx,.012,z+.02),(xx+wq*.7,0,z)]
        if i: f+=[(k-3,k-2,k+1,k),(k-2,k-1,k+2,k+1)]
    obj('q',mesh('q',v,f,c,True),loc,(rad(8),rad(8),rz),s);obj('ik',lathe('ik',smoothprof([(.12,0),(.14,.1),(.1,.2),(.07,.24)],5)+[(.05,.24),(.05,.1)],mat('sg','#2a1d14',.3),32),loc,(0,0,0),s)
def globe(loc,r,m,w):
    obj('qc',lathe('qc',sphere(r,48),m,72),loc,(rad(20),rad(14),0));o=obj('vm',lathe('vm',[(r*1.03,-.03),(r*1.3,-.03),(r*1.3,.03),(r*1.03,.03)],w,80),loc);tube([(loc[0]+r*1.08*math.cos(a),loc[1],loc[2]+r*1.08*math.sin(a)) for a in np.linspace(0,2*math.pi,80)],.018,mat('dg','#b98a3c',.25,1))
    for k in range(4): a=k*math.pi/2+.5;tube([(loc[0]+r*1.2*math.cos(a),loc[1]+r*1.2*math.sin(a),loc[2]),(loc[0]+r*.75*math.cos(a),loc[1]+r*.75*math.sin(a),loc[2]-r*1.45)],.035,w)
    obj('de',lathe('de',[(r*.85,-.05),(r*.85,.04),(.01,.06)],w,48),(loc[0],loc[1],loc[2]-r*1.48))
def globemat(name='dia'):
    m=mat(name,'#c9a86a',.4,Coat_Weight=.5);o=noise(m,2.1,9,.6);m.node_tree.links.new(ramp(m,o,[(.47,'#3f6674'),(.5,'#d8bd83'),(.68,'#a87f45')]),m.node_tree.nodes['Principled BSDF'].inputs['Base Color']);return m
def books(loc,n,w=.8,d=1.05,seed=0):
    g=random.Random(seed);z=loc[2];pp=mat('ggy','#e2d2aa',.9);cv=['#4a1a18','#1f3348','#5b4a24','#2b3f2c','#3a2a1c']
    for i in range(n):
        r=g.gauss(0,.14);t=g.uniform(.13,.23);c=mat('bbi',g.choice(cv),.5);box(w*.95,d*.95,t-.04,pp,(loc[0],loc[1],z+t/2),(0,0,r),.005)
        for q in(0,1): box(w,d,.025,c,(loc[0],loc[1],z+.012+q*(t-.025)),(0,0,r),.006)
        box(.05,d,t,c,(loc[0]-w/2*math.cos(r),loc[1]-w/2*math.sin(r),z+t/2),(0,0,r),.015);z+=t
    return z
def baroque():
    W=stone('tuong','#b9ab92','#95876e',.35,.95,.25,.03);fr=wood('khung','#2a1a10','#5a3a22',(4,4,.5),.4);a=marble('g1','#e6dece','#a79f92',.9,.18);b=marble('g2','#26262c','#4a4a55',.9,.15)
    checker(-12,12,-10,6,1.15,a,b,0,.006);obj('n',mesh('n',[(-30,-20,-.02),(30,-20,-.02),(30,20,-.02),(-30,20,-.02)],[(0,1,2,3)],mat('n','#3a3630',.9)))
    box(26,.4,8,W,(0,6,4),bev=0);bd=mat('chan','#3a5a78',.3,Coat_Weight=.4);box(26,.06,.45,bd,(0,5.78,.22),bev=.01)
    for y0,y1 in[(-12,-2.6),(.1,1.9),(4.6,6)]: box(.4,y1-y0,8,W,(7.4,(y0+y1)/2,4),bev=0)
    for y in(-1.25,3.25): box(.4,2.7,1.5,W,(7.4,y,.75),bev=0);box(.4,2.7,2.3,W,(7.4,y,6.9),bev=0);dutchwin(7.4,y,3.6,2.7,4.3,-math.pi/2,fr,6,light_to=(1.5,y-.5,1),pw=620)
    for i in range(7): box(.35,18,.45,fr,(-9+i*3,-3,7.5),bev=.03)
    box(26,18,.1,fr,(0,-3,7.8),bev=0)
    # bàn phủ thảm
    X,Y=3.6,2.2;from PIL import Image as I_
    n=512;y_,x_=np.mgrid[0:n,0:n]/n*2-1;u=np.abs((x_*3)%1-.5)*2;v=np.abs((y_*3)%1-.5)*2;im=np.zeros((n,n,3));im[:]=(118,26,24);im[(u+v)<.8]=(24,44,82);im[(u+v)<.45]=(206,160,84);im[np.abs(np.maximum(u,v)-.92)<.05]=(206,160,84);im[(np.maximum(np.abs(x_),np.abs(y_))>.84)]=(24,44,82);im[(np.maximum(np.abs(x_),np.abs(y_))>.94)]=(190,140,70);I_.fromarray(im.astype('uint8')).save(f'{HERE}/out/_tham.png')
    tm=mat('tham','#7a1a18',.95,Sheen_Weight=.4);ti=N(tm,'ShaderNodeTexImage');ti.image=bpy.data.images.load(f'{HERE}/out/_tham.png');tm.node_tree.links.new(ti.outputs[0],tm.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
    def cloth(x,y): dx=np.maximum(np.abs(x)-1.75,0);dy=np.maximum(np.abs(y)-.95,0);dd=np.hypot(dx,dy);return 2.02-np.clip(dd*6,0,1.25)-0*dd+.02*fbm(x*3,y*3)
    nx,ny=150,100;xs=np.linspace(-2.15,2.15,nx);ys=np.linspace(-1.35,1.35,ny);V=[(x+.07*math.sin(y*9)*(abs(x)>1.8),y+.07*math.sin(x*8)*(abs(y)>1.0),float(cloth(np.array(x),np.array(y)))) for y in ys for x in xs];Fq=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]
    d=mesh('th',V,Fq,tm,True);uv=d.uv_layers.new(name='U');co=np.array([[(i%nx)/(nx-1),(i//nx)/(ny-1)] for i in range(nx*ny)]);li=np.zeros(len(d.loops),int);d.loops.foreach_get('vertex_index',li);uv.data.foreach_set('uv',co[li].ravel());obj('th',d,(X,Y,0))
    for p,q in[(-1.5,-.7),(1.5,-.7)]: obj('ch',lathe('ch',smoothprof([(.12,0),(.16,.1),(.09,.3),(.17,.6),(.1,.9)],6),fr,24),(X+p,Y+q,0))
    globe((X+.9,Y+.15,2.95),.52,globemat(),fr);codex((X-.55,Y-.25,2.04),.15,.72);books((X-1.45,Y+.45,2.03),4,.7,.95,3)
    B=mat('dong','#b98a3c',.22,1);o=obj('ong',lathe('ong',[(.06,-.7),(.07,-.68),(.07,-.2),(.085,-.18),(.085,.25),(.1,.27),(.1,.72),(.115,.74),(.115,.8),(.09,.8)],B,32),(X-.1,Y+.55,2.35),(rad(74),0,rad(62)));obj('gia',lathe('gia',[(.2,0),(.18,.03),(.03,.06),(.03,.3)],B,24),(X-.1,Y+.55,2.03))
    # bản đồ treo tường
    gm=globemat('bando');box(4.0,.04,2.5,gm,(1.1,5.74,4.5),bev=0);
    for z in(3.2,5.8): obj('tr',lathe('tr',[(.07,-2.15),(.07,2.15)],fr,16),(1.1,5.7,z),(0,rad(90),0));
    # ghế
    gx,gy=1.1,.6;lt=mat('da','#7c2622',.5)
    for p in(-.4,.4):
        for q in(-.4,.4): box(.09,.09,1.15 if q<0 else 2.4,fr,(gx+p,gy+q,.57 if q<0 else 1.2),bev=.015)
    box(.95,.95,.14,lt,(gx,gy,1.2),bev=.05);box(.85,.07,.65,lt,(gx,gy+.4,2.0),bev=.03)
    flat('#3a4664',.16);light('AREA',(-6,-7,6),(2,2,2),90,'#9ab0e0',4);haze('#2e2820',60,('troi',));cam((-1.7,-8.2,2.7),(.7,2,3.0),25)
def bacon():
    M=stone('da','#e2c9a2','#a88a66',.35,.9,.6,.08);R_=stone('de','#8a7762','#57493c',.25,.95,.8,.3);sea(col='#174a5e',scale=.22,strength=.7)
    C=doric(26,2.3,M)
    for x,y in((-6.5,40),(17.5,40)):
        put_col(C,(x,y,3.2),26,2.3,M);box(8,8,1.6,M,(x,y,2.5),bev=.15);box(6.8,6.8,1.3,M,(x,y,30.3),bev=.12)
        for i in range(34): a=random.random()*6.28;r=random.uniform(3,7.5);s=random.uniform(1.2,3.2);o=obj('kh',lathe('kh',[(.01,-.6),(.8,-.4),(1,.05),(.7,.5),(.01,.65)],R_,7,lambda t,z:1+.25*math.sin(3*t+i),False),(x+r*math.cos(a),y+r*math.sin(a),.2+.5*random.random()),(random.random(),random.random(),a),s)
    # thuyền buồm lớn
    w=wood('van','#3a2415','#7a5230',(1,5,5));sl=mat('buom','#efdfc0',.9);e=obj('tau',None,(6.3,57,.1),(0,0,rad(198)),1.55);n=36;q=16;v=[];f=[]
    for i in range(n+1):
        t=i/n;x=-6.5+13*t;wd=1.75*math.sin(math.pi*min(1,t*.92+.1))**.55;top=2.3+1.5*max(0,(.3-t)/.3)**1.2+1.1*max(0,(t-.78)/.22)**1.5
        for j in range(q+1): a=math.pi*j/q;v.append((x,-wd*math.cos(a)*(1+.12*math.sin(a)),top-(top+.6)*math.sin(a)**.75))
    for i in range(n):
        for j in range(q): k=i*(q+1)+j;f.append((k,k+1,k+q+2,k+q+1))
    o=obj('than',mesh('than',v,f,w,True));o.parent=e;v2=[v[i*(q+1)+j] for i in range(n+1) for j in(0,q)];v2=[(x,y*.96,z-.35) for x,y,z in v2];o=obj('bo',mesh('bo',v2,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],w));o.parent=e
    def sail(x,z0,z1,w0,w1,bulge=.9):
        V=[];F=[];a=14;b=10
        for i in range(a+1):
            for j in range(b+1): s=i/a*2-1;t=j/b;V.append((x+bulge*math.sin(math.pi*(t*.85+.08))*(1-.5*s*s),s*(w0+(w1-w0)*t)/2,z0+(z1-z0)*t))
        for i in range(a):
            for j in range(b): k=i*(b+1)+j;F.append((k,k+1,k+b+2,k+b+1))
        o=obj('bu',mesh('bu',V,F,sl,True));o.parent=e;t=tube([(x,-w1/2-.2,z1),(x,w1/2+.2,z1)],.06,w);t.parent=e
    for x,h in((-3.6,9.5),(0,12.5),(3.6,10.8)):
        t=obj('cot',lathe('c',[(.16,0),(.07,h)],w,12),(x,0,1));t.parent=e;sail(x+.15,3.2,h*.56,5.2 if x==0 else 4.3,4.4 if x==0 else 3.6);sail(x+.12,h*.59,h*.84,3.9 if x==0 else 3.2,2.7 if x==0 else 2.2,.65)
        o=obj('co',mesh('co',[(x,0,h+.9),(x,0,h+1.4),(x+1.5,.15,h+1.1)],[(0,1,2)],mat('co','#b5342a',.8)));o.parent=e
    t=tube([(6,0,3.4),(9.2,0,5)],.1,w);t.parent=e
    sky(7,8,.24,1,2.2,clouds=(4.1,1.3,0),cover=.44,ctint='#ffcf9a',cst=1.6);sun(10,14,7,'#ffb871',1.0);light('SUN',(-20,-30,22),(0,40,8),1.1,'#cfe0ff',5);haze('#eebd8c',420);cam((-9,-16,6.2),(-1.0,40,12.2),27)
def hobbes():
    G=stone('co','#77803f','#4f5a2c',.06,.95,.6,.4);hf=lambda x,y:10*(fbm(x/60+1,y/60,6)-.5)+np.clip((y-70)/60,0,1)*14*np.exp(-((x-26)/70)**2)
    grid('g',-220,260,-25,330,560,460,hf,G);d=dropf(hf);X,Y=27,128;Z=12
    # thân khổng lồ ghép bằng người
    def shape(u,a):
        """u 0..1 từ hông tới cổ, a góc: trả về điểm trên thân"""
        z=u*40;wx=17+7*math.sin(math.pi*min(1,u*1.05)**1.5)*(u<.93)-0;wx=np.interp(u,[0,.35,.7,.86,.95,1],[19,18,23,20,9,5.2]);wy=np.interp(u,[0,.5,.8,1],[11,12,10,5]);return Vector((wx*math.cos(a),wy*math.sin(a),z))
    P_=lathe('ng',smoothprof([(.01,0),(.62,0),(.5,.7),(.42,1.5),(.15,1.75),(.3,1.95),(.34,2.25),(.2,2.55),(.01,2.62)],5),mat('ng0','#3a3a46',.85),10);cs=['#3a3a46','#5a4034','#6b5a44','#2c3a48','#7a6a58','#4a2c2c'];PP=[]
    for i,c in enumerate(cs): m=P_.copy();m.materials.clear();m.materials.append(mat('ng%d'%(i+1),c,.85));PP.append(m)
    e=obj('kl',None,(X,Y,Z),(0,0,0))
    def pop(fn,nu,na,a0=math.pi,a1=2*math.pi,s=1.0):
        for i in range(nu):
            for j in range(na):
                a=a0+(a1-a0)*(j+(i%2)*.5)/na;p=fn((i+.3)/nu,a);o=obj('p',PP[random.randrange(6)],p,(random.gauss(.12,.08),random.gauss(0,.08),random.random()*6),s*random.uniform(.9,1.15));o.parent=e
    core=mat('lõi','#26242a',.95);V=[];F=[];n1,n2=30,48
    for i in range(n1+1):
        for j in range(n2): p=shape(i/n1,2*math.pi*j/n2);V.append((p.x*.97,p.y*.97,p.z))
    for i in range(n1):
        for j in range(n2): F.append((i*n2+j,i*n2+(j+1)%n2,(i+1)*n2+(j+1)%n2,(i+1)*n2+j))
    o=obj('loi',mesh('loi',V,F,core,True));o.parent=e;pop(shape,19,44,math.pi*.98,2*math.pi*1.01,1.12)
    def arm(s):
        pts=[Vector((s*20,-3,33)),Vector((s*29,-12,24)),Vector((s*36,-22,30))]
        def f(u,a):
            t=u*2;i=min(1,int(t));c=pts[i].lerp(pts[i+1],t-i);dd=(pts[i+1]-pts[i]).normalized();x=dd.cross(Vector((0,0,1))).normalized();y=dd.cross(x);r=5.4-2.2*u;return c+x*r*math.cos(a)+y*r*math.sin(a)
        pop(f,15,16,0,2*math.pi,1.0);V=[];F=[]
        for i in range(17):
            for j in range(16): V.append(f(i/16,2*math.pi*j/16)*.99)
        for i in range(16):
            for j in range(16): F.append((i*16+j,i*16+(j+1)%16,(i+1)*16+(j+1)%16,(i+1)*16+j))
        o=obj('ar',mesh('ar',V,F,core,True));o.parent=e
    arm(-1);arm(1);sk=mat('mat','#c99a72',.7);gd=mat('vang','#d9a63a',.25,1);hr=mat('toc','#4a3424',.9)
    def P(o): o.parent=e;return o
    for s in(-1,1): P(obj('tay',lathe('ty',sphere(3.1,20),sk,24),(s*37,-23.5,31.5)))
    P(obj('co',lathe('co',[(5.0,0),(4.6,5)],sk,40),(0,0,38.5)));P(obj('dau',lathe('dau',smoothprof([(.01,0),(4.2,1.2),(5.9,5),(6.5,10),(6.0,14),(3.8,17),(.01,18)],8),sk,48),(0,-.5,41.5),(0,0,0),(1,1.05,1)))
    P(obj('toc',lathe('tc',smoothprof([(7.6,0),(7.8,5),(7.4,11),(5.5,15.5),(.01,17.2)],8),hr,48,lambda t,z:1+.05*math.sin(18*t+z)),(0,2.4,42.2)));P(obj('mui',lathe('m',[(.01,0),(1.2,.4),(.5,4.6),(.01,5)],sk,16),(0,-7.0,49)))
    for s in(-1,1): P(obj('mt',lathe('mt',sphere(.85,12),mat('mt','#1c1410',.3),16),(s*2.5,-6.9,53),(0,0,0),(1.3,.6,.8)));P(box(3.2,.8,.6,hr,(s*2.5,-7.1,54.6),(0,s*-.12,0),.2))
    P(box(4.6,1,.8,hr,(0,-6.9,48.2),bev=.3));P(obj('rau',lathe('r',[(.01,-4.5),(1.4,-1.5),(1.7,0),(.01,.4)],hr,12),(0,-6.2,46)))
    P(obj('vm',lathe('vm',[(6.9,0),(7.4,.2),(7.4,2.2),(6.9,2.3)],gd,64),(0,0,57.4)))
    for k in range(10): a=k*math.pi/5;P(obj('gai',lathe('g',[(1.3,0),(.7,1.5),(.9,2.5),(.01,4.2)],gd,8),(7.0*math.cos(a),7.0*math.sin(a),59.5)));P(obj('ng',lathe('n',sphere(.6,10),mat('hn','#a8232c',.15,Coat_Weight=1),14),(7.5*math.cos(a+.3),7.5*math.sin(a+.3),58.6)))
    P(obj('kiem',lathe('k',[(.01,-6),(1.1,-5.5),(.5,-4),(.5,0),(4.4,.2),(4.4,1.0),(.8,1.2),(.9,28),(.01,33)],mat('thep','#c8ccd4',.18,1),4,smooth=False),(-37,-25,31.5),(rad(6),rad(10),0),(1,.5,1)))
    st=tube([(37,-25,12),(38.5,-25.5,58)],.55,gd);P(st);P(tube([(38.5+3.2*math.sin(t)*(1-t/9),-25.5,58+3.2-3.2*math.cos(t)*(1-t/9)) for t in np.linspace(0,6.2,40)],.55,gd))
    WL=[stone('t%d'%i,a,b,.4,.9,.25,.03) for i,(a,b) in enumerate([('#d9c19a','#b39a72'),('#cbb08a','#a68a64'),('#e2d6bd','#bcae92')])];rf=stone('mai','#8f4a30','#65311f',.5,.85,.4,.05);D=mat('toi','#241f1c',.4);T=stone('gio','#d9c8a8','#b39f7c',.6,.8,.2,.02)
    for i in range(95):
        x=random.gauss(10,17);y=random.uniform(34,84);z=d(x,y);s=random.uniform(3,5.5);h=random.uniform(3,5.5);r=random.random()*3;box(s,s*.8,h,WL[i%3],(x,y,z+h/2-.3),(0,0,r),.03);o=obj('rf',mesh('hip',[(-s/2-.3,-s*.4-.3,0),(s/2+.3,-s*.4-.3,0),(s/2+.3,s*.4+.3,0),(-s/2-.3,s*.4+.3,0),(-s/2,0,2.3),(s/2,0,2.3)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],rf),(x,y,z+h-.3),(0,0,r))
    x,y=6,56;z=d(x,y);box(6,13,8,WL[2],(x,y,z+4),bev=.05);box(4.2,4.2,15,WL[2],(x,y-8,z+7.5),bev=.05);obj('ch',lathe('ch',[(3.1,0),(.01,12)],rf,4,smooth=False),(x,y-8,z+15),(0,0,math.pi/4))
    ml=mat('la','#44552a',.7);mt=mat('th','#4a382a',.9);O=olive(ml,mt,7000,2.2,'o')
    for i in range(70): x=random.uniform(-70,80);y=random.uniform(6,100);[obj('o',o,(x,y,d(x,y)-.2),(0,0,i),random.uniform(.7,1.3)) for o in O]
    sky(12,-70,.18,1,2.6,clouds=(2.3,3.1,0),cover=.38,ctint='#ffd0a0',cst=1.2);sun(17,-95,6.5,'#ffc183',1);haze('#d9b898',620);cam((-14,-21,15),(-1,60,27),26)
def descartes():
    W=stone('tuong','#8a7a66','#62543f',.4,.95,.4,.04);w=wood('go');wd=wood('go2','#3a2314','#7a4e2c');F=wood('san','#2e1e12','#6a4628',(.5,4,4),.45);S=stone('da','#a8967e','#7a6a55',.6,.9,.5,.05)
    box(24,18,.3,F,(0,-2,-.15),bev=0);box(24,.5,9,W,(0,5,4.5),bev=0);box(.5,18,9,W,(8.4,-3,4.5),bev=0)
    X=4.3
    for q in(-1,1): box(.55,1.3,3.0,S,(X+q*1.75,4.3,1.5),bev=.06)
    box(4.6,1.6,.4,S,(X,4.2,3.2),bev=.06);box(3.0,.1,3.0,mat('lo','#120c09',1),(X,4.74,1.5),bev=0);o=obj('ong',mesh('ong',[(-1.9,-.6,0),(1.9,-.6,0),(1.9,.6,0),(-1.9,.6,0),(-1.2,0,5.6),(1.2,0,5.6),(1.2,.6,5.6),(-1.2,.6,5.6)],[(0,1,5,4),(1,2,6,5),(3,0,4,7)],W),(X,4.3,3.4))
    for i,(x,y,r) in enumerate([(-.6,0,.1),(.5,.1,-.1),(0,-.2,.05),(.1,.15,.5)]): obj('cui',lathe('cui',[(.01,-.95),(.15,-.95),(.14,.95),(.01,.95)],mat('cui','#2a160c',.9),12),(X+x*.5,4.25+y,.22+(i>1)*.24),(rad(90),0,rad(90)+r))
    for x,h in((-.55,1.0),(.0,1.5),(.5,1.1)): glowvol((X+x,4.25,.35),h,.3,17,x)
    light('POINT',(X,3.9,.95),(0,0,0),420,'#ff8a3a',.35)
    # bàn với nến, sáp chảy, giấy
    tx,ty=2.3,-.2;obj('mt',lathe('mt',[(.01,1.68),(1.5,1.68),(1.53,1.74),(1.5,1.8),(.01,1.8)],wd,72),(tx,ty,0));obj('ch',lathe('ch',smoothprof([(.6,0),(.5,.1),(.14,.3),(.2,.8),(.12,1.2),(.3,1.68)],6),wd,32),(tx,ty,0))
    B=mat('dong','#b98a3c',.25,1);obj('cn',lathe('cn',smoothprof([(.3,0),(.28,.04),(.07,.1),(.05,.3),(.12,.38)],6)+[(.01,.38)],B,40),(tx+.55,ty+.35,1.8));candle((tx+.55,ty+.35,2.17),.55,.07,38)
    sap=mat('sapv','#e8cf8a',.35,Subsurface_Weight=.6);hfx=lambda x,y:.2*np.exp(-((x/.3)**2+(y/.24)**2)**1.6)+.035*np.exp(-((x-.12)/.55)**2-((y+.05)/.42)**2)*(1+.6*(fbm(x*5,y*5)-.5));o=grid('sap',-.9,.9,-.75,.75,90,80,lambda x,y:hfx(x,y)-.006,sap);o.location=(tx+.15,ty-.55,1.803)
    pp=mat('giay','#efe2c2',.9)
    for i in range(4): box(.75,1.0,.008,pp,(tx-.65,ty-.2,1.806+i*.009),(0,0,.15+i*.11),0)
    ink=mat('muc','#2a1c14',.8)
    for i in range(13): box(.5*(1 if i%5 else .6),.016,.002,ink,(tx-.65+.0,ty+.15-i*.06,1.842),(0,0,.48),0)
    quillpen((tx-.1,ty+.62,1.8),-.4,.85)
    # ghế bành
    lt=mat('da','#5a2420',.5);gx,gy=.1,1.3;e=obj('ghe',None,(gx,gy,0),(0,0,rad(-38)))
    for o in [box(1.5,1.35,.3,lt,(0,0,1.0),bev=.12),box(1.5,.28,1.9,lt,(0,.7,1.9),(rad(-8),0,0),.12)]+[box(.24,1.4,.16,wd,(q*.82,0,1.6),bev=.05) for q in(-1,1)]+[box(.14,.14,1.6,wd,(q*.75,p,.8),bev=.02) for q in(-1,1) for p in(-.6,.6)]: o.parent=e
    dutchwin(-2.3,4.58,4.2,1.8,3.2,0,wd,.55,'#5f7fc0',3,5,(0,1,1),60)
    flat('#26324e',.22);light('AREA',(-5,-6,6),(2,0,2),150,'#9ab0e8',3);light('AREA',(3.5,-5,5.5),(2.2,0,1.8),130,'#ffcf98',2);haze('#1c1512',55,('troi','flame'));cam((-1.1,-7.2,3.1),(1.1,1,2.35),28,4,7)
def spinoza():
    W=stone('tuong','#a89878','#7d6e54',.4,.95,.35,.04);wd=wood('go2','#3a2314','#8a5a34');F=wood('san','#2e1e12','#6a4628',(.5,4,4),.45);B=mat('dong','#c8953f',.2,1)
    box(24,18,.3,F,(0,-2,-.15),bev=0);box(24,.5,9,W,(0,4.6,4.5),bev=0);box(7,1.7,.16,wd,(3.1,.4,1.7),bev=.03)
    for x in(.0,6.2):
        for y in(-.25,1.05): box(.18,.18,1.65,wd,(x,y,.82),bev=.02)
    dutchwin(3.4,4.17,4.5,4.4,3.8,0,wd,3.2,'#dfe8f8',5,5,(2.5,-.3,1.7),420)
    gl=mat('kinh','#ffffff',.0,Transmission_Weight=1,IOR=1.5)
    def lens(loc,r,rot,ring=True):
        R2=r*1.5;h=R2-math.sqrt(R2*R2-r*r);p=[(r*math.sin(i/14*math.pi/2),-h*math.cos(i/14*math.pi/2)) for i in range(15)];p[0]=(.0001,-h);obj('tk',lathe('tk',p+[(a,-b) for a,b in p[::-1]][1:],gl,64),loc,rot)
        if ring: obj('vg',lathe('vg',[(r*.99,-.05),(r*1.1,-.05),(r*1.1,.05),(r*.99,.05),(r*.99,-.05)],B,72),loc,rot)
    lens((1.2,.15,2.86),.78,(rad(82),0,rad(-14)));obj('gia',lathe('g',smoothprof([(.45,0),(.42,.05),(.08,.12),(.05,.24),(.06,.3)],6),B,40),(1.2,.15,1.78))
    for i,(x,y,r) in enumerate([(2.35,-.15,.26),(2.9,.1,.2),(2.62,-.42,.16)]): lens((x,y,1.86),r,(0,0,0),i<2)
    # bàn mài: bánh xe lớn và bánh nhỏ
    wx=4.9;obj('bx',lathe('bx',[(.72,-.07),(.8,-.07),(.8,.07),(.72,.07),(.72,-.07)],wd,80),(wx,.5,2.85),(rad(90),0,0))
    for k in range(6): a=k*math.pi/3;tube([(wx,.5,2.85),(wx+.74*math.cos(a),.5,2.85+.74*math.sin(a))],.035,wd)
    for q in(-.28,.28): box(.14,.12,1.9,wd,(wx,.5+q,2.5),bev=.02)
    obj('tr',lathe('t',[(.05,-.4),(.05,.4)],B,16),(wx,.5,2.85),(rad(90),0,0));obj('bn',lathe('b',[(.01,0),(.34,0),(.36,.03),(.36,.1),(.01,.02)],B,64),(3.75,.35,2.1));obj('tb',lathe('tb',[(.06,0),(.06,.35)],B,16),(3.75,.35,1.78));bez([(wx+.02,.5,3.66),(4.3,.42,2.9),(3.76,.35,1.98)],.012,mat('day','#8a7040',.9));bez([(wx,.5,2.04),(4.3,.42,2.0),(3.9,.35,1.94)],.012,mat('day2','#8a7040',.9))
    glb=mat('bui','#d8d0c0',.95)
    for i in range(70): obj('b',lathe('b',sphere(.012,6),glb,8),(random.gauss(3.5,.5),random.gauss(-.05,.25),1.79))
    books((6.0,.45,1.78),4,.75,1.0,5);codex((.25,-.1,1.78),-.35,.8)
    # kính hiển vi
    obj('hv',lathe('hv',[(.3,0),(.28,.05),(.05,.07),(.05,.1)],B,32),(2.1,.72,1.78));obj('hv2',lathe('h2',[(.05,0),(.09,.02),(.09,.3),(.13,.32),(.13,.95),(.15,.97),(.15,1.02),(.08,1.02)],B,32),(2.1,.72,1.98),(rad(-16),0,0))
    for i,(x,c) in enumerate([(2.0,'#fff2d8'),(3.4,'#ffe9c8'),(4.6,'#fff0d8')]): bpy.context.scene['eye']=(-1.1,-6.6,3.1);beam((x,4.1,4.9),(x-1.3,-.9,1.75),1.1,1.6,c,.14)
    flat('#3a4666',.2);light('AREA',(-5,-5,6),(2,0,2),75,'#9ab0e0',3);haze('#3a3022',70,('troi','beam'));cam((-1.1,-6.6,3.1),(1.15,1,2.75),29,5,6.6)
def locke():
    W=stone('tuong','#c9bda4','#a39577',.4,.95,.3,.03);wd=wood('go2','#3a2012','#8a552e');F=wood('san','#2e1e12','#6a4628',(.5,4,4),.45);box(24,18,.3,F,(0,-2,-.15),bev=0)
    for x0,x1 in[(-12,.2),(5.6,12)]: box(x1-x0,.5,9,W,((x0+x1)/2,4,4.5),bev=.02)
    box(5.4,.5,1.9,W,(2.9,4,.95),bev=.02);box(5.4,.5,2.2,W,(2.9,4,7.9),bev=.02);box(5.9,.8,.14,wd,(2.9,3.8,1.95),bev=.03)
    for x in(.25,2.9,5.55): box(.13,.16,4.9,wd,(x,3.8,4.35),bev=.02)
    for z in(1.98,4.4,6.75): box(5.4,.16,.12,wd,(2.9,3.8,z),bev=.02)
    # biển và tàu ngoài cửa sổ
    sea(mat('bien','#1b5a70',.12),1500,-9,.2,.6).location=(0,1520,0);sl=mat('sail','#f0e4cc',.9);w2=mat('wood','#3a2415',.8)
    for x,y,s in((26,95,2.6),(52,150,2.8)):
        e=obj('t',None,(x,y,-9),(0,0,.5),s);o=obj('h',mesh('h',[(-3,0,0),(3,0,0),(3.8,0,1.6),(-3.6,0,1.9),(-2.6,-.9,1.5),(2.8,-.9,1.3),(-2.6,.9,1.5),(2.8,.9,1.3)],[(0,1,5,4),(1,2,5),(0,4,3),(4,5,2,3),(0,6,7,1)],w2));o.parent=e
        for i,h in((-1.5,4.5),(.4,6),(2.1,4.8)):
            for z0,z1,wz in((1.8,h*.62,1.5),(h*.66,h,1.05)): o=obj('b',mesh('b',[(i-wz*.3,-wz,z0),(i+wz*.3,wz,z0),(i+wz*.25,wz*.8,z1),(i-wz*.25,-wz*.8,z1)],[(0,1,2,3)],sl));o.parent=e
    # bàn với tờ giấy trắng
    box(6.4,2.2,.16,wd,(3.2,.2,1.7),bev=.04)
    for x in(.25,6.1): box(.2,.2,1.65,wd,(x,-.65,.82),bev=.03)
    pp=mat('giaytrang','#fbf6ea',.85);v=[];f=[];nx=24
    for i in range(nx+1):
        for j in range(2): t=i/nx;v.append((-.8+1.6*t,(-1.05+2.1*j)*.5,.012+.11*max(0,t-.86)**1.2*4+.05*max(0,.1-t)*6))
        if i: k=2*i;f.append((k-2,k,k+1,k-1))
    obj('gt',mesh('gt',v,f,pp,True),(1.7,-.2,1.785),(0,0,.1),1.12);quillpen((3.05,.35,1.78),-.3,.95)
    # quả dứa
    sk=mat('dua','#c98a2c',.55);la=mat('ladua','#5f8446',.5);px,py,pz=4.3,.0,1.82;obj('qd',lathe('qd',smoothprof([(.01,0),(.3,.05),(.44,.3),(.46,.6),(.36,.95),(.2,1.08),(.01,1.12)],8),sk,48),(px,py,pz));sc=lathe('vay',[(.12,0),(.085,.05),(.03,.085),(.01,.13)],stone('vay','#d9a03a','#8a6a2a',3,.5,.3,.02),6,smooth=False);N0=150
    for i in range(N0):
        u=(i+.5)/N0;z=.06+1.0*u;r=np.interp(z,[0,.05,.3,.6,.95,1.08,1.12],[.2,.3,.44,.46,.36,.2,.05]);a=i*2.39996;nrm=Vector((math.cos(a),math.sin(a),np.interp(z,[0,.3,.6,1.1],[-.5,0,.1,.9])));obj('vy',sc,(px+r*math.cos(a),py+r*math.sin(a),pz+z),nrm.to_track_quat('Z','Y').to_euler())
    for i in range(34):
        a=i*2.39996;u=i/34;L=.45+.55*u;out=.9-.75*u;v=[];f=[]
        for k in range(9): t=k/8;rr_=.06+out*L*t**1.4*.7;z=1.08+L*(t-.45*out*t*t);wq=.055*(1-t)**.7;c=Vector((math.cos(a)*rr_,math.sin(a)*rr_,z));s=Vector((-math.sin(a),math.cos(a),0))*wq;v+=[c-s,c+s];f+=[(2*k-2,2*k-1,2*k+1,2*k)] if k else []
        obj('ld',mesh('ld',v,f,la,True),(px,py,pz))
    books((5.6,.3,1.78),5,.8,1.05,8);globe((.1,2.5,1.1),.62,globemat(),wd)
    flat('#4a5a7a',.0);sky(20,-10,.3,1,1.3,clouds=(1.3,.9,0),cover=.47);light('AREA',(2.9,3.3,4.6),(2.5,-1,1.6),330,'#fff2dc',4);sun(33,28,7,'#ffe0b0',.6);light('AREA',(-5,-6,6),(2,0,2),240,'#ffe6c8',4);cam((-1.0,-6.6,3.3),(1.05,1,2.7),28,5,6.4)
def leibniz():
    W=stone('tuong','#d6cdb8','#b3a88e',.35,.9,.25,.02);a=marble('g1','#e6dece','#a79f92',.9,.12);b=marble('g2','#6a4a3a','#8a6a55',.9,.12);checker(-12,14,-10,5,1.4,a,b,0,.006);obj('n',mesh('n',[(-30,-20,-.02),(30,-20,-.02),(30,20,-.02),(-30,20,-.02)],[(0,1,2,3)],mat('n','#3a3630',.9)))
    wd=wood('oc','#2a150b','#6e3d1e',(5,5,.4),.3);G=mat('vang','#d9a63a',.22,1);Tm=stone('nep','#efe7d6','#cfc5ae',.5,.7,.15,.01)
    gaps=[(-4.6,-2.2),(1.4,3.8),(7.4,9.8)];xs=[-14]+[q for g in gaps for q in g]+[16]
    for i in range(0,len(xs),2): box(xs[i+1]-xs[i],.6,10,W,((xs[i]+xs[i+1])/2,5,5),bev=.02)
    for x0,x1 in gaps: obj('aw',archwall(x1-x0,0,6,10,.6,W,.5001),((x0+x1)/2,5,0));archrib(x1-x0+.2,6,.1,Tm,4.65,(x0+x1)/2,.5001);[box(.2,.2,6,Tm,(x,4.65,3),bev=.03) for x in(x0-.1,x1+.1)];[box(.05,.05,7.1,Tm,(x0+(x1-x0)*k/3,5,3.55),bev=0) for k in(1,2)];[box(x1-x0,.05,.05,Tm,((x0+x1)/2,5,z),bev=0) for z in(1.2,2.4,3.6,4.8,6)]
    box(40,.6,6,W,(0,5,13),bev=0)
    def clock(x,y,hand=True):
        e=obj('dh',None,(x,y,0));P=lambda o:setattr(o,'parent',e);P(box(1.5,1.0,1.2,wd,(0,0,.6),bev=.05));P(box(1.65,1.1,.14,wd,(0,0,1.25),bev=.03));P(box(.16,.8,3.0,wd,(-.5,0,2.8),bev=.02));P(box(.16,.8,3.0,wd,(.5,0,2.8),bev=.02));P(box(1.0,.1,3.0,mat('sau','#1a0e08',.8),(0,.32,2.8),bev=0));P(box(1.55,1.0,.14,wd,(0,0,4.35),bev=.03))
        for z in(1.42,4.2): P(box(1.15,.75,.18,wd,(0,0,z),bev=.02))
        P(box(1.5,.95,1.6,wd,(0,0,5.2),bev=.04));P(box(1.75,1.1,.16,wd,(0,0,6.05),bev=.03));P(obj('m',lathe('m',smoothprof([(.95,0),(.8,.25),(.35,.4),(.2,.6),(.01,.62)],6),wd,4,smooth=False),(0,0,6.13),(0,0,math.pi/4)));P(obj('qc',lathe('q',sphere(.14,16),G,24),(0,0,6.9)))
        for q in(-1,1): P(obj('ct',lathe('ct',[(.07,0),(.07,.1),(.05,.14),(.05,1.3),(.08,1.36)],G,16),(q*.68,-.5,4.5)))
        P(obj('mat',lathe('mat',[(.01,0),(.58,0)],mat('mt','#f6efdc',.4),64),(0,-.49,5.2),(rad(90),0,0)));P(obj('vien',lathe('vn',[(.58,-.02),(.66,-.02),(.66,.05),(.58,.05)],G,64),(0,-.5,5.2),(rad(90),0,0)));ik=mat('den','#17120f',.4)
        for k in range(12): t=k*math.pi/6;P(box(.035,.01,.12 if k%3 else .18,ik,(.47*math.sin(t),-.51,5.2+.47*math.cos(t)),(0,t,0),0))
        for t,L in((rad(305),.3),(rad(60),.44)): P(box(.035,.012,L,ik,(L/2*math.sin(t),-.525,5.2+L/2*math.cos(t)),(0,t,0),0))
        t=rad(7);L=2.35;P(box(.035,.02,L,G,(-L/2*math.sin(t),-.05,4.15-L/2*math.cos(t)),(0,t,0),0));P(obj('ql',lathe('ql',sphere(.27,20,.35),G,48),(-L*math.sin(t),-.05,4.15-L*math.cos(t)),(rad(90),0,0)))
        for q,z in((-.24,2.7),(.24,2.9)): P(obj('ta',lathe('ta',[(.01,0),(.08,.02),(.08,.55),(.01,.58)],G,24),(q,.1,z)));P(tube([(q,.1,z+.58),(q,.1,4.2)],.008,G))
    clock(.35,2.3);clock(5.3,2.3)
    Gs=stone('co','#6f8a3f','#4a6228',.2,.95,.5,.1);obj('vg',mesh('vg',[(-80,5.6,-.1),(90,5.6,-.1),(90,160,-.1),(-80,160,-.1)],[(0,1,2,3)],Gs));hd=mat('hang','#2f4a26',.8);cy=cypress(hd)
    for i in range(6):
        for q in(-7,2.6,12.2): box(3.4,3.2,.9,hd,(q,11+i*7,.45),bev=.1);obj('cy',cy,(q-2.6,9+i*7,0),(0,0,i),.65)
    for i in range(40): obj('cy',cy,(-60+i*3.4,66,0),(0,0,i),1.5)
    obj('ho',lathe('ho',[(3.2,0),(3.2,.5),(2.8,.5),(2.8,.3),(.01,.3)],Tm,48),(7.5,30,0))
    # lá cây rơi trên sàn: không có hai chiếc nào giống hệt nhau
    for i,c in enumerate(['#c07a2a','#a8452a','#8a9a3a']): obj('la',leaves('la',[(random.uniform(-2,6.5),random.uniform(-4.5,1),.03) for _ in range(16)],.16,mat('lk%d'%i,c,.6)))
    sky(28,-160,.28,1,1.2,clouds=(.4,.4,0),cover=.5);sun(30,35,8,'#ffe0b0',.5);light('AREA',(-4,-8,7),(2,2,3),520,'#ffe9cf',5);haze('#cfc8b4',260);cam((-2.9,-7.9,3.0),(-.2,2,3.45),25)
X={'baroque':.35,'bacon':0,'hobbes':0,'descartes':.55,'spinoza':.45,'locke':.1,'leibniz':-.1}
if __name__=='__main__':
    for a in sys.argv[4:]:
        reset();t=time.time();globals()[a]();render(f'{HERE}/out/{a}.png',int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),X.get(a,0),bounces=8);print('DONE',a,round(time.time()-t),flush=True)
