"""Bốn tình huống của "Bản đồ tư tưởng của bạn", đặt ở Việt Nam ngày nay. python tinhhuong.py RỘNG CAO SỐ_MẪU th_ba th_duong th_lu th_so"""
from cando import *
from cando import _s
from cando import day
DA_='#dcae88'
def phong(tuong='#a9bfa6',san='#9a5a42'):
    F=stone('gachbong',san,'#7e4634',.5,.45,.15,.02);box(44,28,.3,F,(2,10,-.15),bev=0);[box(.03,28,.01,mat('mach','#5f3628',1),(x,10,.006),bev=0) for x in np.arange(-16,24,1.5)];[box(44,.03,.01,mat('mach','#5f3628',1),(2,y,.006),bev=0) for y in np.arange(2,18,1.5)]
    W=mat('tuong',tuong,.9);box(44,.3,9,W,(2,18,4.5),bev=0);box(44,.34,.5,mat('chantuong','#5f7a68',.8),(2,17.95,.25),bev=0)
def th_ba():
    """Chiều trong phòng ngủ: bà ngồi trên giường, hỏi; đứa cháu ngồi cạnh, tờ kết quả xét nghiệm giấu sau lưng."""
    phong();X=emis('troichieu','#ffc37a',2.6);S=mat('khungcua','#f0e4c8',.6);x0=.6
    box(4.4,.1,4.2,X,(x0,17.8,4.3),bev=0);[box(.14,.3,4.4,S,(x0+d,17.7,4.3)) for d in(-2.2,0,2.2)];[box(4.6,.3,.14,S,(x0,17.7,z)) for z in(2.2,4.9,6.4)];[tube([(x0-2.1+.42*i,17.6,2.2),(x0-2.1+.42*i,17.6,6.4)],.02,mat('songsat','#4a5a56',.5)) for i in range(11)]
    R_=mat('rem','#d9825a',.95);[obj('r',lathe('r',[(.28,0),(.2,2.6),(.24,4.8)],R_,40,lambda t,z:1+.22*math.sin(6*t)),(x0+q*2.65,17.3,1.9)) for q in(-1,1)];tube([(x0-3.2,17.3,6.75),(x0+3.2,17.3,6.75)],.05,mat('thanhrem','#7a4a2c',.5))
    G=mat('gogiuong','#6a3a22',.5);box(6.6,3.6,.3,G,(6.3,14.2,.8),bev=.05);box(.25,3.7,2.9,G,(9.6,14.2,1.45),bev=.06);box(.2,3.6,1.3,G,(3.0,14.2,.7),bev=.05);box(6.3,3.4,.4,mat('dem','#f2e9d6',.95),(6.3,14.2,1.13),bev=.14);box(1.1,2.2,.7,mat('goi','#fbf3e2',.95),(8.9,14.5,1.75),(0,rad(-25),0),.25)
    box(3.5,3.5,.28,mat('chanhoa','#b5453a',.95),(5.0,14.15,1.36),bev=.12);[_s(.17,(3.7+.75*(i%4)+.3*(i//4%2),12.9+.75*(i//4),1.5),mat('hoachan',('#f0c05a','#f4e6cc')[i%2],.9),(1,1,.14)) for i in range(16)]
    nu((7.4,13.4,1.15),rad(142),1.6,'#7a5f8a','#7a5f8a',sit=True,hair='#e9e5de',arm=(-.02,.62,.95))
    K=mat('ghe','#3f6f8a',.5);box(1.1,1.1,.14,K,(4.7,11.1,.82),bev=.05);[tube([(4.7+a*.42,11.1+b*.42,.8),(4.7+a*.5,11.1+b*.5,0)],.05,K) for a in(-1,1) for b in(-1,1)]
    au((4.7,11.1,.30),rad(-48),1.6,'#3f7f8a','#2f3a4a',skin=DA_,som=False,sit=True,arm=(.16,.62,.85),arm2=(-.34,-.36,.92),cv='#3f7f8a')
    bao((3.85,10.55,1.72),(rad(70),0,rad(-40)),.85)
    T=mat('tu','#8a5230',.5);box(1.5,1.3,1.6,T,(11.1,15.4,.8),bev=.04);P=mat('phich','#c8402a',.35);obj('ph',lathe('ph',smoothprof([(.25,0),(.27,.85),(.15,1.15),(.12,1.3),(.01,1.32)],6),P,28),(11.4,15.6,1.6));cup((10.8,15.1,1.6),1.3);[obj('lt',lathe('lt',[(.01,0),(.1,0),(.1,.24),(.06,.28),(.06,.36),(.01,.36)],mat('thuoc%d'%i,c,.4),18),(10.6+.27*i,15.5,1.6)) for i,c in enumerate(('#e9a83a','#f4f0e4'))]
    V=mat('khunganh','#c08a3a',.35,.6);[(box(w,.1,h,V,(x,17.8,z)),box(w-.25,.12,h-.25,mat('anh%d'%i,c,.9),(x,17.77,z),bev=0)) for i,(x,z,w,h,c) in enumerate(((6.6,5.6,1.5,1.9,'#8a7a5c'),(8.5,5.4,1.2,1.5,'#6f8a8a'),(10.0,5.7,1.0,1.2,'#a8785a')))]
    [_s(.24,(x,17.7,z),mat('mat#'+c,c,.9),(1,.12,1.2)) for x,z,c in((6.6,5.8,'#d9b48c'),(8.5,5.55,'#d9b48c'))]
    cay=mat('chau','#a8502e',.7);obj('chau',lathe('chau',[(.01,0),(.4,0),(.55,.8),(.01,.75)],cay,30),(-3.6,16.4,0));r=R(2);obj('la',leaves('la',[(-3.6+r.gauss(0,.55),16.4+r.gauss(0,.4),1.9+r.gauss(0,.6)) for _ in range(900)],.22,mat('lacay','#4f8a4a',.6)))
    light('AREA',(x0,16.9,4.6),(5.5,11,.8),900,'#ffb868',4);light('AREA',(-4,0,7.5),(5,13,1.5),1500,'#ffe0bc',5);light('AREA',(11,3,7.5),(6,13,1.5),620,'#b9c6ee',5);flat('#6a5a50',.4);cam((1.0,-1.0,4.0),(3.9,13,2.35),35)
def xemay(loc,rot=0,c='#a8322a',nga=0):
    K=mat('lop','#17181a',.7);C=mat('crom','#c9ccd0',.2,.9);M=mat('vo'+c,c,.25)
    def banh(x): return [tube([(x+.36*math.cos(t),0,.4+.36*math.sin(t)) for t in np.linspace(0,6.2832,40)],.075,K)]+[tube([(x,0,.4),(x+.33*math.cos(t),0,.4+.33*math.sin(t))],.01,C) for t in np.linspace(0,6.2832,11)]
    os=banh(-.72)+banh(.78)+[box(.75,.26,.28,M,(-.5,0,.78),(0,rad(6),0),.1),box(.85,.3,.13,mat('yen','#1c1a1c',.5),(-.38,0,.99),bev=.06),box(.55,.24,.14,M,(.1,0,.52),(0,rad(-4),0),.05),box(.13,.42,.72,M,(.48,0,.78),(0,rad(-22),0),.06),tube([(.78,.09,.4),(.52,.09,1.15)],.03,C),tube([(.78,-.09,.4),(.52,-.09,1.15)],.03,C),tube([(.48,-.36,1.2),(.5,0,1.15),(.48,.36,1.2)],.025,K),box(.22,.3,.2,M,(.58,0,1.12),bev=.07),_s(.085,(.69,0,1.12),emis('denxe','#ffe9b8',9)),tube([(-.2,-.17,.35),(-.95,-.2,.42)],.05,C),box(.05,.12,.08,emis('denhau','#ff4a30',5),(-.92,0,.85),bev=.01),box(.3,.2,.28,mat('may2','#5a5f66',.4,.7),(.0,0,.36),bev=.04)]
    e=grp(loc,rot,1.7,os);e.rotation_euler=(rad(nga),0,rot);return e
def th_duong():
    """Đêm mưa vừa tạnh: cậu em ngồi bệt bên vệ đường cạnh chiếc xe máy, người anh đứng cầm điện thoại."""
    A=stone('nhua','#3a3d44','#24262b',.6,.22,.25,.02);box(90,13,.2,A,(0,10.5,-.1),bev=0);box(90,8,.5,stone('viahe','#8a8078','#6a625c',.8,.7,.25,.02),(0,20.8,-.02),bev=0);box(90,.4,.34,stone('boviahe','#b9b2a4','#8f887c',1,.8,.2,.02),(0,16.8,.1),bev=.04);[box(2.6,.22,.02,mat('vach','#e9e2cc',.6),(x,8.2,.012),bev=0) for x in np.arange(-20,26,5)]
    r=R(4);[obj('vung',lathe('vung',[(.01,.012),(1,.012)],mat('vungnuoc','#1a222e',.02),40),(x,y,0),(0,0,r.uniform(0,3)),(a,b,1)) for x,y,a,b in((-2.8,11.2,2.2,.6),(3.0,7.0,2.6,.5),(8.6,9.8,1.6,.5))]
    xemay((8.8,14.2,0),rad(200),nga=7)
    au((5.0,16.3,-.28),rad(172),1.6,'#c9703a','#35405a',skin=DA_,sit=True,arm=(.06,.36,1.0),arm2=(-.06,.36,1.0));mm=mat('mu','#e6dcc4',.3);obj('mu',lathe('mu',sphere(.36,16,.85),mm,30),(6.6,15.6,.28),(rad(25),0,0))
    au((2.3,13.3,0),rad(-62),1.75,'#3f5f7a','#2a2f3a',skin=DA_,arm=(.14,.42,1.16),arm2=(-.28,.06,.8),cv='#3f5f7a');D=emis('manhinh','#cfe6ff',7);grp((2.98,13.78,2.12),rad(-62),1.2,[box(.16,.03,.32,mat('dt','#111317',.3),(0,0,0),(rad(-25),0,0),.02),box(.13,.01,.27,D,(0,-.025,.01),(rad(-25),0,0),0)]);light('POINT',(2.9,13.5,2.4),(0,0,0),60,'#bcdcff',.1)
    P=mat('cotden','#3a4048',.5,.5);tube([(6.4,18.2,0),(6.4,18.2,7.2),(5.9,17.2,7.8),(5.2,15.9,7.9)],.09,P);_s(.24,(5.1,15.7,7.8),emis('bongduong','#ffcf7a',24),(1.5,1,.5));light('SPOT',(5.1,15.6,7.7),(4.7,14.6,0),5200,'#ffc070',.35,spot_size=rad(95),spot_blend=.6)
    for i,(x,w,h,c,s) in enumerate(((-15,7,8,'#8a7a5c',0),(-8.6,5,10.5,'#6f8078',1),(-3.4,5,7.2,'#a87a5a',2),(1.8,5,9.4,'#7a8a9a',3),(7.0,5,7.8,'#b59a6a',4),(12.4,5.4,11,'#8a6a62',5),(18.5,6,8.4,'#76866a',6),(25,6,10,'#8a7a6a',7))): uvbox(w,5,h,winmat('nha%d'%i,c,.26,s,1.7),(x,28,0),w*2.2,h*2.2)
    for x,w,c,t in((-3.4,4.2,'#2f6a5a','SỬA XE'),(7.0,4.2,'#9a3a2a','TẠP HOÁ')): box(w,.2,.85,mat('bien'+c,c,.6),(x,25.3,3.2),bev=.03);text(t,(x,25.16,3.2),.6,emis('chubien','#ffe6b8',1.6));box(w-.4,.15,2.5,mat('cuacuon','#5a6068',.5,.5),(x,25.4,1.4),bev=0)
    for x in(-9,14.5): tube([(x,19.5,0),(x,19.5,8.5)],.11,P)
    [tube([(-9+(23.5)*t,19.5,8.1+.12*k-.9*math.sin(math.pi*t)) for t in np.linspace(0,1,24)],.018,mat('day','#15171b',.9)) for k in range(4)];tree(-6.2,20.5,0,8.5,4.4,'#4f7a4a',7,.17,4,dens=3000);tree(13.0,21,0,8,3.8,'#4a7046',6,.17,6,dens=2600)
    starry('#141d36','#3d4560',.5,160,lo=30);light('AREA',(-7,-1,9),(2,13,1),1900,'#8fa6e6',8);light('AREA',(12,0,8),(8,14,1),900,'#8fa6e6',6);haze('#2a3450',150);cam((.6,-.6,2.7),(3.0,13,2.95),31)
def maingoi(x,y,z,w,d,rot=0,c='#a8482c'):
    os=[obj('m',roof(w,d,1.9,mat('ngoi'+c,c,.8),.12,.05)),box(w*.82,d*.78,2.6,mat('tuonglu','#d9c79a',.9),(0,0,-1.3),bev=0)];return grp((x,y,z),rot,1,os)
def th_lu():
    """Lũ lên lúc chạng vạng: chiếc thuyền ở giữa, mẹ trên mái nhà bên phải, ba người lạ trên mái nhà bên trái."""
    N=water('nuoclu','#8a6a46',.12,.5,.5);box(300,240,.05,N,(0,100,0),bev=0)
    maingoi(8.4,18.2,.55,7.2,5.2,rad(-8));maingoi(-6.6,20.6,.45,8.0,5.4,rad(10),'#8f4a38')
    nu((8.0,17.3,2.25),rad(165),1.5,'#8a3a5a','#8a3a5a',hair='#8f8a84',arm=(.34,.1,1.95))
    au((-7.9,19.6,2.15),rad(195),1.45,'#4f6f5a','#3a3f4a',skin='#c9946a',som=False,arm=(.36,.05,1.95),cv='#4f6f5a');nu((-6.4,19.6,2.2),rad(185),1.4,'#d9a03a','#d9a03a',arm=(.2,.38,1.2));au((-5.1,19.9,2.1),rad(175),1.0,'#3f7fa8','#4a4038',skin=DA_,arm=(.34,.05,1.95),cv='#3f7fa8')
    # thuyền và người chèo
    V=[];F=[];n=26;G=mat('vothuyen','#5a3a26',.6)
    for i in range(n+1):
        t=2*i/n-1;w=.95*(1-abs(t)**2.6)+.03;z=.62+.42*abs(t)**2.4;V+=[(t*3.1,-w,z),(t*2.9,-w*.62,.02),(t*2.9,w*.62,.02),(t*3.1,w,z)]
    for i in range(n): k=i*4;F+=[(k+j,k+4+j,k+5+j,k+1+j) for j in range(3)]
    grp((1.6,12.0,.0),rad(66),1.15,[obj('v',mesh('v',V,F,G)),tube([(V[4*i][0],V[4*i][1],V[4*i][2]) for i in range(n+1)],.05,mat('be_','#8a5a36',.6)),tube([(V[4*i+3][0],V[4*i+3][1],V[4*i+3][2]) for i in range(n+1)],.05,mat('be_','#8a5a36',.6)),box(.35,1.6,.08,mat('be_','#8a5a36',.6),(-.9,0,.52)),box(.35,1.6,.08,mat('be_','#8a5a36',.6),(.9,0,.52))])
    au((1.35,11.4,.28),rad(8),1.6,'#c8452e','#2f3a4a',skin=DA_,arm=(.34,.36,1.1),arm2=(.1,.42,1.3),cv='#c8452e');M=mat('non','#dcc07a',.85);obj('n',lathe('n',[(.01,.3),(.37,0),(.355,-.01),(.01,.26)],M,36),(1.35,11.4,3.25),(rad(-6),0,0),1.5);tube([(1.65,12.1,2.55),(2.7,11.6,.9),(3.15,11.4,-.2)],.045,mat('cheo','#b58a56',.6))
    for x,y,h in((-13,26,7),(14.5,27,7.5),(3,36,7),(-3,42,8),(20,40,8)): co_(x,y,-1.5,h,int(h*3)+int(abs(x)))
    for x,y,w,a in((1.5,48,8,.1),(-16,44,9,-.2),(17,52,9,.2),(30,44,8,0)): maingoi(x,y,.3,w,5.5,a,'#7a4a3c')
    tree(-16,33,-2,9,4.4,'#56704a',6,.2,3,dens=2400);tree(11,38,-2,9,4.6,'#56704a',6,.2,5,dens=2400);P=mat('cotdien','#5a5048',.9);[(tube([(x,y,-.5),(x+.25,y,6.5)],.1,P),box(1.8,.12,.12,P,(x+.2,y,5.9))) for x,y in((5.2,30),(-9,36))]
    r=R(5);[box(r.uniform(.5,1.4),.12,.1,mat('rac','#6a4a30',.9),(r.uniform(-9,11),r.uniform(6,17),.03),(0,0,r.uniform(0,3))) for _ in range(16)];obj('beo',leaves('beo',[(r.gauss(-4,2.2),r.gauss(10,.9),.08) for _ in range(900)],.16,mat('beo','#5f8a4a',.6),.1))
    day(8,35,'#ffb488',2.0,.34,.3,'#b9a8a4',150,'#c9b4b0');light('AREA',(-4,0,9),(3,15,1),1700,'#ffe0c4',6);light('AREA',(9,6,9),(8,18,2),900,'#ffd2ae',4);cam((.4,-3.4,4.0),(1.6,13,2.2),26)
def th_so():
    """Quán cà phê buổi tối: hai người bạn ngồi đối diện, cuốn sổ tiết kiệm nằm giữa bàn."""
    phong('#3f6a66','#8a5a40');box(44,.36,2.6,mat('opgo','#6a3f26',.6),(2,17.9,1.3),bev=0);[box(.06,.4,2.6,mat('negop','#4a2a1a',.8),(x,17.88,1.3),bev=0) for x in np.arange(-16,24,.9)]
    X=emis('ngoaipho','#1f2a4a',.8);box(6.4,.1,3.9,X,(.4,17.8,4.9),bev=0);S=mat('khungcua2','#2f2a26',.5);[box(.16,.3,4.1,S,(.4+d,17.7,4.9)) for d in(-3.2,0,3.2)];[box(6.6,.3,.16,S,(.4,17.7,z)) for z in(2.9,6.9)];r=R(6);[_s(r.uniform(.09,.26),(r.uniform(-2.5,3.3),17.72,r.uniform(3.2,6.4)),emis('den%d'%(i%4),('#ffb050','#ff6a4a','#ffe0a0','#7ab0ff')[i%4],3.2),(1,.06,1)) for i in range(26)]
    T=mat('matban','#8a5230',.35);obj('ban',lathe('ban',smoothprof([(.01,1.42),(1.9,1.42),(1.95,1.48),(1.9,1.54),(.01,1.54)],3),T,60),(5.4,12.6,0));tube([(5.4,12.6,0),(5.4,12.6,1.45)],.13,mat('chanban','#2a2624',.4,.6));obj('db',lathe('db',[(.01,.08),(.8,.06),(.85,0)],mat('chanban','#2a2624',.4,.6),40),(5.4,12.6,0))
    au((2.9,12.9,.28),rad(-82),1.65,'#3f5f8a','#2a2f3a',skin=DA_,sit=True,arm=(.12,.66,1.0),arm2=(-.14,.6,.98),cv='#3f5f8a');nu((8.0,13.2,.28),rad(98),1.65,'#d98a2e','#d98a2e',sit=True,arm=(.06,.7,1.08),hair='#1c1512')
    G=mat('ghe2','#4a2c1e',.5);[(box(1.15,1.15,.12,G,(x,y,.86),bev=.04),box(.12,1.15,1.5,G,(x+q*.55,y,1.65),(0,rad(q*6),0),.05),[tube([(x+a*.45,y+b*.45,.85),(x+a*.5,y+b*.5,0)],.05,G) for a in(-1,1) for b in(-1,1)]) for x,y,q in((2.8,12.9,-1),(8.1,13.2,1))]
    B=mat('biaso','#b8281f',.45);V=mat('chuvang','#f0cf6a',.3,.6);grp((5.35,11.75,1.56),rad(-9),1.6,[box(.95,.66,.08,B,(0,0,.04),bev=.02),box(.9,.6,.05,mat('giays','#f2ead6',.9),(.02,-.02,.03),bev=0),text('SỔ TIẾT KIỆM',(0,.1,.085),.115,V,(0,0,0),.004),box(.5,.02,.01,V,(0,-.08,.084),bev=0)])
    for x,y in((4.5,13.3),(6.4,13.3)): cup((x,y,1.56),.8);obj('dia',lathe('dia',[(.01,.0),(.24,.03),(.26,.05)],mat('dia','#f2ead8',.3),30),(x,y,1.545))
    L=mat('chaoden','#c8862e',.35,.5);tube([(5.4,12.6,9),(5.4,12.6,6.2)],.025,mat('dayd','#1a1614',.9));obj('ch',lathe('ch',smoothprof([(.85,0),(.7,.35),(.25,.7),(.08,.85)],6),L,44),(5.4,12.6,5.5));_s(.2,(5.4,12.6,5.6),emis('bongq','#ffdf9a',22));light('SPOT',(5.4,12.4,5.5),(5.4,12.6,0),2600,'#ffca82',.3,spot_size=rad(120),spot_blend=.7)
    box(3.6,.9,.12,mat('ke','#5a3422',.5),(10.2,17.3,5.2));[obj('lo',lathe('lo',smoothprof([(.01,0),(.2,0),(.2,.5),(.1,.65),(.1,.8),(.01,.8)],4),mat('lo%d'%i,c,.25),22),(8.9+.52*i,17.2,5.26)) for i,c in enumerate(('#c8702e','#4f8a7a','#e0b04a','#8a3a2a','#3f6a8a','#d9c08a'))];box(2.6,.08,1.5,mat('bangden','#23302c',.8),(10.2,17.7,7.0));text('CÀ PHÊ',(10.2,17.62,7.0),.55,mat('phan','#f2ecd8',1))
    r=R(3);obj('chau',lathe('chau',[(.01,0),(.45,0),(.6,.9),(.01,.85)],mat('chau2','#b5683a',.7),30),(-4.4,16,0));obj('la',leaves('la',[(-4.4+r.gauss(0,.7),16+r.gauss(0,.5),2.3+r.gauss(0,.75)) for _ in range(1100)],.27,mat('lacay','#4f8a4a',.6)))
    light('AREA',(-4,0,7.5),(5,13,1.5),1300,'#ffd6a8',5);light('AREA',(12,3,7.5),(6,13,1.5),700,'#9fb4ee',5);light('AREA',(1,16,5),(3,12,1.5),250,'#8fa8f0',4);flat('#4a4650',.35);cam((1.0,-.6,5.0),(3.7,13,2.5),35)
EX={'th_duong':.9,'th_so':.7,'th_lu':.4}
if __name__=='__main__':
    for a in sys.argv[4:]:
        reset();random.seed(7);np.random.seed(7);t=time.time();globals()[a]();render(f'{HERE}/out/{a.replace("_","-")}.png',int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),EX.get(a,.62),look='AgX - Punchy',bounces=8);print('DONE',a,round(time.time()-t),flush=True)
