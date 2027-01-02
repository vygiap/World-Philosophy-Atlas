"""Cảnh tư tưởng Phục hưng. python ideas_renaissance.py RỘNG CAO SỐ_MẪU tên ..."""
from cast import *
import cast
globals().update({k:v for k,v in vars(cast).items() if not k.startswith('__')})
def cut(pts,c,loc,rot=0,s=1,th=.1,m=None):
    cu=bpy.data.curves.new('f','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=th/2;cu.bevel_depth=.012;sp=cu.splines.new('POLY');sp.points.add(len(pts)-1)
    for a,(u,v) in zip(sp.points,pts): a.co=(u,v,0,1)
    sp.use_cyclic_u=True;cu.materials.append(m or mat('p'+c,c,.7));return obj('f',cu,loc,(rad(90),0,rot),s)
def pico():
    F=marble('san','#c99c62','#8f6436',.5,.45);box(90,90,.3,F,(0,35,-.15),bev=0);T=stone('dg','#b5573a','#8f4029',.5,.7,.3,.03)
    for q in(2.0,4.6,7.4): obj('v',lathe('v',[(q,.012),(q+.22,.012)],T,120),(1,11.5,0))
    for i in range(16): a=i/16*6.283;box(.1,5.2,.02,T,(1+4.7*math.cos(a),11.5+4.7*math.sin(a),.01),(0,0,a-math.pi/2),bev=0)
    M=marble('be','#e6d2ae','#a88e68',.7,.4);B=mat('dong','#b9793a',.3,.85)
    def ped(x,y,h=1.15): box(1.35,1.35,.16,M,(x,y,.08),bev=.02);box(1.05,1.05,h-.3,M,(x,y,.08+h/2),bev=.02);box(1.3,1.3,.14,M,(x,y,h),bev=.02);return h+.07
    P=[(-4.6,9.0),(-3.0,13.2),(1.0,15.2),(5.0,13.2),(6.6,9.0)]
    z=ped(*P[0]);tree(P[0][0],P[0][1],z,2.3,.7,'#6f8f45',5,.09,3,dens=900);obj('ch',lathe('ch',[(.01,.3),(.3,.3),(.24,0),(.01,0)],mat('chau','#a8502f',.7),28),(P[0][0],P[0][1],z))
    z=ped(*P[1]);cut([(-1.0,0),(-.5,.42),(.2,.45),(.75,.12),(1.2,.45),(1.1,0),(1.2,-.45),(.75,-.12),(.2,-.42),(-.5,-.38)],'#4f8fa8',(P[1][0],P[1][1],z+.75),0,.95,.28);tube([(P[1][0],P[1][1],z),(P[1][0],P[1][1],z+.45)],.04,B);obj('mt',lathe('mt',sphere(.07,8),mat('den','#101010',.3),10),(P[1][0]-.6,P[1][1]-.17,z+.85))
    z=ped(*P[3]);toy('#8a4f2c',(P[3][0],P[3][1],z),.95,rad(180),.24)
    z=ped(*P[4]);x,y=P[4];robe((x,y,z),rad(200),1.0,'#f6efdf','#e0b04a','#c98f3c',False,'toc',arm=(.35,.4,1.5));w=mat('canh','#fbf4e2',.8)
    for s_ in(-1,1): cut([(0,0),(s_*.5,.75),(s_*1.15,1.1),(s_*1.2,.55),(s_*1.0,.1),(s_*.8,-.3),(s_*.4,-.5)],'#fbf4e2',(x+s_*.12,y+.25,z+1.15),0,1,.07,w)
    ring(x,y,z+2.15,.24,.022,emis('hq','#ffd98a',4))
    z=ped(*P[2]);light('SPOT',(P[2][0],P[2][1]-4,10),(P[2][0],P[2][1],1),1300,'#fff0cc',.4,spot_size=rad(20),spot_blend=.5)
    robe((.95,10.4,0),rad(168),1.25,'#a8242c','#2f4f7c','#b98a4a',False,'toc',arm=(.4,.35,1.2))
    sd=[mat('h%d'%i,c,.5) for i,c in enumerate(('#6f8f45','#4f8fa8','#8a4f2c','#f0d9a0'))]
    for i,m in enumerate(sd):
        a=-.55+i*.37;x0,y0=.95+2.0*math.sin(a),10.4-2.0*math.cos(a);obj('hat',lathe('hat',sphere(.15,14,1.5),m,20),(x0,y0,.24))
    for i in range(17):
        a=math.pi*(.02+i/16*.96);x0,y0=1+15*math.cos(a),15+13*math.sin(a);obj('c',lathe('c',[(.42,0),(.36,6.2),(.55,6.6)],M,24),(x0,y0,0))
    pt=[(1+15*math.cos(a),15+13*math.sin(a),6.9) for a in np.linspace(.06,math.pi-.06,60)];tube(pt,.45,M)
    day(24,-52,'#ffd69a',4.0,.5,.24,'#d9cdb8',420);cam((-.2,-4.9,4.7),(.95,11.5,1.75),26)
def erasmus():
    F=stone('san','#8a6a48','#654a30',.5,.7,.3,.03);box(60,60,.3,F,(0,20,-.15),bev=0);wd=mat('go','#7a4a28',.55);w2=mat('go2','#5f3820',.6)
    box(60,.4,13,stone('tuong','#d8b57c','#b9935c',.3,.95,.3,.03),(0,17,6.5),bev=0)
    for x in(-7.5,1.2,9.9):
        box(3.0,.2,6.4,mat('kh','#8f6a42',.8),(x,16.75,6.2),bev=.02);box(2.7,.2,6.0,emis('ks','#ffe9c0',1.5),(x,16.68,6.2),bev=0)
        for k in range(1,4): box(.06,.1,6.0,w2,(x-1.35+k*.675,16.55,6.2),bev=0)
        for k in range(1,6): box(2.7,.1,.06,w2,(x,16.55,3.2+k),bev=0)
    X,Y=1.2,11.2
    obj('buc',lathe('buc',smoothprof([(.3,0),(.35,1.0),(1.2,2.1),(1.25,2.2)],6),wd,8,smooth=False),(X,Y,0));obj('buc2',lathe('b2',[(1.15,2.15),(1.3,2.2),(1.3,3.15),(1.4,3.2),(1.4,3.32),(1.15,3.32),(1.15,2.2)],wd,8,smooth=False),(X,Y,0))
    for i in range(7): box(.9,.5,.3*(i+1),w2,(X+3.9-i*.42,Y+1.0,.15*(i+1)),bev=.01)
    robe((X,Y,2.15),rad(178),1.3,'#d23a2c','#f0c23a','#c98a3c',False,'he',arm=(.55,.25,1.95));tube([(X-.72,Y-.34,3.5),(X-.95,Y-.5,4.5)],.035,mat('gay','#f0c23a',.5));obj('dd',lathe('dd',sphere(.16,14),mat('mt','#f6d9b0',.6),20),(X-.97,Y-.51,4.6))
    for q in(-1,1): tube([(X-.97,Y-.51,4.7),(X-.97+q*.2,Y-.51,4.95),(X-.97+q*.32,Y-.51,4.75)],.05,mat('mh','#3f8f5a',.7))
    L=[(-4.9,10.2,-120,'#8c1f2c','#f0e6d0','mitre'),(-3.4,8.6,-140,'#2a2724','#f4ecdc','be'),(-3.6,12.3,-105,'#3f4f7c','#e0b04a',None),(-1.7,7.4,-165,'#6a3560','#e0b04a','be'),(4.3,7.5,160,'#2f5a4a','#e0b04a','mu'),(5.9,8.8,135,'#8c1f2c','#f2ead8','mu'),(7.2,10.6,115,'#2a2724','#c9b184','be')]
    for i,(x,y,q,c,d,h) in enumerate(L):
        robe((x,y,0),rad(q+180),1.15,c,d,('#8d8378','#3a2a20','#b9b0a4')[i%3],i%2==0,h)
    crown((-3.6,12.3,2.12),.26);tb=table(-2.4,10.2,0,1.3,.9,1.05,'#7a4a28');book(-2.4,10.2,1.1,.8,'#3f4f7c')
    em=mat('tai','#9a8f86',.8)
    for i,(x,y,*_) in enumerate(L):
        if i in(1,4,5):
            for q in(-1,1): obj('t',lathe('t',sphere(.07,10,3.2),em,14),(x+q*.13,y,2.45),(0,rad(q*14),0))
    light('AREA',(-5,0,10),(0,11,2),1500,'#ffe0b4',5);light('SPOT',(X-2,1,10),(X,Y,3.4),1700,'#fff0d0',.4,spot_size=rad(24),spot_blend=.6);light('AREA',(8,2,6),(4,10,1),260,'#ffc98a',4);flat('#8a7a68',.5);cam((.1,-5.2,4.0),(.95,11,2.75),26)
def machiavelli():
    G=stone('dat','#7a6650','#57483a',.6,1,.5,.06);box(120,120,.3,G,(0,45,-.16),bev=0)
    a_,b_=stone('o1','#e6d4ac','#cdb98e',.8,.6,.25,.02),stone('o2','#6a3a2c','#4f2a20',.8,.6,.25,.02)
    for i in range(8):
        for j in range(8): box(1.3,1.3,.24,a_ if (i+j)%2 else b_,(-3.55+i*1.3,6.2+j*1.3,.1),bev=.015)
    sq=lambda i,j:(-3.55+i*1.3,6.2+j*1.3)
    def tower(x,y,h,c): m=stone('th'+c,c,c,.8,.9,.35,.04);obj('t',lathe('t',[(.46,0),(.40,h)],m,24),(x,y,.2));obj('t',lathe('t',[(.40,h),(.54,h+.1),(.54,h+.45)],m,24),(x,y,.2));[box(.18,.14,.22,m,(x+.47*math.cos(a),y+.47*math.sin(a),h+.72),(0,0,a+1.57)) for a in np.linspace(0,6.283,9)[:-1]]
    tower(*sq(0,0),1.9,'#3d4450');tower(*sq(7,1),2.1,'#3d4450');tower(*sq(1,7),2.2,'#d9c7a0');tower(*sq(6,7),2.2,'#d9c7a0')
    horse(mat('nb','#2b2b30',.35),(*sq(1,1),.2+.66),1.1,rad(12),.2);horse(mat('ntr','#efe2c6',.5),(*sq(5,6),.2+.6),1.0,rad(180),.2)
    for i,j in((2,2),(4,1),(6,2),(0,3)): x,y=sq(i,j);robe((x,y,.22),rad(0),.72,'#3d4450','#5a6270','#2b2b30',hat='mu')
    for i,j in((2,6),(3,7),(1,5),(6,5)): x,y=sq(i,j);robe((x,y,.22),rad(180),.72,'#efe2c6','#d8b45c','#8a6a4a')
    x,y=sq(3,3);robe((x+.6,y,.22),rad(170),1.45,'#9a1f22','#1d1a1c','#1d1715',False,'mu',arm=(.5,.45,1.25))
    mk=mat('matna','#f6efdf',.45);mx,my,mz=x+.6-.68,y-.78,2.08;obj('mn',lathe('mn',sphere(.24,20,1.3),mk,28),(mx,my,mz),(0,0,0),(1,.45,1));[obj('mm',lathe('mm',sphere(.045,8),mat('den','#151010',.5),10),(mx+q*.09,my-.1,mz+.06),(0,0,0),(1.3,.6,.7)) for q in(-1,1)];tube([(mx-.1,my-.1,mz-.1),(mx,my-.13,mz-.15),(mx+.1,my-.1,mz-.1)],.014,mat('den','#151010',.5))
    wl=mat('wt','#fbf3e4',.8);rf=mat('rf','#e2a06a',.8);cl=mat('may','#fff6ec',1,Subsurface_Weight=.3);r=R(4);CX,CY,CZ=1.4,27,8.2
    for _ in range(46): obj('m',lathe('m',sphere(r.uniform(.9,2.0),16,.6),cl,22),(CX+r.gauss(0,3.4),CY+r.gauss(0,1),CZ-1.1+r.uniform(-.5,.3)))
    for i in range(15): x0=CX-4.4+i*.63;h=r.uniform(.9,2.6);box(.6,.9,h,wl,(x0,CY-.3+r.uniform(-.5,.5),CZ+h/2-.4),bev=.01);obj('mm',lathe('mm',[(.52,0),(.01,.7)],rf,4,smooth=False),(x0,CY-.3,CZ+h-.42),(0,0,.785))
    obj('dm',lathe('dm',smoothprof([(1.15,0),(1.1,.6),(.6,1.3),(.01,1.55)],8),rf,40),(CX+.2,CY-.9,CZ+1.9));box(2.0,1.6,2.4,wl,(CX+.2,CY-.9,CZ+.8),bev=.02);obj('hl',lathe('hl',[(.01,0),(5.5,0)],emis('hl','#ffe7bd',.55),80),(CX,CY+4,CZ+1.4),(rad(90),0,0))
    sky(8,-60,.13,1.1,2.5,clouds=(1.4,3.1,0),cover=.36,ctint='#7c7486',cst=.7);sun(22,-50,2.3,'#ffc890',2);light('AREA',(-5,-1,8),(1,9,1),620,'#ffdcb4',4);haze('#8a7c84',110,('haze1','hl'));cam((-.5,-5.0,4.9),(1.0,12,3.3),25)
def copernicus():
    st=mat('ban','#6b3d24',.45);X,Y=.9,11.5
    obj('ban',lathe('ban',[(.01,0),(6.3,0),(6.4,-.12),(6.2,-.4),(.01,-.4)],st,120),(X,Y,0));g=mat('dong','#d9a44a',.22,1)
    R1,R2=2.7,4.7
    for q,w in((1.45,.02),(R1,.035),(R2,.035),(5.9,.03)): ring(X,Y,.05,q,w,g,n=140)
    for i in range(60): a=i/60*6.283;box(.02,.16,.02,g,(X+6.1*math.cos(a),Y+6.1*math.sin(a),.03),(0,0,a-1.57),bev=0)
    obj('mt',lathe('mt',sphere(.75,40),emis('mt','#ffd27a',5),60),(X,Y,1.15));light('POINT',(X,Y,1.15),(0,0,0),1500,'#ffdf9c',.8);tube([(X,Y,0),(X,Y,.5)],.06,g)
    def ball(a,q,rr,c,z=1.15): x,y=X+q*math.cos(a),Y+q*math.sin(a);obj('h',lathe('h',sphere(rr,32),c,44),(x,y,z));tube([(x,y,0),(x,y,z-rr)],.035,g);return x,y,z
    em=mat('tdat','#2f6f9a',.4);p=em.node_tree.nodes['Principled BSDF'];em.node_tree.links.new(ramp(em,noise(em,2.2,8,.6),[(.5,'#2f6f9a'),(.54,'#6f8f4a')]),p.inputs['Base Color']);mm=stone('hoa','#c2502f','#8f3320',2,.8,.3,.04)
    ea=[-2.55,-2.2,-1.85];ma=[-2.18,-2.02,-1.86];gh=mat('mo','#9fc4dc',.3,Alpha=.25);gm=mat('mo2','#e0805a',.3,Alpha=.25);E=[];M=[]
    for i in range(3): E.append(ball(ea[i],R1,.42,em if i==1 else gh));M.append(ball(ma[i],R2,.34,mm if i==1 else gm))
    ball(.5,1.45,.2,stone('kim','#e6c48a','#c9a060',2,.6));ball(2.3,5.9,.55,stone('moc','#d8a878','#a8704a',1.2,.6))
    return_=None
    def far(a,b,t): return tuple(a[k]+(b[k]-a[k])*t for k in range(3))
    dot=emis('ta','#ffb07a',5);S=[]
    # màn sao phía sau: bóng của Hoả tinh chạy thành một nút thắt
    sx=[-3.1,-1.6,-.2,.8,1.2,.7,-.1,-.5,.1,1.5,3.1,4.9];sz=[6.5,6.9,7.15,7.1,6.7,6.25,6.15,6.55,7.0,7.3,7.55,7.9]
    pts=[(X+x*1.7,26,z*1.5-1.6) for x,z in zip(sx,sz)];cu=[]
    for i in range(len(pts)-1):
        p0,p1,p2,p3=[np.array(pts[max(0,min(len(pts)-1,i+k))]) for k in(-1,0,1,2)]
        for t in np.linspace(0,1,10)[:-1]: cu.append(tuple(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3)))
    tube(cu,.075,emis('vt','#ff9a66',2.2))
    for k in(0,2,4,6,8,10,11): obj('d',lathe('d',sphere(.24,14),dot,18),pts[k])
    robe((X+4.9,7.2,-.0),rad(150),1.15,'#8c2a26','#3a1d18','#1f1814',False,'toc',arm=(.45,.3,1.85));F=stone('san','#2f3a55','#232c44',.6,.6,.2,.02);obj('be',lathe('be',[(.01,0),(1.2,0),(1.2,-.2),(.9,-.5),(.01,-3)],F,48),(X+4.9,7.2,0));box(.01,.01,.01,F,(X+4.9,7.2,-.6),bev=.02)
    stars(1400);grad('#3a4f86','#182858','#080e26',.8);light('AREA',(-5,-2,7),(1,10,1),300,'#a9bcf0',5);light('AREA',(-3,3,11),(1,11,0),1500,'#ffe2b8',5);light('AREA',(6,2,5),(5.5,7,1),160,'#ffd9a8',2);cam((-.1,-5.2,5.4),(.9,13,2.9),27)
def montaigne():
    sea(None,3000,-.5,.3,.3,'#1a5a6a');D=stone('dat','#8a6a46','#5e4630',.6,1,.6,.08)
    def isle(x,y,w,g,sd): obj('dao',lathe('dao',smoothprof([(.01,-1.3),(1.8,-1.1),(3.3,-.3),(3.6,.1)],6),D,80,lambda t,z:1+.07*math.sin(4*t+sd)),(x,y,0),(0,0,0),(w,.85,1));obj('co',lathe('co',[(.01,.24),(2.6,.2),(3.57,.09)],g,80,lambda t,z:1+.07*math.sin(4*t+sd)),(x,y,0),(0,0,0),(w,.85,1))
    isle(-5.2,13,1.15,stone('co','#8fa04a','#6c7d3a',.8,1,.5,.06),1);isle(7.0,13,1.15,stone('lat','#b9a98c','#94856a',.8,.9,.4,.05),3);isle(.95,7.9,.55,stone('co2','#9aa860','#76864a',.8,1,.5,.06),2)
    th=mat('tranh','#c9a25a',.95)
    for x,y,s_ in((-7.2,13.8,1.0),(-4.6,14.9,1.15),(-2.9,13.6,.8)): obj('l',lathe('l',smoothprof([(1.25*s_,0),(1.2*s_,.7*s_),(.7*s_,1.5*s_),(.01,1.85*s_)],8),th,40,lambda t,z:1+.03*math.sin(22*t)),(x,y,.2));box(.5*s_,.2,.8*s_,mat('cua','#3a2618',.9),(x,y-1.22*s_,.2+.4*s_),bev=.02)
    for i,(x,y,q,c) in enumerate(((-5.9,11.5,60,'#a8502f'),(-4.3,11.3,-50,'#d9a441'),(-5.1,12.6,170,'#3f7f6a'))): robe((x,y,.2),rad(q+180 if i==2 else q),.85,c,None,'#1a1210',False,'toc',skin='#9a5f3a')
    wd=mat('cui','#3c2618',.9)
    def fire(x,y,z,s=1):
        for i in range(6): a=i/6*6.28;tube([(x+.4*s*math.cos(a),y+.4*s*math.sin(a),z+.05),(x,y,z+.35*s)],.06*s,wd)
        for i,(c,e,h) in enumerate((('#ff5a14',1.6,1.1),('#ffb03a',2.6,.75))):
            for k in range(3): a=k*2.1+i;obj('lu',lathe('lu',smoothprof([(.01,0),(.2,.18),(.17,.45),(.06,.8),(.005,1.0)],6),emis('lu%d'%i,c,e),16),(x+.11*s*math.cos(a),y+.11*s*math.sin(a),z+.05),(0,rad(6*(k-1)),0),(s,s,h*s))
        light('POINT',(x,y-.3,z+.8),(0,0,0),130,'#ff9440',.3)
    fire(-5.1,11.6,.2,.8)
    wl=['#e9dcc4','#d9c6a4','#e2cfb0']
    for i,(x,y,w,h) in enumerate(((4.6,14.9,1.4,2.3),(6.2,15.3,1.5,2.9),(9.5,14.9,1.5,2.5))): house(x,y,.15,w,1.3,h,wl[i],'#5a6478')
    box(1.3,1.3,3.9,mat('tg','#d9c6a4',.95),(7.9,15.4,2.1),bev=.02);obj('ch',lathe('ch',[(1.0,0),(.01,2.5)],mat('mg','#4a5468',.8),4,smooth=False),(7.9,15.4,4.05),(0,0,.785))
    tube([(7.0,12.4,.2),(7.0,12.4,2.7)],.08,wd);fire(7.0,12.35,.2,1.05)
    for x,y,q,c,d,h in((5.4,11.7,-65,'#2a2724','#f4ecdc','cao'),(8.6,11.7,65,'#6a2f3a','#f4ecdc','cao'),(6.2,11.0,-25,'#3f4f7c','#e9dfc8','be'),(7.9,10.9,25,'#2f5a4a','#e9dfc8','cao')): robe((x,y,.15),rad(q),.88,c,d,'#3a2a20',hat=h)
    robe((.95,7.9,.2),rad(172),1.3,'#26221f','#f4ecdc','#5a4230',arm=(.5,.45,1.35));g=mat('vg','#d9a44a',.25,1);mx,my,mz=.95-.95,7.35,1.75
    ring(0,0,0,.52,.06,g).matrix_world=Matrix.Translation((mx,my,mz))@Matrix.Rotation(rad(90),4,'X');obj('kg',lathe('kg',[(.01,0),(.5,0)],mat('guong','#e4eef2',.02,1),60),(mx,my,mz),(rad(90),0,rad(-14)));tube([(mx,my,mz-.52),(mx+.1,my,mz-1.0)],.04,g)
    for x,y,h in((-8.3,12.3,2.6),(-2.2,12.5,2.9)): 
        tube([(x,y,.1),(x+.25,y,h*.6),(x+.1,y,h)],.09,mat('dua','#8a6a48',.9));lf=mat('ladua','#5f8a3c',.8)
        for k in range(8): a=k/8*6.283;tube([(x+.1,y,h),(x+.1+.55*math.cos(a),y+.55*math.sin(a),h+.22),(x+.1+1.1*math.cos(a),y+1.1*math.sin(a),h-.25)],.07,lf)
    day(18,-52,'#ffd09a',4.4,.49,.27,'#d8c8c0',330,'#ffd8b4',('lu0','lu1'));cam((.3,-5.2,4.9),(.9,11.5,1.75),27)
if __name__=='__main__': go(sys.argv[4:],globals(),{'copernicus':.3})
