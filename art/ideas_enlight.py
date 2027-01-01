"""Cảnh tư tưởng Khai sáng. python ideas_enlight.py RỘNG CAO SỐ_MẪU tên ..."""
from ideas_baroque import *
def gent(loc,rot=0,s=1,coat='#3f5f7c',wig='#efe9dc',hat=False):
    """Người mặc áo choàng ngắn thế kỷ 18, tóc giả."""
    e=person(loc,rot,s,coat,False,False);h=mat('tg'+wig,wig,.9)
    o=[obj('w',lathe('w',sphere(.14,16,1.1),h,24),(0,-.035,1.775)),tube([(0,-.14,1.72),(0,-.2,1.52),(0,-.19,1.36)],.05,h)]+[obj('w',lathe('w',sphere(.055,10,1.1),h,14),(q*.125,.0,1.70)) for q in(-1,1)]
    if hat: o.append(obj('mu',lathe('mu',[(.01,.12),(.12,.1),(.27,.08),(.25,.03),(.01,0)],mat('mu3','#1d1a1c',.8),3,smooth=False),(0,-.01,1.86),(0,0,rad(-30))))
    for q in o: q.parent=e
    return e
def lady(loc,rot=0,s=1,c='#c9788a',hair='#6a4528',arm=None,sit=False): return robe(loc,rot,s,c,None,hair,False,'tu',arm,sit)
def voltaire():
    G=stone('dat','#b89f80','#8a745a',.5,.95,.6,.08);hf=lambda x,y:.35*(fbm(x/5,y/5,5)-.5)*np.clip((y-10)/4,0,1)-np.clip((y-34)/3,0,1)*3;grid('dat',-45,45,-5,44,220,180,hf,G);W=water('bien','#2f6f86',.1,.5,.4);box(300,200,.2,W,(0,134,-1.0),bev=0);r=R(5)
    S=stone('dt','#d9c8aa','#a8916f',.6,.95,.5,.06);rf=mat('ng','#a8502f',.9)
    def arch(x,y,h,broken=0,rot=0):
        e=obj('ar',None,(x,y,0),(0,0,rot));o=[]
        for q in(-1,1): o+=[box(.95,1.1,h*(1 if q<0 or not broken else .62),S,(q*1.7,0,h*(1 if q<0 or not broken else .62)/2),bev=.04)]
        n=14
        for i in range(n):
            a=math.pi-(i+.5)/n*math.pi
            if broken and i>7: break
            o.append(box(.9,1.1,.46,S,(1.7*math.cos(a),0,h+1.7*math.sin(a)),(0,math.pi/2-a+math.pi/2,0),bev=.03))
        for q in o: q.parent=e
    for x,y,h,b,t in((-7.6,17,4.2,1,8),(-3.2,18.5,4.8,0,0),(1.3,19.2,4.8,1,-4),(9.6,18,4.0,1,-14)): arch(x,y,h,b,rad(t))
    box(3.2,3.2,8.0,S,(5.8,21.5,3.6),(0,rad(9),rad(6)),bev=.05);box(3.5,3.5,.4,S,(6.3,21.5,7.0),(0,rad(9),rad(6)))
    for i in range(130):
        x,y=r.uniform(-12,13),r.uniform(13,23);q=r.uniform(.15,.7)
        if abs(x-.4)<4.6 and y<14.5: continue
        box(q*1.3,q,q*.8,S if r.random()<.8 else rf,(x,y,q*.25+r.uniform(0,.3)),(r.uniform(-.5,.5),r.uniform(-.5,.5),r.uniform(0,3)),bev=.03)
    for x,y,t in((-9.3,12.8,70),(9.2,12.6,-50)): obj('c',lathe('c',[(.38,0),(.32,3.6)],S,24),(x,y,.35),(rad(88),0,rad(t)))
    dk=mat('nut','#1b1310',1)
    def crack(P,w):
        V=[];F=[];Q=[]
        for a,b in zip(P,P[1:]):
            for i in range(10): t=i/10;Q.append((a[0]+(b[0]-a[0])*t+r.uniform(-.13,.13),a[1]+(b[1]-a[1])*t))
        for i,(a,b) in enumerate(Q): k=w*(1-i/len(Q))*r.uniform(.6,1.2);V+=[(a-k,b,.2),(a+k,b,.2)]
        for i in range(len(Q)-1): F.append((2*i,2*i+1,2*i+3,2*i+2))
        obj('nu',mesh('nu',V,F,dk))
    wd=mat('go','#7a5232',.85);so=stone('luong','#5a3a26','#3c2618',.8,1,.8,.12);X,Y=.2,9.6
    box(7.4,4.6,.28,so,(X,Y,.1),bev=.05);[box(7.8,.14,.42,wd,(X,Y+q*2.4,.2)) for q in(-1,1)];[box(.14,4.9,.42,wd,(X+q*3.85,Y,.2)) for q in(-1,1)]
    lf=[mat('l%d'%i,c,.7) for i,c in enumerate(('#6f9a3c','#8fb04a','#4f8a4a','#a8c060'))];fl=[mat('h%d'%i,c,.6) for i,c in enumerate(('#d8452f','#f0b53a','#e87a9a','#f6efe0'))]
    for j in range(5):
        for i in range(13):
            x=X-3.4+i*.56;y=Y-1.8+j*.85
            if abs(x-.9)<.75 and 1<j<4: continue
            m=lf[(j+i//5)%4]
            for k in range(6): a=k*1.05+i;tube([(x,y,.2),(x+.1*math.cos(a),y+.1*math.sin(a),.42),(x+.24*math.cos(a),y+.24*math.sin(a),.48+.1*(j%2))],.05,m)
            if (i+j)%3==0: obj('h',lathe('h',sphere(.11,10),fl[(i+j*2)%4],14),(x,y,.66))
    tree(-4.9,8.7,0,2.5,.85,'#7d9a3a',5,.13,3,dens=900);[obj('t',lathe('t',sphere(.09,8),fl[0],10),(-4.9+r.uniform(-.7,.7),8.1+r.uniform(-.1,.2),1.5+r.uniform(0,.8))) for _ in range(9)]
    gent((.9,9.55,.22),rad(150),1.25,'#8c2f2a','#efe9dc');tube([(.25,8.7,.32),(.62,9.2,1.55),(.8,9.5,2.0)],.035,wd);box(.34,.08,.2,mat('sat','#5a5f66',.4,1),(.2,8.62,.33),(rad(20),0,0))
    lady((-2.3,11.0,.22),rad(160),1.1,'#4f6f9a');robe((3.1,10.9,.22),rad(200),1.1,'#d2a04a','#f4ecd8','#3a2a20',False,'be')
    ped=box(1.1,1.1,1.5,S,(6.6,12.2,.75));gent((6.6,12.2,1.5),rad(160),1.1,'#7a5a9a','#efe9dc',True);tube([(6.84,12.15,3.02),(7.12,11.95,3.2),(7.3,11.8,3.62)],.07,mat('ao#7a5a9a','#7a5a9a',.85))
    for i,(x,y,a) in enumerate(((-6.6,12.6,160),(-7.5,13.2,190),(4.9,14.4,150))): robe((x,y,.1),rad(a),1.0,('#6a6a72','#54504e','#5a4a4f')[i],None,'#3a2a20',i==1,'nun' if i!=1 else None)
    sky(14,-48,.28,1,1.5,clouds=(2.2,2.4,0),cover=.44,ctint='#f0c8a8',cst=1.0);sun(24,-48,4.2,'#ffcc94',1);haze('#d8b8a0',150,('haze1',));light('SPOT',(-1,2,10),(.3,9.6,.5),900,'#fff0cc',.5,spot_size=rad(40),spot_blend=.7);cam((.1,-4.6,4.3),(.5,12,2.3),27)
def hume():
    C=mat('ni','#1f6a4f',.95);bump(C,noise(C,180,3,.6),.25,.02);wd=mat('gogu','#5a2c1a',.25);g=mat('vg','#d9a44a',.25,1);box(40,24,.4,C,(0,15,-.2),bev=0);box(44,1.6,1.7,wd,(0,27.6,.5),bev=.15);box(44,.5,1.0,C,(0,26.6,.5),bev=.15)
    for x in(-15,-7.5,0,7.5,15): obj('k',lathe('k',[(.01,.02),(.16,.02),(.01,.2)],g,4,smooth=False),(x,27.5,1.36),(0,0,0),(1,1.6,.2))
    iv=mat('nga','#fbf4e2',.1);rd=mat('do','#c0231f',.08)
    def bg(m,x,y,q=1.25): obj('bi',lathe('bi',sphere(q,40),m,64),(x,y,q))
    def ghost(c,x,y,a,q=1.25):
        m=bpy.data.materials.new('mo');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=hexc(c);b.inputs['Roughness'].default_value=.3;b.inputs['Alpha'].default_value=a;bg(m,x,y,q)
    bg(iv,-2.0,11.2);bg(rd,1.6,12.0);[ghost('#fff6e0',-2.0-1.9*(i+1),11.2-.42*(i+1),.32-.07*i) for i in range(3)];[ghost('#ff5a40',1.6+2.1*(i+1),12.0+.47*(i+1),.34-.08*i) for i in range(3)]
    gent((-.25,9.3,0),rad(12),1.05,'#a8402c','#efe9dc');hx_,hy,hz=.25,9.75,1.55;tube([(.02,9.35,1.35),(hx_,hy-.1,hz-.25)],.07,mat('ao#a8402c','#a8402c',.85));ring(0,0,0,.33,.035,g).matrix_world=Matrix.Translation((hx_+.05,hy,hz+.15))@Matrix.Rotation(rad(90),4,'X');tube([(hx_,hy,hz-.17),(hx_-.06,hy-.05,hz-.5)],.035,wd)
    gent((4.4,8.9,0),rad(35),1.0,'#3f5f8c','#d8cdb8');lady((5.3,9.3,0),rad(55),1.0,'#d9a441')
    cue=obj('cue',lathe('cue',[(.09,0),(.24,11)],mat('co','#d8a860',.3),20),(-5.2,8.6,2.0),(rad(-8),rad(-76),rad(4)));obj('dc',lathe('dc',[(.095,-.05),(.095,.4)],mat('xd','#f6efdf',.5),20),(-5.2,8.6,2.0),(rad(-8),rad(-76),rad(4)))
    for x,y,c in((-8.5,20,'#e8b23a'),(9.5,21,'#2f4f8c'),(3.2,22.5,'#6a3f7a'),(-2.9,22,'#e07a2f')): bg(mat('b'+c,c,.1),x,y)
    dt=emis('cham','#ffe2a0',2.2)
    for i in range(7): obj('c',lathe('c',sphere(.045,8),dt,10),(-.62+.2*i,11.55,1.3+.12*math.sin(i/6*math.pi)))
    for x in(-6,2,10): obj('den',lathe('den',smoothprof([(1.9,0),(1.2,.8),(.3,1.3),(.1,1.4)],8),mat('chao','#1f4a3a',.4),40),(x,15,9.6));obj('bd',lathe('bd',sphere(.5,14),emis('bd','#ffe0a0',8),20),(x,15,9.5));light('SPOT',(x,15,9.3),(x,13,0),9000,'#ffe0ac',.6,spot_size=rad(95),spot_blend=.8)
    light('AREA',(-4,-2,8),(0,11,1),1500,'#ffe8c8',4);flat('#6a5248',.5);cam((.1,-4.2,4.6),(.3,12.6,1.75),31)
def rousseau():
    Gm=mat('co','#86a04a',1);hf=lambda x,y:.7*(fbm(x/8+4,y/8,5)-.5)+np.clip((-x-4)/5,0,1)*np.clip((y-9)/8,0,1)*1.6+np.clip((y-26)/10,0,1)*4*fbm(x/8,y/9+2,5);grid('dat',-45,45,-5,50,240,200,hf,Gm);z=dropf(hf);r=R(21)
    for i in range(24): x,y=r.uniform(-14,-5.2),r.uniform(11,22);tree(x,y,z(x,y)-.1,r.uniform(3.2,5),r.uniform(1.0,1.5),r.choice(['#4f7a38','#5f8a40','#6f9a48']),5,.17,i,dens=520)
    x,y=-5.0,9.4;robe((x,y,z(x,y)),rad(150),1.1,'#8a6a44',None,'#3a2618',True,'toc',arm=(.35,.5,1.1),skin='#b47c50');x,y=-3.9,8.8;toy('#9a6a3c',(x,y,z(x,y)-.05),.62,rad(200),.18)
    for i in range(7):
        a=i/7*6.283;x,y=-.9+1.6*math.cos(a),13.6+1.3*math.sin(a);robe((x,y,z(x,y)),a+math.pi/2+ .0,1.0,['#c8553a','#e0a93c','#3f7f8a','#8a5a8a','#5a8a4a','#d88a6a','#f0e2c4'][i],None,'#4a3020',i%2==0,'tu' if i%2 else None)
    x,y=-.9,13.6;flame(x,y,z(x,y),.9,120)
    for x,y,s_ in((-3.1,16.5,1.0),(.2,17.4,1.15)): obj('l',lathe('l',smoothprof([(1.15*s_,0),(1.1*s_,.7*s_),(.7*s_,1.5*s_),(.01,1.9*s_)],8),mat('tranh','#c9a25a',.95),40,lambda t,zz:1+.03*math.sin(22*t)),(x,y,z(x,y)-.1));box(.5*s_,.2,.8*s_,mat('cua','#3a2618',.9),(x,y-1.12*s_,z(x,y)+.35*s_),bev=.02)
    wd=mat('coc','#8a5f3a',.85);w=mat('lua','#e0b84a',.8);FX=[(2.9,8.6),(2.9,15.6),(11.4,15.6),(11.4,8.6)]
    def fence(a,b,skip=None):
        n=int(math.dist(a,b)/.62)
        for i in range(n+1):
            t=i/n;x,y=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t
            if skip and skip[0]<t<skip[1]: continue
            box(.12,.12,1.15,wd,(x,y,z(x,y)+.5),bev=.02);obj('n',lathe('n',[(.085,0),(.01,.2)],wd,4,smooth=False),(x,y,z(x,y)+1.07),(0,0,.785))
        for h in(.4,.85):
            P=[(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t) for t in np.linspace(0,1,12)]
            for p,q in zip(P,P[1:]): tube([(p[0],p[1],z(*p)+h),(q[0],q[1],z(*q)+h)],.045,wd)
    fence(FX[0],FX[1]);fence(FX[1],FX[2]);fence(FX[2],FX[3]);fence((6.0,8.6),FX[3])
    V=[];
    for i in range(700): x,y=r.uniform(3.4,11),r.uniform(10.8,13.6);V.append((x,y))
    for x,y in V: tube([(x,y,z(x,y)),(x+r.uniform(-.05,.05),y,z(x,y)+r.uniform(.5,.72))],.028,w)
    hip(7.4,15.2-.1,z(7.4,15)-.1,4.6,2.2,2.5,mat('tg','#f2e6cc',.95),mat('mg','#5a6478',.8));[box(.5,.08,.8,mat('ks','#39424e',.3),(7.4+q*1.05,13.98,z(7.4,15)+1.35),bev=0) for q in(-1.6,-.7,.7,1.6)];box(.7,.08,1.4,mat('cd','#6a3a24',.7),(7.4,13.98,z(7.4,15)+.7),bev=0)
    x,y=4.3,8.4;gent((x,y,z(x,y)),rad(190),1.25,'#8c2f4a','#efe9dc',True);box(.13,.13,1.35,wd,(x+.95,y-.1,z(x,y)+.6),(0,rad(4),0));tube([(x+.33,y-.05,z(x,y)+1.55),(x+.62,y-.3,z(x,y)+1.95)],.08,mat('ao#8c2f4a','#8c2f4a',.85));box(.3,.22,.22,mat('sat','#4a4f56',.4,1),(x+.8,y-.34,z(x,y)+2.25));tube([(x+.55,y-.32,z(x,y)+1.85),(x+.84,y-.34,z(x,y)+2.25)],.03,wd)
    bd=box(1.25,.08,.6,mat('bang','#f4ead2',.8),(3.1,8.45,z(3,8.4)+1.55),(0,rad(-3),0));cu=bpy.data.curves.new('c','FONT');cu.body='của tôi';cu.size=.34;cu.extrude=.01;cu.align_x='CENTER';cu.align_y='CENTER';cu.materials.append(mat('muc','#3a1a14',.8));obj('c',cu,(3.1,8.39,z(3,8.4)+1.55),(rad(90),0,0));box(.1,.1,1.7,wd,(3.1,8.52,z(3,8.4)+.7))
    ir=mat('xich','#3c4048',.35,1)
    P=[]
    for i,(x,y) in enumerate(((6.9,7.5),(7.9,7.2),(8.9,7.5),(9.9,7.25))): robe((x,y,z(x,y)),rad(-70+180 if 0 else 75),.98,['#7a6a5a','#6a5a5f','#5f6a5f','#73604a'][i],None,'#3a2a20',i%2==0);P.append((x-.15,y-.28,z(x,y)+.95))
    for p,q in zip(P,P[1:]):
        for k in range(8): t=(k+.5)/8;obj('m',lathe('m',[(.055,-.02),(.085,-.02),(.085,.02),(.055,.02)],ir,12),(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,p[2]-.5*math.sin(math.pi*t)),(rad(90*(k%2)),0,rad(0)))
    day(24,-50,'#ffdca4',4.8,.5,.27,'#d8d4bc',260);cam((.9,-5.0,5.1),(1.75,12,1.7),28)
def kant():
    r=R(31);g=mat('vg','#d9a44a',.25,1);Fd=mat('san','#1d2138',.4);X,Y=.2,12
    T=[mat('o%d'%i,c,.35) for i,c in enumerate(('#f4ead2','#c9956a'))]
    for i in range(15):
        for j in range(17): box(.94,.94,.2,T[(i+j)%2],(1.6+i*.97,3.2+j*.97,-.1),bev=.02)
    box(40,60,.2,Fd,(-19,20,-.15),bev=0)
    cs=['#d8452f','#f0b53a','#4f8fc0','#7ab07a','#c87ab0','#f2ead8'];ms=[mat('mv'+c,c,.5) for c in cs]
    for i in range(230):
        x,y,z=r.uniform(-13,-.9),r.uniform(7,19),r.uniform(.2,8.5);s=r.uniform(.12,.42);m=r.choice(ms);k=r.randrange(4);ro=(r.uniform(0,6),r.uniform(0,6),r.uniform(0,6))
        if abs(x+1.9)<1.6 and y<10.5 and z<5: continue
        if k==0: box(s,s,s,m,(x,y,z),ro,.02)
        elif k==1: obj('b',lathe('b',sphere(s*.6,12),m,18),(x,y,z))
        elif k==2: obj('b',lathe('b',[(s*.7,0),(.01,s*1.5)],m,4,smooth=False),(x,y,z),ro)
        else: tube([(x,y,z),(x+r.uniform(-1,1),y+r.uniform(-.5,.5),z+r.uniform(-1,1)),(x+r.uniform(-1.4,1.4),y,z+r.uniform(-1,1))],s*.16,m)
    q=3.1;zc=3.75;e=ring(0,0,0,q,.24,g);e.matrix_world=Matrix.Translation((X,Y,zc))@Matrix.Rotation(rad(58),4,'Z')@Matrix.Rotation(rad(90),4,'X')
    L=bpy.data.materials.new('kinh');L.use_nodes=True;b=L.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=hexc('#a8d8f0');b.inputs['Alpha'].default_value=.2;b.inputs['Roughness'].default_value=.03
    M0=Matrix.Translation((X,Y,zc))@Matrix.Rotation(rad(58),4,'Z')@Matrix.Rotation(rad(90),4,'X');o=obj('k',lathe('k',[(.01,0),(q,0)],L,90));o.matrix_world=M0;wl=emis('luoi','#ffe7ac',1.6)
    for k in range(-5,6):
        a=k*.56;h=math.sqrt(q*q-a*a)
        for P in([(a,-h,0),(a,h,0)],[(-h,a,0),(h,a,0)]): t=tube(P,.022,wl);t.matrix_world=M0
    tube([(X,Y,0),(X,Y,.7)],.2,g);obj('de',lathe('de',[(1.0,0),(.9,.2),(.25,.35)],g,40),(X,Y,0))
    gent((-1.7,8.3,0),rad(-25),1.25,'#6a4a8c','#efe9dc')
    lf='#6d9a3c'
    for i,x in enumerate((4.2,6.9,9.6)):
        for j,y in enumerate((10.5,13.5,16.5)): box(1,1,.6,mat('chau','#b4562c',.8),(x,y,.3));obj('ca',lathe('ca',sphere(.75,20,1.15),mat('la','#6d9a3c',.95),30),(x,y,1.75));tube([(x,y,.5),(x,y,1.2)],.09,mat('than','#5a3b26',.9))
    S=mat('th','#f2e6cc',.9);box(1.7,1.7,6.0,S,(7.6,20,3.0));obj('m',lathe('m',[(1.45,0),(.01,2.2)],mat('mx','#3f6f8c',.7),4,smooth=False),(7.6,20,6.0),(0,0,.785));obj('dh',lathe('dh',[(.01,0),(.68,0),(.68,.06)],mat('mat','#fffaf0',.5),48),(7.6,19.1,4.9),(rad(90),0,0));ring(7.6,19.05,4.9,.7,.06,g,rad(90));tube([(7.6,19.0,4.9),(7.6,19.0,5.4)],.04,mat('den','#1b1512',.4));tube([(7.6,19.0,4.9),(7.98,19.0,4.75)],.05,mat('den','#1b1512',.4))
    for i in range(9): box(.16,.7,1.3,ms[i%5],(2.6+i*.62,8.2,.65 if i>3 else .62),(0,rad([62,48,34,18][i]) if i<4 else 0,0),.02)
    light('SUN',(10,-10,20),(6,12,0),3.2,'#ffe2b0',1);light('AREA',(-8,2,8),(-6,13,3),700,'#9ab0ff',5);light('AREA',(2,0,9),(0,11,3),600,'#ffe8c8',4)
    grad('#8fa4c8','#3f4f86','#1a2048',.55);cam((-.6,-4.6,4.6),(.9,12.5,2.95),27)
def wollstonecraft():
    F=mat('san','#c98f5a',.5);r=R(41)
    for i in range(34): box(.68,40,.2,mat('v%d'%(i%3),('#c48a56','#b87f4c','#cf9762')[i%3],.45),(-11.5+i*.7,16,-.1),bev=.01)
    W=mat('tg','#8fb0a4',.95);box(40,.4,14,W,(0,20,7),bev=0);wt=mat('tr','#f6eedc',.8);box(40,.5,1.0,wt,(0,19.8,.5),bev=.02)
    for x in(1.8,8.6): box(3.2,.3,5.2,wt,(x,19.75,5.6));box(2.7,.3,4.7,emis('ks','#fff0cc',2.2),(x,19.68,5.6),bev=0);[box(.09,.2,4.7,wt,(x+a,19.5,5.6),bev=0) for a in(-.45,.45)];[box(2.7,.2,.09,wt,(x,19.5,5.6+a),bev=0) for a in(-.8,.8)];light('AREA',(x,18.6,5.6),(x-1,9,0),620,'#ffe9c0',3)
    g=mat('vg','#e0a93c',.2,1);X,Y,q=-4.5,11.6,2.15;rs=mat('hong','#e8a0ac',.9)
    obj('de',lathe('de',[(q+.25,0),(q+.25,.3),(q,.4),(.01,.4)],g,60),(X,Y,0));obj('th',lathe('th',[(.01,.43),(q-.1,.43)],rs,50),(X,Y,0))
    n=22
    for i in range(n):
        a=i/n*6.283+.14
        if i in(19,20): continue
        ca,sa=math.cos(a),math.sin(a);tube([(X+q*ca,Y+q*sa,.35),(X+q*ca,Y+q*sa,3.5)]+[(X+q*math.cos(t)*ca,Y+q*math.cos(t)*sa,3.5+1.9*math.sin(t)) for t in np.linspace(.15,1.5,7)],.035,g)
    for zz in(2.1,3.5): tube([(X+q*math.cos(a),Y+q*math.sin(a),zz) for a in np.linspace(-.35,5.15,60)],.05,g)
    ring(X,Y,5.75,.3,.06,g,rad(90));a0=rad(-50);dx,dy=X+q*math.cos(rad(-62)),Y+q*math.sin(rad(-62))
    for k in range(5): tube([(dx+.0+k*.24,dy-.25-k*.16,.42),(dx+k*.24,dy-.25-k*.16,3.1)],.03,g)
    for zz in(.45,2.1,3.1): tube([(dx,dy-.25,zz),(dx+.96,dy-.9,zz)],.04,g)
    lady((X-.1,Y-.1,.45),rad(160),1.3,'#f0a8b8','#a8703c',arm=(.35,.45,1.35));mi=mat('guong','#eef6fa',.03,1);o=obj('g',lathe('g',sphere(.26,20,1.25),mi,30),(X-.62,Y-.75,2.3),(0,0,0),(1,.18,1));ring(X-.62,Y-.75,2.3,.3,.035,g,rad(90));tube([(X-.62,Y-.75,1.98),(X-.55,Y-.7,1.6)],.035,g)
    for i in range(9): a=rad(180+i*20);obj('no',lathe('no',sphere(.13,10),mat('no%d'%(i%2),('#d8455a','#f6eedc')[i%2],.7),14),(X+(q-.45)*math.cos(a),Y+(q-.45)*math.sin(a),.6))
    bb=box(5.0,.2,2.3,mat('bang','#26463a',.9),(5.1,16.6,3.1));[box(5.3,.24,.16,mat('go','#7a4a28',.7),(5.1,16.55,3.1+b*1.2)) for b in(-1,1)];[box(.16,.24,2.5,mat('go','#7a4a28',.7),(5.1+b*2.55,16.55,3.1)) for b in(-1,1)];[box(.14,.14,2.2,mat('go','#7a4a28',.7),(5.1+b*2.0,16.7,1.0)) for b in(-1,1)]
    cu=bpy.data.curves.new('c','FONT');cu.body='a² + b² = c²';cu.size=.62;cu.extrude=.008;cu.align_x='CENTER';cu.align_y='CENTER';cu.materials.append(mat('phan','#f6f2e4',.9));obj('c',cu,(4.4,16.48,3.5),(rad(90),0,0));ph=mat('phan','#f6f2e4',.9);tube([(6.0,16.47,2.3),(7.2,16.47,2.3),(7.2,16.47,3.1),(6.0,16.47,2.3)],.025,ph);tube([(3.0,16.47,2.5),(4.6,16.47,2.5)],.025,ph)
    lady((2.1,14.6,0),rad(195),1.3,'#2f5f6f','#6a4028',arm=(-.5 if 0 else .5,.35,1.6))
    for i,(x,y) in enumerate(((3.9,12.9),(6.3,12.9),(3.4,10.4),(6.0,10.4),(8.6,10.9),(8.7,13.1))):
        table(x,y,0,1.7,.7,.82,'#8a5a34');book(x,y-.05,.87,.55,['#8c2318','#3f5f8c','#4f7a4a'][i%3],rad(180));robe((x-.42,y-.85,0),rad(6),.84,['#c8553a','#3f7f8a','#e0a93c'][i%3],None,['#4a3020','#c9954a','#2a1c14'][i%3],False,'tu',sit=True);robe((x+.45,y-.85,0),rad(-6),.84,['#4f6f9a','#7a5a3a','#5a8a5a'][i%3],None,['#2a1c14','#6a4528','#a8703c'][i%3],False,None,sit=True)
    light('AREA',(-5,0,9),(-3,11,2),900,'#ffe0c0',5);light('SPOT',(-7,4,9),(X,Y,2),900,'#ffd8c0',.4,spot_size=rad(36),spot_blend=.7);flat('#c8c0b0',.5);cam((.4,-5.0,4.6),(.95,12.2,2.5),30)
if __name__=='__main__': go(sys.argv[4:],globals())
