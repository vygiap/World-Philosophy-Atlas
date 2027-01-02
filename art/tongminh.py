"""Cảnh Tống, Minh, Thanh. python tongminh.py RỘNG CAO SỐ_MẪU tên ... (cảnh tư tưởng mang tên idea_…)"""
from handuong import *
from handuong import day
def _s(q,l,m,sc=(1,1,1),r=(0,0,0)): return obj('o',lathe('o',sphere(q,16),m,24),l,r,sc)
MUC=lambda:mat('muc3','#2a1d18',.8)
def dadung(a='#7f8c8a',b='#3f4c50',n='danuit'): return stone(n,a,b,.35,1,.9,.16)
def cotnui(x,y,z,q,h,seed=1,m=None,thong=5):
    """Núi cột dựng đứng kiểu tranh thuỷ mặc, thông mọc trên đỉnh và vai núi."""
    r=R(seed);m=m or dadung();n=40;k=54;V=[];p1,p2,p3=[r.uniform(0,6.28) for _ in range(3)];a1=r.uniform(.12,.24)
    for i in range(n+1):
        t=i/n;w=q*(1.12-.45*t-.55*max(0,(t-.82)/.18)**2.2)
        for j in range(k):
            a=2*math.pi*j/k;u=1+a1*math.sin(2*a+p1)+.14*math.sin(5*a+p2+2.2*t)+.13*abs(math.sin(4.5*a+p3+.6*t))+.07*math.sin(17*a+p1)+.08*math.sin(11*t+3*a+p1)+.045*(round(t*9+math.sin(2*a+p2))%2)+r.uniform(-.02,.02);V.append((w*u*math.cos(a)+.12*q*math.sin(4*t+p1),w*u*.8*math.sin(a),h*t+.03*h*math.sin(3*a+p2)*t))
    F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n) for j in range(k)]+[tuple(n*k+j for j in range(k))];obj('cn',mesh('cn',V,F,m),(x,y,z))
    L=mat('thongn','#3f5a42',.8);P=[]
    for i in range(thong):
        a=r.uniform(3.4,6.0);t=r.choice((.99,.96,r.uniform(.55,.9)));w=q*(1.0-.45*t)*(.5 if t>.94 else 1.0);cx,cy,cz=x+w*math.cos(a),y+w*.8*math.sin(a),z+h*t;tube([(cx,cy,cz-.2),(cx+.12*q,cy-.1*q,cz+.16*q)],.016*q+.02,mat('thanthong','#3a2a20',.9))
        for d in range(3): P+=[(cx+(.05+.1*d)*q+r.gauss(0,.13*q),cy-.08*q+r.gauss(0,.1*q),cz+(.10+.07*d)*q+r.gauss(0,.018*q)) for _ in range(90)]
    P and obj('l',leaves('l',P,.06*q+.05,L))
def suong(pts,c='#f4efe2',a=.62):
    """Dải sương: tấm phẳng mờ dần ra mép, không thấy viền."""
    M=bpy.data.materials.get('suongm'+c+str(a))
    if not M:
        M=bpy.data.materials.new('suongm'+c+str(a));M.use_nodes=True;N=M.node_tree.nodes;L=M.node_tree.links;N.clear();o=N.new('ShaderNodeOutputMaterial');mx=N.new('ShaderNodeMixShader');t=N.new('ShaderNodeBsdfTransparent');e=N.new('ShaderNodeEmission');e.inputs[0].default_value=hexc(c);e.inputs[1].default_value=.9 if a>.3 else .35
        tc=N.new('ShaderNodeTexCoord');g=N.new('ShaderNodeTexGradient');g.gradient_type='SPHERICAL';n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.2;n.inputs['Detail'].default_value=5;m1=N.new('ShaderNodeMath');m1.operation='MULTIPLY';m2=N.new('ShaderNodeMath');m2.operation='MULTIPLY';m2.inputs[1].default_value=a*2.1;m2.use_clamp=True
        L.new(tc.outputs['Object'],g.inputs[0]);L.new(tc.outputs['Object'],n.inputs['Vector']);L.new(g.outputs['Fac'],m1.inputs[0]);L.new(n.outputs[0],m1.inputs[1]);L.new(m1.outputs[0],m2.inputs[0]);L.new(m2.outputs[0],mx.inputs[0]);L.new(t.outputs[0],mx.inputs[1]);L.new(e.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],o.inputs[0])
    for x,y,z,q in pts: obj('su',mesh('su',[(-1,0,-1),(1,0,-1),(1,0,1),(-1,0,1)],[(0,1,2,3)],M),(x,y,z),(0,0,0),(q*2.6,1,q*.75))
def thong(x,y,h,seed=1,c='#4a6a48'):
    """Cây thông dáng uốn, tán từng tầng phẳng."""
    r=R(seed);T=mat('thanthong2','#5a3c2a',.95);b=r.uniform(-.14,.14)*h;pts=[(x+b*math.sin(2.6*t)+.06*h*math.sin(7*t+seed),y,h*t) for t in np.linspace(0,1,14)];tube(pts,.035*h,T);L=mat('lathong'+c,c,.75);P=[]
    for i,t in enumerate((.5,.64,.77,.89,1.0)):
        px,py,pz=pts[int(t*13)];d=(-1 if i%2 else 1)*h*(.34-.20*(t-.5)*1.4);tube([(px,py,pz),(px+d*.6,py-.1,pz+.03*h),(px+d,py-.15,pz+.05*h)],.013*h,T)
        for _ in range(420): u=r.uniform(.1,1.15);P.append((px+d*u+r.gauss(0,.05*h),py-.12+r.gauss(0,.10*h),pz+.065*h+r.gauss(0,.014*h)))
    obj('l',leaves('l',P,.032*h,L,.5))
def mai_(x,y,h,seed=1,c='#f6d8dc'):
    """Cây mai gầy, hoa nở trên cành trần."""
    r=R(seed);T=mat('thanmai','#3a2a26',.95);P=[]
    def canh(p,d,L,w,k):
        q=[p+d*(L*t)+Vector((0,0,.10*L*math.sin(3*t))) for t in np.linspace(0,1,6)];tube([tuple(v) for v in q],w,T)
        if k<3:
            for i in range(3): e=(d+Vector((r.uniform(-.8,.8),r.uniform(-.5,.5),r.uniform(-.15,.55)))).normalized();canh(q[2+i],e,L*.62,w*.58,k+1)
        for v in q[1:]:
            if k>0 and r.random()<.9: P.append((v.x+r.gauss(0,.04),v.y-.03,v.z+r.gauss(0,.05)))
            if k>1: P.append((v.x+r.gauss(0,.08),v.y-.05,v.z+r.gauss(0,.09)))
    canh(Vector((x,y,0)),Vector((.18,0,1)).normalized(),h*.5,.05*h**.7,0);H=mat('hoamai'+c,c,.6);[_s(r.uniform(.045,.075),p,H,(1,.6,1)) for p in P]
def nho(loc,rot=0,s=1,c='#e9e2d0',c2='#2f3a44',hair='#1f1712',beard=True,hat='tu',**k): return nguoihan(loc,rot,s,c,c2,hair=hair,beard=beard,hat=hat,**k)
def sachhan(loc,rot=0,s=1,n=1,mo=False):
    """Sách đóng chỉ: bìa lam, mép giấy trắng."""
    B=mat('bialam','#2f4f6e',.8);G=mat('giays','#f2ead6',.9);os=[]
    if mo: os=[box(.42,.58,.035,G,(q*.215,0,.02),(0,rad(-q*4),0),.01) for q in(-1,1)]+[box(.02,.42,.004,MUC(),(q*(.07+.07*i),0,.046),bev=0) for q in(-1,1) for i in range(5)]
    else:
        for i in range(n): os+=[box(.42,.6,.07,G,(.02*(i%3-1),0,.045+.1*i),(0,0,.04*(i%3-1)),.005),box(.44,.62,.014,B,(.02*(i%3-1),0,.088+.1*i),(0,0,.04*(i%3-1)),.004)]
    return grp(loc,rot,s,os)
def but(loc,rot,s=1): return grp(loc,rot,s,[tube([(0,0,0),(0,.05,.42)],.016,mat('tre','#b98a4a',.6)),_s(.03,(0,-.01,-.05),MUC(),(1,1,2))])
def troi(c='#e6e0d0',c2='#b9c4c0'): pass

# ---------- Mở đầu thời kỳ ----------
def ink():
    """Tranh sơn thuỷ dựng thành khối: núi cột trong mây, người học trò ôm đàn qua cầu, thuyền câu."""
    hf=lambda x,y:np.clip((np.abs(x-3.5-1.2*np.sin(y/5))-3.4-.05*y)*.28,-.6,1.5)+.5*(fbm(x/6,y/6,4)-.5)-.0;grid('bo',-70,70,-7,70,260,200,hf,stone('bo','#8a9070','#5f6a52',.5,1,.5,.07));song(-120,120,-8,160,.02,'#7f9a9c')
    D=dadung('#8f9a96','#47545a')
    for i,(x,y,q,h) in enumerate(((10.5,33,2.6,15),(15.0,35,3.0,19),(20.5,38,3.0,14),(-9.0,38,3.0,20),(-14,35,2.6,15),(-5.2,44,2.2,13),(3.2,60,3.4,25),(-2.0,66,2.8,18),(9.5,62,2.6,19),(26,58,4,26),(-24,56,4.6,27),(-15,70,3.4,25),(14,86,4.6,33),(-7,92,5,36),(28,90,5,34))): cotnui(x,y,-1,q,h,i+3,D if y<50 else dadung('#a8b2b0','#6f7f84','danuix'))
    [suong([(r_.uniform(-34,36),y+.1*k,r_.uniform(1.5,z),r_.uniform(5,9)) for k in range(7)]) for r_,y,z in((R(2),28,3),(R(5),47,7),(R(8),55,9),(R(9),78,13))]
    W=mat('thac','#f4f6f2',.5,Emission_Color=hexc('#f4f6f2'),Emission_Strength=.25);[tube([(8.6+.10*k+.05*math.sin(5*t+k),29.6-1.2*t+.1*k,9.5*(1-t)+.2) for t in np.linspace(0,1,10)],.05,W) for k in range(5)]
    K=mat('gocau','#6a4a34',.85);n=22;[box(.52,1.5,.12,K,(-1.6+.48*i,12.2,.95+1.0*math.sin(math.pi*i/(n-1))),(0,-rad(28)*math.cos(math.pi*i/(n-1)),0),.01) for i in range(n)];[tube([(-1.6+.48*i,12.2+q,1.6+1.0*math.sin(math.pi*i/(n-1))) for i in range(n)],.04,K) for q in(-.7,.7)];[tube([(-1.6+.48*i,12.2+q,.9+1.0*math.sin(math.pi*i/(n-1))),(-1.6+.48*i,12.2+q,1.65+1.0*math.sin(math.pi*i/(n-1)))],.035,K) for q in(-.7,.7) for i in range(0,n,3)]
    nho((2.2,12.2,1.92),rad(-82),1.35,'#eee6d4','#2f3a44',arm=(.2,.45,1.1));e=nho((.6,12.2,1.72),rad(-82),1.05,'#5f7f8a','#3a2a20',beard=False,hat='toc');box(.3,1.7,.14,mat('godan','#6a3a1c',.35),(.2,12.2,3.0),(0,rad(35),rad(8)),.05)
    hall(10.8,20,1.0,4.2,3.2,2.3,rad(-20),.95,'#7a4a34');thong(8.0,15.5,6.0,3);thong(-5.2,15,7.0,8);thong(14.5,17,5.5,5);thuyen(4.2,21,.05,1.25,.9);coday(hf,-14,18,2,15,5200,.18,lambda p:abs(p[0]-3.5)<4.4)
    day(24,-58,'#ffe6c8',4.6,.3,.34,'#ebe5d4',215,'#fff4e0');haze('#e9e4d6',420);light('AREA',(0,2,8),(2.5,12,2),420,'#fff0d8',5);cam((-.3,-4.5,3.5),(1.9,13,4.3),27)
# ---------- Trang từng người ----------
COT=(-15.3,-10.2,-5.1,0,8.9,14,19)
def phonghoc(x0=-9,x1=14,y=18,c='#e6dcc4'):
    F=stone('gachlat','#8f8a80','#6a665e',.5,.5,.25,.03);box(64,40,.3,F,(3,14,-.15),bev=0);[box(64,.02,.01,mat('mach','#5a564e',1),(3,y_,.005),bev=0) for y_ in np.arange(5,18,1.6)];[box(.02,1.6,.01,mat('mach','#5a564e',1),(-20+1.6*i+.8*(j%2),5.8+1.6*j,.005),bev=0) for i in range(30) for j in range(8)];W=mat('vachg',c,.95);P=mat('cotn','#5a3422',.6);box(64,.3,9,W,(3,y,4.5),bev=0);[box(.34,.5,7.2,P,(x,y-.15,3.6)) for x in COT];box(64,.5,.45,P,(3,y-.15,6.6));box(64,.4,.7,mat('goduoi','#6a4430',.7),(3,y-.12,.35),bev=.02);box(64,26,.2,mat('tran','#4a3022',.8),(3,y-10,7.5),bev=0);[box(.4,14,.5,P,(x,y-7,7.1)) for x in COT]
def cuaso(x,y,z,w=3,h=2.6,c='#f6ecd4',st=1.1):
    P=mat('cotn','#5a3422',.6);box(w,.08,h,emis('giaycua',c,st),(x,y,z),bev=0);[box(.06,.14,h,P,(x-w/2+w*i/6,y-.05,z),bev=0) for i in range(7)];[box(w,.14,.06,P,(x,y-.05,z-h/2+h*i/5),bev=0) for i in range(6)];[box(w*.34,.15,.05,P,(x,y-.06,z+q*h*.15),bev=0) for q in(-1,1)]
def zhangzai():
    """Lớp học ở Hoành Cừ: ông viết bài ghi lên bức tường phía tây."""
    phonghoc();I=MUC();[chu(t,(8.0-.86*i,17.80,3.75),.62,I) for i,t in enumerate(('乾稱父','坤稱母','民吾同胞','物吾與也'))];cuaso(-2.5,17.8,3.4);cuaso(11.4,17.8,3.4,2.6);cuaso(-7.6,17.8,3.4)
    nho((3.5,16.4,0),rad(-22),1.7,'#6f7f86','#2a2f38',hair='#8a8378',arm=(.34,.55,1.5));but((4.25,17.45,2.7),0,1.4);nho((1.8,15.9,0),rad(-25),1.15,'#a8643a','#3a2a20',beard=False,hat='toc',arm=(.2,.42,1.15));obj('ng',lathe('ng',[(.01,.05),(.16,.05),(.2,0)],mat('sonden','#1a1210',.3),20),(2.1,16.4,1.35))
    for i,(x,y,c,h) in enumerate(((1.4,11.2,'#a8643a',1),(3.8,10.6,'#4f6f7a',1),(6.2,10.8,'#7a8a5a',1),(8.6,11.4,'#b5a582',1),(2.4,13.3,'#8a5a44',1),(5.0,13.2,'#d8cdb4',1),(7.5,13.3,'#5f5a70',1))): table(x,y+.75,0,1.3,.6,.55,'#5a3422');sachhan((x,y+.75,.58),0,.8,1,True);nho((x,y,0),rad(0),1.3,c,'#2a2f38',beard=i%3==0,hat='tu',sit=True)
    nho((-1.9,13.4,0),rad(-60),1.35,'#9a8a6c','#5a4a3a','#cfc6b8',True,None,arm=(.24,.4,1.0));tube([(-1.45,13.75,0),(-1.5,13.7,1.7)],.035,mat('gay','#5a3a20',.8));nu((-3.0,12.6,0),rad(-65),1.3,'#e6e0d2','#8a8378');nho((-3.0,11.6,0),rad(-55),.85,'#8a5a44','#3a2a20',beard=False,hat='toc')
    light('AREA',(-4,1,6.6),(3,14,2.2),1500,'#ffe8c8',5);light('AREA',(10,3,6.6),(6,14,2),700,'#e4e8f4',5);light('SPOT',(4,8,6.6),(6.6,17.8,3.8),700,'#fff0d4',.4);flat('#8a8478',.45);cam((-.2,-2.2,3.3),(2.2,13,2.9),28)
def zhuxi():
    """Học viện Bạch Lộc Động dưới chân núi: ao nửa mẫu, hươu trắng, thầy trò đi dạo."""
    hf=ground('#8f9a68','#66754a',.25,120,9,near=12);box(12.5,7.0,.5,stone('nen','#b9b2a0','#8a8474',.8,.9,.3,.03),(3.2,13.4,-.17),bev=.05);box(11.5,6.0,.06,water('ao','#4f7f8a',.03,.3,.04),(3.2,13.4,.10),bev=0)
    hall(4.6,23,0,12,4.4,3.3,0,1,'#7a3a2a',wall='#e9dfc6');hall(-8.6,21,0,7,4,2.9,rad(26),1,'#7a3a2a',wall='#e9dfc6');hall(17.5,21.5,0,7,4,2.9,rad(-26),1,'#7a3a2a',wall='#e9dfc6');D=dadung('#8f9c94','#4a5a58');[cotnui(x,y,-1,q,h,s,D,6) for x,y,q,h,s in((-15,46,6,16,3),(-3,56,7,21,5),(12,52,6.5,18,8),(25,48,6,15,11))];suong([(x,38,z,s) for x,z,s in((-14,5,5),(-2,7,6),(10,6,6),(22,5,5))])
    nho((.3,9.2,.0),rad(-62),1.65,'#eee6d4','#2f3a44','#a89e90',True,'tu',arm=(.34,.5,1.35))
    for i,(x,y,a,c) in enumerate(((2.1,8.6,75,'#5f7f8a'),(3.0,9.3,80,'#a8643a'),(1.6,7.5,60,'#7a8a5a'),(3.7,8.2,78,'#b5a582'))): nho((x,y,0),rad(a),1.38,c,'#2a2f38',beard=False,hat=('tu','toc')[i%2],arm=(.15,.45,1.2));i%2==0 and sachhan((x-.72,y+.2,1.72),rad(a),.6,1,True)
    nai((-3.6,10.6,0),rad(-70),1.3,'#f2ece0');nai((8.8,9.3,0),rad(60),1.1,'#f2ece0',False);thong(-6.0,13.5,7,3);thong(11.6,13.5,7.4,6);mai_(9.9,11.2,3.4,4);truc([(13.5+.4*i,15+.3*(i%3),0) for i in range(14)],3,6.5)
    nho((6.4,17.6,0),rad(160),1.3,'#4f5a70','#e0d6c0',beard=False,hat='toc',sit=True);sachhan((6.2,16.9,.25),0,.7,1,True);coday(hf,-15,17,2,20,8500,.18,lambda p:-3.2<p[0]<9.6 and 9.7<p[1]<17);xa_nui('#a8b4ac');day(25,-52,'#ffe6c0',4.4,.4,.36,'#e6e4d2',213,'#fff2dc');haze('#e6e4d6',420);cam((-.3,-4.1,3.6),(1.9,13,3.3),27)
def wangyangming():
    """Đêm ở Long Trường: bật dậy khỏi chiếc quan tài đá."""
    hf=ground('#5f6a52','#424c3c',.35,120,9);D=dadung('#6f7c80','#38454c');[cotnui(x,y,-1,q,h,s,D,6) for x,y,q,h,s in((-11,30,4.5,12,3),(-20,42,6,17,5),(15,34,5,13,8),(25,46,7,18,11),(3,60,6,15,2))]
    # hang đá nhỏ
    H=stone('dahang','#8a8a80','#5a5c56',.5,1,.9,.14);r=R(5);rocks([(9.6,16.5,.2,2.6),(11.5,15.2,0,2.0),(8.4,18,1.6,2.4),(11,18,2.4,2.3),(6.9,17.4,0,1.7),(12.6,17,1,2.2)],'#8a8a80','#56584f')
    S=stone('quan','#a09c90','#716e64',1,.95,.4,.04);os=[box(1.5,3.4,.25,S,(0,0,.12)),box(.18,3.4,.9,S,(-.66,0,.6)),box(.18,3.4,.9,S,(.66,0,.6)),box(1.5,.18,.9,S,(0,-1.6,.6)),box(1.5,.18,.9,S,(0,1.6,.6))];grp((4.6,11.0,0),rad(74),1.15,os);box(1.6,3.5,.22,S,(6.9,9.5,.5),(0,rad(-38),rad(68)),.04)
    nho((4.4,11.1,.28),rad(168),1.7,'#eee6d4','#2f3a44',arm=(.46,.28,1.95));light('POINT',(4.4,9.6,3.4),(0,0,0),140,'#ffe6b8',.5)
    for x,y,a in((.6,12.4,-100),(-.9,11.2,-84)): e=nho((x,y,.28),0,1.3,('#6f5a44','#4f5f5a')[x<0],'#3a2a20',beard=False,hat='toc');e.rotation_euler=(rad(90),0,rad(a))
    nho((-.2,14.2,0),rad(-105),1.35,'#7a5a44','#3a2a20',beard=True,hat='toc',sit=True);den_(1.7,10.2,0,1.6,130);leu(-5.6,17,0,1.25,.4,'#8a7a50');ngua((-3.6,14.6,0),rad(-70),1.15,'#6a4a38');[tube([(-6.6+.9*i,12.9,0),(-6.6+.9*i,12.9,1.2)],.05,mat('coc','#6a4428',.8)) for i in range(5)];tube([(-6.6,12.9,.95),(-3.0,12.9,.95)],.04,mat('coc','#6a4428',.8))
    truc([(r.uniform(12,17),r.uniform(12,19),0) for _ in range(22)]+[(r.uniform(-13,-8),r.uniform(13,20),0) for _ in range(20)],3,7.5);suong([(-10,26,2.5,4),(6,30,3,5),(18,30,3,4)],'#8a9ab8',.28);coday(hf,-14,16,2,16,6000,.2,lambda p:2.4<p[0]<8.6 and 9<p[1]<13)
    starry('#16264a','#3a5070',.5,560,lo=12);obj('tr',lathe('tr',sphere(3.6,26),emis('trang','#f6f0dc',2.3),40),(-34,140,64));light('AREA',(-7,0,13),(3,12,1),2600,'#9ab4ee',9);light('AREA',(0,22,20),(4,34,6),9000,'#8fa8e0',16);cam((-.3,-4.2,3.6),(1.8,13,3.0),27)
def lizhi():
    """Chùa bên hồ: người đầu trọc râu dài viết sách để đốt, trò nam trò nữ ngồi nghe."""
    hf=ground('#98946a','#70704c',.2,120,9,near=12);box(12,7,.35,stone('nen','#b9b2a0','#8a8474',.8,.9,.3,.03),(4.4,13.5,-.06),bev=.05);hall(5.6,21.5,0,12,4.6,3.6,0,1,RED,'#4a5a3a',wall='#d9b070');thaplau(-9,30,0,6,1.0);song(-60,60,34,70,.1,'#7f9a9c')
    table(4.5,12.0,.12,2.4,1.0,.8,'#4a2414');e=su_t((4.5,13.1,.12),rad(178),1.7,i=2,arm=(.28,.5,1.2));B=mat('raut','#4a4038',.9);obj('rau',lathe('rau',smoothprof([(.01,-.52),(.05,-.4),(.10,-.12),(.085,.04),(.01,.08)],5),B,18),(4.5,12.86,2.86),(rad(-6),0,0),(1.7,.9,1.7));sachhan((4.4,11.9,.95),rad(180),.95,1,True);but((3.95,12.2,1.45),.4,1.1);[sachhan((5.4,12.1,.93),.1,.8,6)]
    L=mat('lohuong','#5a4a34',.35,1);obj('lo',lathe('lo',smoothprof([(.01,.35),(.35,.38),(.62,.62),(.66,1.0),(.58,1.02),(.5,.75),(.01,.6)],6),L,36),(1.3,11.2,.1));[tube([(1.3+.42*math.cos(a),11.2+.42*math.sin(a),.55),(1.3+.55*math.cos(a),11.2+.55*math.sin(a),.1)],.07,L) for a in(.5,2.6,4.7)];lua_(1.3,11.2,.85,.9,230);sachhan((1.05,11.0,1.15),.6,.8,1);sachhan((1.6,11.3,1.2),-.4,.8,1)
    for i,(x,y,w,c) in enumerate(((7.2,11.0,1,'#a8524a'),(8.4,12.6,1,'#4f7f7a'),(6.1,9.3,0,'#5f7f8a'),(3.4,8.9,0,'#a8643a'),(8.1,9.2,0,'#b5a582'))): a=math.atan2(-(4.5-x),13-y);(nu if w else nho)((x,y,.12),a,1.4,c,'#e9dcc0',sit=True)
    for i,(x,c) in enumerate(((-3.0,'#3f4a5a'),(-4.3,'#5a4a5a'))): nho((x,13.4+i*.9,0),rad(-78),1.5,c,RED,beard=True,hat='cao',arm=(.3,.6,1.4) if i==0 else None)
    thong(-6.3,15,7.4,4);tree(13.6,15,0,7,3.2,'#c9a03a',6,.16,5,dens=2600);tree(-13,20,0,7,3.2,'#b5923a',6,.16,8,dens=2200);D=dadung('#98a49c','#56645f');[cotnui(x,y,-1,q,h,s,D) for x,y,q,h,s in((-20,76,8,16,3),(16,82,9,19,5),(32,76,8,15,8))];coday(hf,-15,17,2,18,7000,.17,lambda p:-1.8<p[0]<10.6 and 9.8<p[1]<17.2);day(21,-52,'#ffdcaa',4.7,.4,.3,'#e8e0c6',216,'#ffeccc');light('AREA',(1,2,7),(4.5,12.5,1.5),420,'#ffe6c0',4);cam((-.2,-3.9,3.5),(1.9,13,2.9),27)
def huangzongxi():
    """Trước lúc trời sáng: ông già viết trong căn nhà mở cửa trên đồi, dưới kia là làng và biển."""
    hf=lambda x,y:np.clip((17-y)*.13,-3.2,.35)+.5*(fbm(x/7,y/7,4)-.5)*np.clip((y-15)/4,0,1);grid('doi',-70,70,-7,46,260,200,hf,stone('doi','#6f7556','#4a5240',.5,1,.5,.07));song(-160,160,40,260,-2.9,'#5f7f90')
    P=mat('cotn','#5a3422',.7);K=mat('maira','#8a7450',.95);box(8.5,5.4,.4,mat('sango2','#7a5236',.7),(5.2,12.9,.35),bev=.04);[box(.24,.24,4.0,P,(x,y,2.5)) for x in(1.1,9.3) for y in(10.4,15.4)];box(.16,5.0,3.7,mat('vachdat2','#cdb88c',.95),(9.3,12.9,2.5),bev=0);obj('m',roof(11.6,8.4,2.6,K,.14,.16),(5.2,12.9,4.5))
    table(4.6,12.1,.55,2.6,1.1,.55,'#4a2414');nho((4.7,13.3,.55),rad(178),1.7,'#8f9a94','#2a2f38','#d8d0c4',True,'tu',sit=True,arm=(.24,.52,1.0));sachhan((4.5,12.0,1.12),rad(180),1.0,1,True);but((4.05,12.25,1.6),.3,1.1);den_(5.7,12.1,1.12,1.5,300);[sachhan((7.3+.62*(i%3),14.6,.55+.0),.05*i,.95,7+2*(i%3)) for i in range(3)];[sachhan((8.5,11.6+.75*i,.55),rad(90),.9,4+i) for i in range(3)];tube([(2.0,15.2,.55),(2.1,15.3,3.0)],.03,mat('thep','#c8ccd0',.25,1));tube([(1.98,15.2,2.5),(2.02,15.2,3.0)],.045,mat('thamk','#9a2f2a',.95))
    nho((1.9,11.3,.0),rad(20),1.4,'#5f6f7a','#2a2f38',beard=False,hat='toc',arm=(.2,.4,1.2)).location=(.2,10.6,.3);ga=mat('ga','#b5482a',.8);e=[_s(.22,(0,0,.35),ga,(.8,1.3,.9)),_s(.11,(0,.28,.62),ga),obj('m',lathe('m',[(.05,0),(.01,.14)],mat('mo','#e0a63a',.5),10),(0,.37,.62),(rad(-90),0,0)),_s(.06,(0,.28,.74),mat('mao','#d8281f',.6),(.4,1.3,1))]+[tube([(0,-.22,.45),(.03*q,-.5,.8),(.03*q,-.72,.55)],.05,mat('duoiga','#2a4a44',.6)) for q in(-1,0,1)]+[tube([(q*.07,0,.18),(q*.07,.03,0)],.02,mat('mo','#e0a63a',.5)) for q in(-1,1)];grp((-1.9,9.6,.25),rad(-55),1.5,e)
    r=R(4);W=mat('vachtrang','#d8d2c4',.9);T=mat('ngoi#3a4448','#3a4448',.7)
    for i in range(15): x,y=r.uniform(-24,14),r.uniform(28,37);z=Hh(hf,x,y);a=r.uniform(-.4,.4);grp((x,y,z),a,r.uniform(.6,.9),[box(4,2.6,1.9,W,(0,0,.95)),obj('m',roof(5,3.6,1.1,T,.2,.2),(0,0,1.9)),box(.5,.1,.6,emis('cuasang','#ffb45a',2.5 if i%3==0 else .2),(.8,-1.33,1.0),bev=0)])
    thuyen(-10,48,-2.8,1.6,.4);thuyen(4,58,-2.8,1.6,-.5);thong(-6.0,13.5,7,6);thong(12.6,16,7,3);truc([(11+R(i).random()*3,11+R(i+5).random()*3,0) for i in range(10)],4,6);S=emis('rangdong','#ff9a4a',1.6);box(400,.2,5,emis('dai1','#f0905a',.9),(0,255,-1),bev=0);obj('mt',lathe('mt',sphere(13,40),emis('mattroi','#ffc07a',2.6),60),(-28,250,-4));[box(400,.2,1.3,emis('dai%d'%i,'#%02x%02x%02x'%tuple(int(a+(b-a)*i/23) for a,b in zip((240,144,96),(52,70,112))),.85-.6*i/23),(0,258+i*.1,1.8+1.25*i),bev=0) for i in range(24)]
    starry('#2c3c64','#c98a78',.55,240,lo=26);light('AREA',(-10,10,6),(3,12,1),420,'#ffb88a',7);light('AREA',(2,1,10),(4,12,1),520,'#aab8e4',8);light('AREA',(5,8,3.6),(5,12.5,1.4),160,'#ffd8a0',1.8);cam((-.3,-4.3,4.0),(1.5,14,2.5),26)
def daizhen():
    """Phòng khảo cứu: sách chồng, quả cầu thiên văn bằng đồng, mảnh ngọc trên bàn."""
    phonghoc(c='#d8cfb8');K=mat('gokesach','#5a2f1c',.6);B=[mat('bs%d'%i,c,.85) for i,c in enumerate(('#2f4f6e','#3f6a72','#b5a070','#5a4a6a'))];r=R(6)
    for x in(-7.7,-2.6,11.4,16.4):
        for k in range(6): box(3.1,.9,.09,K,(x,17.2,.3+1.0*k))
        for q in(-1,1): box(.1,.9,5.4,K,(x+q*1.53,17.2,2.8))
        for k in range(5):
            u=-1.4
            while u<1.25: w=r.uniform(.3,.5);box(w*.94,.6,r.uniform(.3,.72),r.choice(B),(x+u+w/2,17.1,.35+1.0*k+.3),bev=.01);u+=w
    cuaso(4.4,17.8,3.5,4.6,3.2);G=mat('dongco','#b98a3a',.28,1);os=[obj('d',lathe('d',smoothprof([(.01,0),(.75,0),(.8,.12),(.3,.3),(.12,.7),(.12,1.0)],6),G,36))]+[ring(0,0,2.25,1.25,.05,G,t) for t in(rad(90),rad(0),rad(24),rad(60))]+[ring(0,0,2.25,1.12,.03,G,t) for t in(rad(115),rad(-35))]+[tube([(0,-.9,1.3),(0,.9,3.2)],.03,G),_s(.16,(0,0,2.25),mat('caudat','#2f6f7a',.4))]+[tube([(.75*math.cos(a),.75*math.sin(a),.1),(.95*math.cos(a),.95*math.sin(a),1.2),(1.25*math.cos(a),1.25*math.sin(a),2.2)],.06,G) for a in(.6,2.2,3.8,5.4)];grp((.6,12.6,0),0,1.1,os)
    table(5.2,11.5,0,3.2,1.3,1.15,'#4a2414');nho((5.2,12.8,0),rad(178),1.65,'#3f4f6a','#1f2430','#2a1f1a',True,'tu',arm=(.28,.55,1.25));J=mat('ngoc','#8fc4a0',.15,0,Coat_Weight=.6,Emission_Color=hexc('#7fd0a0'),Emission_Strength=.08);_s(.30,(4.9,11.4,1.45),J,(1.5,.9,.9));V=mat('vanngoc','#3f7a58',.3);[tube([(4.9+.44*math.cos(a+.3*k)*(.3+.17*k),11.4-.262+.012*k,1.45+.24*math.sin(a+.3*k)*(.3+.17*k)) for a in np.linspace(.2,3.4,16)],.009,V) for k in range(5)];obj('kl',lathe('kl',[(.01,0),(.26,0)],mat('kinh','#dfeef2',.02,0,Transmission_Weight=.9),40),(4.55,10.95,1.85),(rad(80),0,rad(10)));ring(4.55,10.95,1.85,.27,.025,G,rad(80));tube([(4.72,11.2,1.72),(4.85,12.0,2.0)],.02,K)
    sachhan((6.1,11.5,1.15),.1,1,6);sachhan((5.5,11.1,1.15),rad(180),.85,1,True);den_(6.6,11.4,1.15,1.2,70);[sachhan((7.9+.6*(i%2),9.9+.8*(i//2),0),.2*i,1.2,5+3*i%7) for i in range(4)];[sachhan((2.9,9.6+.7*i,0),.3*i,1.2,4+2*i) for i in range(2)]
    nho((8.3,12.8,0),rad(85),1.45,'#8a6a4a','#2a2f38',beard=False,hat='toc',arm=(.24,.45,1.2));sachhan((7.7,12.7,1.85),rad(80),.8,1,True);nho((-2.6,13.6,0),rad(-95),1.45,'#7a8a5a','#2a2f38',arm=(.2,.5,1.5))
    light('AREA',(-4,1,6.6),(4,13,1.6),1500,'#ffe6c4',5);light('AREA',(1.5,16,5),(3,10,0),420,'#fff4dc',4);light('AREA',(10,3,6.6),(6,13,1),650,'#dce6f4',5);flat('#847c70',.5);cam((-.2,-2.0,3.3),(2.2,12.5,2.6),28)

# ---------- Tư tưởng ----------
def idea_zhangzai():
    """Dưới một vòm trời, quanh một chiếc bàn tròn: ai cũng là người một nhà."""
    box(160,120,.2,water('guong','#2f4f5f',.08,.25,.08),(0,50,-.6),bev=0);M=stone('dat3','#a08a5f','#74633f',.6,1,.5,.06);obj('dia',lathe('dia',smoothprof([(.01,0),(7.6,0),(8.0,-.15),(6.6,-.9),(3,-1.6),(.01,-1.8)],6),M,80),(0,14.5,.0),(0,0,0),(1.25,.72,1))
    D=mat('vom','#2f4f7a',.6,0,Emission_Color=hexc('#3a68a8'),Emission_Strength=.28);n,k=26,64;V=[(10.6*math.cos(rad(a))*math.sin(rad(b)),17.2+4.6*math.cos(rad(b))-.0,10.6*math.sin(rad(a))*math.sin(rad(b))*.78) for b in np.linspace(90,1,n) for a in np.linspace(4,176,k)];obj('vom',mesh('vom',V,[(i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) for i in range(n-1) for j in range(k-1)],D));G=emis('saov','#ffe6b0',3);r=R(5);[_s(r.uniform(.03,.075),(x_*.97,y_-.12,z_*.97),G) for x_,y_,z_ in(V[r.randrange(len(V))] for _ in range(150))];tube([(10.6*math.cos(rad(a)),17.15,8.27*math.sin(rad(a))) for a in np.linspace(4,176,80)],.11,mat('vangn','#e0a63a',.25,1))
    W=mat('goban','#7a4a2c',.5);obj('ban',lathe('ban',smoothprof([(.01,.95),(2.5,.95),(2.55,.85),(2.4,.78),(.5,.7),(.4,.2),(.8,0)],5),W,60),(0,13.8,.05));A=mat('baton','#f0e8d8',.3);den_(0,13.8,1.0,2.0,360)
    for i in range(10): a=i*.6283;_s(.16,(2.0*math.cos(a),13.8+2.0*math.sin(a),1.06),A,(1,1,.5));_s(.11,(2.0*math.cos(a),13.8+2.0*math.sin(a),1.13),mat('gao','#f6f0e0',.9),(1,1,.5))
    P=(('ho',0,'#7a5a8a'),('quan',28,'#a8321f'),('goa',58,'#e6e0d2'),('gia',90,'#8a7a5c'),('tre',118,'#c9803a'),('linh',150,'#4f6a5a'),('nu',180,'#4f7f7a'),('nong',212,'#9a7a4a'),('su',328,'#8a7a5c'))
    for kd,a,c in P:
        q=3.35;x,y=q*1.12*math.cos(rad(a)),13.8+q*math.sin(rad(a));t=math.atan2(-(0-x),13.8-y)
        if kd in('goa','nu'): nu((x,y,.05),t,1.35,c,'#8a8378' if kd=='goa' else '#e0a63a',arm=(.2,.5,1.1))
        elif kd=='su': su_t((x,y,.05),t,1.35,i=1,arm=(.2,.5,1.1))
        else: nho((x,y,.05),t,.9 if kd=='tre' else 1.35,c,'#2f3a44','#d8d0c4' if kd=='gia' else '#1f1712',kd in('gia','quan','nong'),{'quan':'cao','tre':'toc','nong':'toc'}.get(kd,'tu'),arm=(.2,.5,1.1))
    nho((-4.9,11.0,.05),rad(-58),1.35,'#a8926a','#5a4a3a','#3a2f28',True,'toc');[tube([(-4.9+dx,11.2+dy,.05),(-4.9+dx*.7,11.15+dy*.6,2.0)],.035,mat('gay','#5a3a20',.8)) for dx,dy in((.55,.35),(-.3,.55))];nho((-3.6,10.2,.05),rad(-30),1.35,'#eee6d4','#2f3a44',arm=(-.0,.55,1.3) if False else(.35,.5,1.25))
    ox((6.6,13.0,.05),rad(75),1.1);tree(-8.0,15.2,0,3.6,1.7,'#7f9a4a',5,.13,4,dens=1700);tree(8.2,15.8,0,3.4,1.6,'#c9a03a',5,.13,7,dens=1500)
    starry('#1c2a46','#5a5a6a',.5,160,lo=14);light('AREA',(-7,0,11),(-1,13,1),1250,'#e8dcd0',8);light('AREA',(6,2,10),(2,13,1),620,'#ffe0b0',6);cam((0,-4.6,4.5),(0,13.5,3.1),29)
def idea_zhuxi():
    """Một mặt trăng, muôn dòng nước: ao nào cũng có trọn một vầng trăng."""
    hf=ground('#3f4f48','#2c3a36',.1,120,9,near=26);T=emis('trangt','#fff2cf',2.9);obj('tr',lathe('tr',sphere(2.1,36),T,54),(0,34,13.2));pass
    S=stone('boao','#8a8f88','#5c625e',.9,.9,.5,.05);N=mat('nuocao','#16303f',.04);t_=emis('trangn','#fff0c8',2.2)
    def ao(x,y,q): obj('b',lathe('b',smoothprof([(q*.94,.03),(q*.98,.17),(q*1.12,.17),(q*1.2,0)],5),S,54,lambda t,z:1+.035*math.sin(5*t+x)+.02*math.sin(9*t)),(x,y,0));obj('n',lathe('n',[(.01,.07),(q*.98,.07)],N,50),(x,y,0));obj('t',lathe('t',[(.01,0),(q*.30,0)],t_,40),(x,y-.02,.085))
    for x,y,q in((-7.2,10.6,1.45),(-2.5,9.6,1.3),(2.4,9.6,1.3),(7.2,10.6,1.45),(-5.0,13.8,1.25),(-.1,13.2,1.35),(5.0,13.8,1.25),(-9.2,16.8,1.2),(-2.6,17.0,1.1),(2.8,17.0,1.1),(9.4,16.8,1.2),(-5.9,20.5,1.0),(0,20.8,1.0),(6.2,20.5,1.0),(-10.8,24,.95),(-3,24.5,.9),(3.2,24.5,.9),(11,24,.95)): ao(x,y,q)
    K=mat('gocau','#8a5a38',.8);thuyen(-7.2,11.2,.10,.62,.35);e=[box(1.5,.9,.14,K,(0,0,.62)),tube([(-.7,0,.62),(-1.5,0,.8)],.04,K)]+[ring(.25,q*.55,.48,.46,.05,K,rad(90)) for q in(-1,1)]+[tube([(.25+.44*math.cos(a),q*.55,.48+.44*math.sin(a)),(.25-.44*math.cos(a),q*.55,.48-.44*math.sin(a))],.02,K) for q in(-1,1) for a in(0,.785,1.57,2.356)];grp((-4.6,11.7,.0),.3,1.1,e);mai_(4.5,11.8,3.2,4);nu((8.9,12.3,0),rad(70),1.45,'#a8524a',arm=(.16,.36,1.25));nho((7.95,12.5,0),rad(-95),.72,'#c9a03a','#3a2a20',beard=False,hat='toc',arm=(.1,.4,1.35))
    nho((0,7.6,0),0,1.5,'#eee6d4','#2f3a44','#a89e90',arm=(.3,.5,1.6));D=dadung('#4f6068','#26343c');[cotnui(x,y,-1,q,h,s,D,4) for x,y,q,h,s in((-16,46,5,13,3),(-26,54,7,18,5),(17,48,5.5,14,8),(28,56,7,19,11))];suong([(-14,40,3,5),(14,42,3,5),(0,44,2.5,5)],'#8fa4bc',.28)
    starry('#14223e','#3a5068',.5,420,lo=12);light('AREA',(0,8,15),(0,13,0),4200,'#a8c0ee',9);light('AREA',(0,28,22),(0,48,6),12000,'#8fa8e0',18);light('AREA',(-6,0,8),(0,11,1),700,'#ffe6c0',6);cam((0,-4.7,5.2),(0,14.5,3.4),26)
def idea_wangyangming():
    """Hoa nở trên vách núi: chỗ chưa ai nhìn thì lặng, chỗ có người nhìn thì màu sắc bừng lên."""
    hf=ground('#8a8f84','#666b62',.2,120,9);D=stone('vachx','#a0a49e','#686e6c',.45,1,.9,.14);r=R(4)
    hv=lambda x,y:np.clip((y-16.2-.8*np.sin(x/2.1)-.5*np.sin(x/.9))/1.0,0,1)*(7.4+1.3*np.sin(x/3.4)+.8*np.sin(x/1.3))+.9*(fbm(x/2.5,y/1.5,5)-.5)*np.clip((y-15.4)/1.5,0,1)-.25;grid('vach',-22,22,13,24,420,240,hv,D)
    X=mat('hoaxam','#a8aaa8',.9);XL=mat('laxam','#7c827e',.9);C=[mat('hoam%d'%i,c,.5,Emission_Color=hexc(c),Emission_Strength=.14) for i,c in enumerate(('#e8486a','#f08a3a','#f6c84a','#e87ab0'))];CL=mat('lamau','#4f9a3f',.6)
    def khom(x,z,mau,q=1):
        y=16.0+.8*math.sin(x/2.1)+.5*math.sin(x/.9);P=[]
        for _ in range(int(16*q)):
            a,b=x+r.gauss(0,.42*q),z+r.gauss(0,.32*q);yy=y-.35+r.uniform(-.15,.15);c=r.choice(C) if mau else X;w=r.uniform(.10,.16);[_s(w*.62,(a+w*math.cos(t),yy,b+w*math.sin(t)),c,(1,.5,1)) for t in np.linspace(0,6.2832,6)[:-1]];_s(w*.42,(a,yy-.05,b),C[2] if mau else X);P+=[(a+r.gauss(0,.2),yy+.12,b+r.gauss(0,.18)) for _ in range(9)]
        obj('l',leaves('l',P,.17,CL if mau else XL))
    for x,z in((-9.0,2.0),(-7.2,4.1),(-5.4,1.5),(-4.6,3.5),(-9.8,5.0),(-2.9,5.3),(-6.3,5.9)): khom(x,z,False)
    for x,z in((2.0,4.6),(3.5,2.6),(4.8,4.4),(6.2,2.9),(5.3,5.9),(3.2,6.0),(7.2,4.9),(1.9,2.2)): khom(x,z,True,1.25)
    light('SPOT',(1.6,8.0,3.2),(4.6,16,4.1),1500,'#fff0c8',.62)
    nho((1.6,9.0,0),rad(-28),1.65,'#eee6d4','#2f3a44',arm=(.1,.35,1.05));nho((-1.6,9.6,0),rad(28),1.6,'#5f6f7a','#2a2f38',beard=True,arm=(-.0+.28,.62,1.72));e=nu((9.0,11.3,0),rad(60),1.4,'#a8524a',arm=(.15,.45,1.15));nho((8.0,10.6,0),rad(-120),.85,'#c9a03a','#3a2a20',beard=False,hat='toc',arm=(.16,.42,1.3));nho((9.9,9.6,0),rad(65),1.35,'#8a7a5c','#5a4a3a','#e0d8cc',sit=True);table(8.4,9.0,0,1.1,.7,.45,'#5a3422');thong(-11.5,11.5,6.4,4,'#7c827e');thong(12.0,12.5,6.6,7,'#4f7a44')
    coday(hf,1.0,15,2,13,3800,.2);r2=R(8);blades([(x,y,Hh(hf,x,y)) for x,y in((r2.uniform(-15,1),r2.uniform(2,13)) for _ in range(2600))],.2,XL,.4,.025,5);day(30,-50,'#fff0d8',2.5,.5,.4,'#e6e2d6',217,'#fff6e6');light('AREA',(-6,1,9),(-5,14,2),420,'#e6ecf4',7);light('AREA',(7,1,8),(6,12,2),420,'#ffe6bc',5);cam((0,-4.6,3.5),(0,13,3.5),26)
def matna(loc,rot,s,c='#f4ead6',cuoi=True):
    """Mặt nạ trắng cười đều nhau, mặt về +y."""
    M=mat('matna'+c,c,.35,0,Coat_Weight=.5);K=MUC();D=mat('sonm','#b5322a',.5);os=[_s(.2,(0,0,0),M,(.86,.34,1.16)),_s(.03,(0,.075,-.01),M,(.8,.8,1.8))]+[tube([(q*.035,.066,.035),(q*.075,.062,.055 if cuoi else .03),(q*.12,.04,.035)],.010,K) for q in(-1,1)]+[tube([(q*.03,.066,.10),(q*.08,.058,.115),(q*.125,.036,.10)],.008,K) for q in(-1,1)]+[tube([(-.075,.05,-.085),(0,.066,-.12 if cuoi else -.09),(.075,.05,-.085)],.013,D)]+[_s(.026,(q*.105,.052,-.045),mat('mahong','#e88a7a',.7),(1,.4,1)) for q in(-1,1)];return grp(loc,rot,s,os)
def idea_lizhi():
    """Giữa là đứa trẻ cười; sách ngồi lên ghế chủ nhà; chung quanh người đeo mặt nạ chào người đeo mặt nạ."""
    F=stone('san','#7a6a62','#584a46',.5,.4,.3,.03);box(60,44,.3,F,(0,18,-.15),bev=0);P=mat('cot'+RED,'#8f2f22',.5);W=mat('vachc3','#c9b48a',.95);box(40,.3,9,W,(0,21,4.5),bev=0);[obj('c',lathe('c',[(.34,0),(.3,.3),(.28,8)],P,26),(x,19.6,0)) for x in(-11.5,-5.2,5.2,11.5)];box(40,.5,.7,P,(0,19.6,7.2))
    # đứa trẻ
    obj('th',lathe('th',[(.01,.03),(1.7,.03),(1.75,0)],mat('thamk','#a83a2a',.95),60),(0,10.6,0));e=nho((0,10.6,.03),rad(184),1.25,'#f0b040','#c9402a',beard=False,hat='toc',sit=True,arm=(.34,.34,1.25));G=emis('tam','#ffd878',5);_s(.10,(0,10.15,1.18),G);light('POINT',(0,9.6,1.6),(0,0,0),180,'#ffd088',.4);light('SPOT',(0,7,9),(0,10.6,.8),900,'#ffe8b8',.3);[_s(.14,(1.0,10.1,.16),mat('bongdo','#3f8fa0',.4)),grp((-1.0,10.2,.03),.4,1,[tube([(0,0,0),(0,0,.5)],.02,mat('tre','#b98a4a',.6))]+[obj('q',mesh('q',[(0,0,.5),(.24*math.cos(a),-.03,.5+.24*math.sin(a)),(.24*math.cos(a+.9),.05,.5+.24*math.sin(a+.9))],[(0,1,2)],mat('chongch%d'%i,c,.7))) for i,(a,c) in enumerate(((0,'#d8402a'),(1.57,'#3f8fa0'),(3.14,'#e8b03a'),(4.71,'#5f9a4a')))])]
    # sách ngồi ghế chủ nhà
    T=mat('goxe3','#4a2014',.35);B=mat('bialam','#2f4f6e',.8);box(3.0,2.2,.4,stone('nen','#b9b2a0','#8a8474',.8,.9,.3,.03),(0,17.0,.2),bev=.05);box(2.0,1.4,.16,T,(0,17.0,1.2));[box(.14,.14,1.0,T,(q*.88,16.4+d,.75)) for q in(-1,1) for d in(0,1.15)];box(2.0,.14,2.3,T,(0,17.65,2.4));[box(.12,1.2,.12,T,(q*.94,17,1.95)) for q in(-1,1)];sachhan((0,16.95,1.28),0,2.9,5);grp((0,16.8,2.85),0,1,[box(1.25,.9,1.5,mat('bialam','#2f4f6e',.8),(0,0,.75),bev=.02),box(.42,.03,1.15,mat('giays','#f2ead6',.9),(.30,-.47,.78),bev=0)]);chu('道理',(.30,16.30,3.62),.36,MUC())
    # người đeo mặt nạ
    for i,(x,y,tx,c,h) in enumerate(((-8.3,12.2,-1,'#4f5a70','cao'),(-5.7,12.2,1,'#7a4a5a','cao'),(5.7,12.2,-1,'#4f6a5a','cao'),(8.3,12.2,1,'#8a5a3a','cao'),(-6.9,15.6,-1,'#8a7a5c','tu'),(-4.4,15.6,1,'#5a4a6a','tu'),(4.4,15.6,-1,'#6a4a3a','tu'),(6.9,15.6,1,'#4f6f7a','tu'))):
        a=rad(-90) if tx<0 else rad(90);a=a+ (rad(-22) if tx>0 else rad(22))*-1;e=nho((x,y,0),a,1.5,c,'#1f1a18',beard=False,hat=h,arm=(.06,.46,1.3));dx,dy=-math.sin(a),math.cos(a);matna((x+.20*dx,y+.20*dy,2.60),a,1.72)
    [matna((x,19.35,z),rad(180),2.6,c,q) for x,z,c,q in((-8.3,4.6,'#f4ead6',True),(8.3,4.6,'#f4ead6',True))]
    light('AREA',(-8,1,10),(-3,13,1),1050,'#e0d8e8',7);light('AREA',(8,2,10),(4,14,1),700,'#f4dcc0',7);light('AREA',(0,10,8),(0,17,2),300,'#ffe8c8',3);flat('#4a4450',.42);cam((0,-4.4,4.0),(0,13,2.9),26)
def idea_huangzongxi():
    """Trái: vua ngày xưa vác nước cho dân ăn cơm. Phải: vua ngày nay ngồi trên rương, dân khiêng cả ngai lẫn rương."""
    hf=ground('#8f9660','#6a7346',.2,120,9);W=mat('goban','#7a4a2c',.5)
    # trái
    table(-7.3,12.6,0,3.8,1.6,.85,'#8a5a34');A=mat('baton','#f0e8d8',.3);[_s(.17,(-8.7+.7*(i%5),12.3+.6*(i//5),.93),A,(1,1,.6)) for i in range(10)]
    for i,(x,y,k,c) in enumerate(((-9.0,13.9,'m','#9a7a4a'),(-7.5,14.0,'n','#a8524a'),(-6.0,13.9,'m','#4f6a7a'),(-9.9,12.5,'t','#c9a03a'),(-8.7,11.2,'m','#7a8a5a'),(-7.0,11.1,'n','#4f7f7a'))): a=math.atan2(-(-7.3-x),12.6-y);(nu if k=='n' else nho)((x,y,0),a,.85 if k=='t' else 1.3,c,'#e9dcc0',sit=True,**({} if k=='n' else dict(beard=k=='m' and i%2==0,hat='toc')))
    e=nho((-3.5,10.8,0),rad(62),1.6,'#d9a83a','#8a2f1f',hat='cao',arm=(.16,.28,1.55));tube([(-3.5-1.35*math.cos(rad(62)),10.8-1.35*math.sin(rad(62)),2.55),(-3.5,10.8,2.62),(-3.5+1.35*math.cos(rad(62)),10.8+1.35*math.sin(rad(62)),2.55)],.05,W);[(tube([(-3.5+q*1.3*math.cos(rad(62)),10.8+q*1.3*math.sin(rad(62)),2.55),(-3.5+q*1.3*math.cos(rad(62)),10.8+q*1.3*math.sin(rad(62)),1.0)],.015,mat('day','#c9b48c',.9)),obj('x',lathe('x',[(.01,.03),(.28,.05),(.36,.6),(.33,.6),(.26,.5),(.01,.48)],W,24),(-3.5+q*1.3*math.cos(rad(62)),10.8+q*1.3*math.sin(rad(62)),.45))) for q in(-1,1)]
    leu(-9.5,20,0,1.35,.3,'#a8915a');leu(-4.6,22,0,1.25,.8,'#a8915a');L=mat('lua2','#d8b64a',.8);r=R(5);blades([(r.uniform(-14,-2.5),r.uniform(16,19),0) for _ in range(2200)],.85,L,.35,.03,3)
    # phải
    X,Y=5.8,13.0;G=mat('vangn','#e0a63a',.25,1);K=mat('ruong','#6a2a1c',.45);box(3.6,2.2,1.5,K,(X,Y,2.15),bev=.05);[box(3.7,2.3,.12,G,(X,Y,2.15+d),bev=.02) for d in(-.68,.62)];[box(.14,2.3,1.5,G,(X+d,Y,2.15),bev=.02) for d in(-1.2,1.2)];box(.5,.1,.6,G,(X,Y-1.15,2.3));_s(.09,(X,Y-1.22,2.25),MUC(),(1,.5,1.6));[tube([(X-4.2,Y+q,1.45),(X+4.2,Y+q,1.45)],.1,W) for q in(-1.0,1.0)]
    box(2.2,1.5,.5,mat('sonden','#1a1210',.3),(X,Y+.1,3.15));box(2.3,.16,2.5,mat('binh','#7a1f18',.4),(X,Y+.75,4.4));[ring(X,Y+.64,4.6,q,.03,G,rad(90)) for q in(.5,.8)];nho((X,Y+.05,3.35),rad(180),1.6,'#e0b03a',RED,hat='cao',sit=True,arm=(.34,.35,1.05));[tube([(X+q*1.15,Y+.75,5.6),(X+q*1.35,Y+.6,6.1)],.06,G) for q in(-1,1)]
    for x in(-3.6,-2.5,2.5,3.6):
        for q in(-1,1): nho((X+x,Y+q*1.05,0),rad(-90),1.05,('#9a8a6c','#7a7a6a','#8a7a5c','#a0906c')[int(x*2)%4],'#4a3a2c',beard=q>0,hat='toc',arm=(.24,.1,1.42))
    for x,y,a in((1.4,9.8,-30),(10.3,9.8,40)): nho((x,y,0),rad(a),1.3,'#8a8272','#4a3a2c','#8a8378',hat='toc',sit=True)
    S=mat('rao2','#5a4a3c',.9);hall(12,30,0,14,5,4.2,rad(-8),wall='#a8322a');wall(6,36,0,40,5);blades([(r.uniform(2,14),r.uniform(16,19),0) for _ in range(500)],.35,mat('kho','#8a7a4a',1),.8,.03,4)
    nho((0,8.6,0),0,1.5,'#8f9a94','#2a2f38','#d8d0c4',arm=(.1,.4,1.1));tree(-13.5,17,0,6.5,3,'#7f9a4a',5,.15,4,dens=2200);tree(14.5,18,0,6,2.6,'#6a6a48',5,.13,8,dens=500);xa_nui('#a0aca4');coday(hf,-15,0,2,15,4200,.2);day(25,-54,'#ffe0b0',4.5,.45,.3,'#e6e0ca',213,'#fff0d8');light('AREA',(3,1,10),(4,13,3),600,'#ffe8c8',6);cam((0,-4.7,3.9),(0,13,3.0),26)
def idea_daizhen():
    """Tảng ngọc bổ đôi có vân sáng; dao đi theo thớ; chỉ gọi là lý khi mọi người cùng thấy phải."""
    F=stone('san','#8a8478','#625e56',.5,.5,.3,.03);box(60,44,.3,F,(0,18,-.15),bev=0);S=stone('vongoc','#8f8a78','#5f5c50',.8,1,.8,.12);X,Y=0,13.0;obj('v',lathe('v',sphere(2.55,40),S,70,lambda t,z:1+.05*math.sin(3*t+z)+.04*math.sin(5*t-z*2)+.03*math.sin(8*t)),(X,Y+1.05,2.3),(0,0,0),(1.25,.42,.92))
    J=mat('matngoc','#7fc4a0',.12,0,Coat_Weight=.7,Emission_Color=hexc('#5fc090'),Emission_Strength=.14);sh=lambda a:1+.045*math.sin(3*a+.5)+.03*math.sin(5*a);n=90;ve=lambda k:[(X+2.85*1.0*k*math.cos(a)*sh(a),Y-.28,2.3+2.08*k*math.sin(a)*sh(a)) for a in np.linspace(0,2*math.pi,n+1)];V=ve(1.0)[:-1];obj('m',mesh('m',V,[tuple(range(n))],J));V2=[(a,b+.9,c) for a,b,c in V];obj('vien',mesh('vien',V+V2,[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],S));G=emis('van','#eafff0',1.5)
    for k in range(9): kk=.13+.095*k;tube([(X+.5*(1-kk)+2.85*kk*math.cos(a)*(1+.09*math.sin(4*a+k*.35)+.05*math.sin(7*a-k*.5)),Y-.31,2.3+.2*(1-kk)+2.08*kk*math.sin(a)*(1+.09*math.sin(4*a+k*.35)+.05*math.sin(7*a-k*.5))) for a in np.linspace(0,2*math.pi,100)],.017+.006*(k%3==0),G)
    nho((1.5,10.4,0),rad(18),1.6,'#3f4f6a','#1f2430','#2a1f1a',arm=(.22,.66,1.55));ring(1.05,11.7,2.55,.34,.035,mat('dongco','#b98a3a',.28,1),rad(85));obj('kl',lathe('kl',[(.01,0),(.33,0)],mat('kinh','#dfeef2',.02,0,Transmission_Weight=.9),40),(1.05,11.7,2.55),(rad(85),0,0))
    # người mổ bò
    ox((-8.2,13.4,0),rad(-82),1.35);r=R(3);V3=emis('tho','#ffd070',1.6);[tube([(-9.6+2.7*t,12.62-.06*math.sin(3*t),1.3+.55*math.sin(2.2*t+.5*k)+.16*k) for t in np.linspace(0,1,20)],.022,V3) for k in range(4)];nho((-5.9,11.4,0),rad(58),1.5,'#a8643a','#3a2a20',hat='toc',arm=(-.05+.25,.66,1.25));grp((-6.75,11.9,1.9),rad(58),1.2,[box(.05,.62,.20,mat('thep','#c8ccd0',.25,1),(0,.3,0),bev=.01),tube([(0,0,0),(0,-.22,0)],.03,W_:=mat('goban','#7a4a2c',.5))])
    # mọi người cùng gật đầu quanh một ngọn đèn; một người nhắm mắt chỉ trời
    den_(7.6,12.6,.9,2.0,260);box(.9,.9,.9,stone('nen','#b9b2a0','#8a8474',.8,.9,.3,.03),(7.6,12.6,.45),bev=.05)
    for i,(a,k,c) in enumerate(((20,'m','#7a8a5a'),(75,'n','#a8524a'),(130,'m','#8a7a5c'),(180,'n','#4f7f7a'),(232,'t','#c9a03a'),(310,'m','#4f5a70'))): x,y=7.6+1.95*math.cos(rad(a)),12.6+1.7*math.sin(rad(a));t=math.atan2(-(7.6-x),12.6-y);(nu if k=='n' else nho)((x,y,0),t,.95 if k=='t' else 1.4,c,'#e9dcc0',arm=(.2,.48,1.15),**({} if k=='n' else dict(beard=k=='m',hat=('toc' if k=='t' else 'tu'))))
    nho((-3.2,8.9,0),rad(20),1.45,'#5a4a5a',RED,'#d8d0c4',hat='cao',arm=(.34,.15,2.0))
    starry('#2c3a50','#7a7a74',.7,60,lo=30);light('AREA',(-7,0,11),(-3,13,1),2300,'#f0e4d4',7);light('AREA',(7,2,10),(4,13,1),620,'#e0e8f4',7);light('AREA',(0,7,7),(0,13,2.3),300,'#eafff0',3);cam((0,-4.6,3.9),(0,13,2.5),28)
if __name__=='__main__':
    for a in sys.argv[4:]:
        reset();random.seed(7);np.random.seed(7);t=time.time();globals()[a.replace('-','_')]();render(f'{HERE}/out/{a}.png',int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),{'wangyangming':1.0,'idea-zhuxi':.95,'huangzongxi':.9,'idea-zhangzai':.8,'idea-lizhi':.75,'idea-daizhen':.75,'zhangzai':.6,'daizhen':.65}.get(a,.62),look='AgX - Punchy',bounces=8);print('DONE',a,round(time.time()-t),flush=True)
