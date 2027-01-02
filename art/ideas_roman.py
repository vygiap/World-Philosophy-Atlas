"""Cảnh tư tưởng Hy Lạp hoá và La Mã. python ideas_roman.py RỘNG CAO SỐ_MẪU tên ..."""
from cast import *
from cast import robe,tree,water,day,go,col,house,rocks,ring,crown,chest,table,jar,lamp,cloudsea
def epicurus():
    F=stone('gach','#d9a877','#b57f52',.7,.8,.3,.03);box(60,60,.3,F,(0,20,-.15),bev=0);W=stone('do','#a8321f','#7c2014',.4,.95,.3,.03);D=stone('xam','#4a4d5c','#31333f',.4,.95,.3,.03);Y=mat('vien','#e6b04a',.6)
    box(9.5,.4,5.4,W,(-4.15,13,2.7),bev=0);box(9.5,.06,.16,Y,(-4.15,12.76,1.5),bev=0);box(9.5,.06,.16,Y,(-4.15,12.76,4.6),bev=0);box(.4,8.4,5.4,W,(-8.8,9,2.7),bev=0)
    box(.5,8.6,5.4,stone('ngan','#e8d6b2','#c9b28a',.6,.9,.3,.03),(.75,8.8,2.7),bev=.03);box(7.4,.4,5.4,D,(4.6,13,2.7),bev=0);box(.4,8.4,5.4,D,(8.2,9,2.7),bev=0);box(7.2,8.4,.05,stone('sx','#4f5260','#3a3d49',.6,.7,.3,.03),(4.6,9,.02),bev=0)
    table(-4.2,8.6,0,3.4,1.5,.95,'#8a5630');r=R(4)
    for x,c in((-5.3,'#d9a441'),(-4.4,'#e8c27a'),(-3.4,'#c98c4a')): obj('bm',lathe('bm',sphere(.24,14,.6),mat('bm'+c,c,.8),24),(x,8.4+r.random()*.4,1.1))
    jar(-4.9,8.9,1,.55);jar(-3.0,8.8,1,.5,'#33424a')
    for _ in range(9): obj('qs',lathe('qs',sphere(.08,10,1.2),mat('sung','#5a2f4f',.5),14),(-3.9+r.uniform(-.3,.3),8.3+r.uniform(-.2,.2),1.1))
    robe((-6.3,8.9,.0),rad(-100),1.05,'#f2e8d4','#3f6f4a','#8d8378',arm=(.45,.4,1.15));robe((-4.9,10.3,0),rad(178),1.05,'#d98a4a',None,'#3a2418',False,'toc');robe((-3.3,10.3,0),rad(185),1.05,'#8fb0a8','#f2e8d4','#2a1c14');robe((-1.9,8.9,0),rad(110),1.02,'#e6c76a','#8a3a24','#5a3a24',False,arm=(.45,.45,1.2))
    for x in(-7.7,-.3): tree(x,11.9,0,3.4,.95,'#8a9a5c',4,.1,int(x*3+40),dens=900)
    wd=mat('ghe','#8f93a6',.7);box(1.1,1.0,.1,wd,(4.7,9.2,.62));[box(.1,.1,.62,wd,(4.7+a*.48,9.2+b*.42,.31)) for a in(-1,1) for b in(-1,1)];box(1.1,.1,1.3,wd,(4.7,9.68,1.25))
    light('AREA',(-4.5,7.5,8.5),(-4.2,9.5,1),900,'#ffcf94',5);light('POINT',(-4.2,9.3,3.2),(0,0,0),180,'#ffb866',.5);light('SPOT',(4.7,8.4,7.5),(4.7,9.3,0),620,'#a9bcf0',.4,spot_size=rad(38),spot_blend=.7);light('AREA',(5,2,7),(5,10,1),60,'#8fa3e0',4);light('AREA',(5,4,9),(5,10,1),260,'#8fa3e0',5)
    flat('#3a4468',.7);cam((.35,-5.6,4.3),(-.15,9.6,2.15),27)
def zeno():
    w=mat('bien','#12404f',.2);bump(w,noise(w,.5,10,.62,'Object',(1,1.6,1)),.4,.4);hf=lambda x,y:.55*np.sin(x*.55+.6*np.sin(y*.3))*np.cos(y*.42)+.5*(fbm(x/3,y/3,6)-.5);grid('bien',-50,50,-5,110,420,380,hf,w)
    rocks([(.9,9.2,.0,1.9),(2.4,9.9,-.3,1.3),(-.5,9.6,-.3,1.2),(1.1,8.0,-.35,1.0)],'#77716a','#3f3b38',5,.75)
    robe((.9,9.1,1.32),rad(172),1.35,'#efe5d0','#8c2318','#2f2620',arm=(.3,.2,1.1))
    fo=mat('bot','#eef6f6',.7);r=R(6)
    for _ in range(330): a=r.uniform(0,6.3);q=r.uniform(1.8,3.1);x,y=.9+q*1.05*math.cos(a),9.2+q*.75*math.sin(a);obj('fo',lathe('fo',sphere(r.uniform(.03,.11),8),fo,8),(x,y,float(hf(np.array(x),np.array(y)))+.03))
    H=lambda x,y:float(hf(np.array(x*1.),np.array(y*1.)))
    o=chest(-3.9,7.2,H(-3.9,7.2)-.18,rad(25),1.25);o.rotation_euler=(rad(10),rad(-14),rad(25));c=crown((4.7,6.9,H(4.7,6.9)-.05),1.15);c.rotation_euler=(rad(18),rad(22),0)
    for x,y,t,c in((-5.9,10.6,70,'#b4562c'),(5.9,9.8,-60,'#c98c4a'),(-2.2,5.3,80,'#8a3a24')): obj('bi',lathe('bi',smoothprof([(.01,0),(.14,.01),(.34,.4),(.34,.7),(.14,.95),(.12,1.15),(.19,1.22)],6),mat('bi'+c,c,.45),36),(x,y,H(x,y)+.1),(0,rad(t),rad(20)),1.15)
    g=mat('vang','#e0a93c',.25,1)
    wd=mat('van','#6b4528',.85)
    for x,y,a in((2.9,5.3,20),(-4.9,5.0,-35),(6.9,12.5,50),(-7.9,13.5,10)): q=box(2.3,.34,.1,wd,(x,y,H(x,y)+.05),(rad(6),rad(4),rad(a)))
    # con tàu đắm
    hull=mat('tau','#3d2618',.85);e=obj('tau',None,(-7.6,19,.2),(rad(-16),rad(24),rad(20)),1.5);o=[obj('t',lathe('t',sphere(1.5,24,.55),hull,36),(0,0,0),(0,0,0),(2.4,1,1)),tube([(0,0,0),(0,0,5)],.1,hull),tube([(-1.8,0,4),(1.8,0,4)],.07,hull),obj('b',mesh('b',[(-1.7,-.05,4),(1.7,-.05,4),(1.4,-.3,1.7),(.2,-.3,2.3),(-1.5,-.3,1.5)],[(0,1,2,3,4)],mat('buom','#cbb791',.95)),(0,0,0))]
    for q in o: q.parent=e
    sky(6,42,.16,1.2,2.5,clouds=(1.2,3.4,0),cover=.34,ctint='#8f98a8',cst=.8);sun(24,-50,2.2,'#ffcf96',2);light('AREA',(-5,-2,8),(1,9,2),560,'#ffdcb4',4);haze('#9fb0ba',130,('haze1',));cam((-.3,-4.8,3.5),(.3,10,1.75),26)
def epictetus():
    C=stone('lanh','#5b6273','#3c4150',.45,.85,.35,.03);box(90,90,.3,C,(0,30,-.15),bev=0)
    obj('dia',lathe('dia',[(.01,.12),(2.75,.12),(2.85,.0)],stone('am','#d9a066','#b87c48',.7,.7,.3,.03),90),(0,8.6,0));ring(0,8.6,.13,2.62,.045,emis('vg','#ffc870',5))
    st=mat('ghe','#7a4a28',.8);box(.9,.9,.55,st,(-.1,9.1,.4));robe((-.1,9.05,.55),rad(172),1.15,'#ecdfc4','#9a4a2c','#4a4038',sit=True,arm=(.35,.5,1.12));table(1.15,8.6,.12,1.0,.8,.8);lamp(1.25,8.5,1.02,260);tube([(-.95,8.4,.14),(-.8,8.9,1.35)],.035,st);tube([(-1.05,8.9,1.35),(-.55,8.9,1.35)],.04,st)
    M=marble('tuong','#b9bfcc','#7f8696',.7,.4);G=mat('xamv','#aeb4c4',.35,.6);gm=mat('xv','#8f96a8',.3,.9)
    box(1.7,1.7,2.0,M,(-5.6,10.6,1.0),bev=.05);crown((-5.6,10.6,2.0),1.25,gm)
    chest(4.9,7.2,0,rad(-20),1.3)
    house(-4.9,17.5,0,4.6,3.0,2.8,'#8d94a6','#5c6478')
    box(1.9,1.9,.8,M,(5.9,12.2,.4),bev=.05);robe((5.9,12.2,.8),rad(190),1.9,'#aab0c0','#969db0','#9aa1b2',skin='#a4abbc',arm=(.5,.3,1.75))
    for i,x in enumerate((-9,-7.3,8.9,10.6)): col(6,.42,M,(x,20,0))
    horse(mat('ng','#7d8496',.5),(1.6,15.2,1.35),2.2,0,.16);box(3.4,1.0,.3,M,(1.6,15.2,.12),bev=.04)
    r=R(5);rn=mat('mua','#9fb4dc',.2)
    for _ in range(420):
        x,y=r.uniform(-9,9),r.uniform(4,17)
        if (x/3.1)**2+((y-8.6)/3.1)**2<1.1: continue
        z=r.uniform(.3,8);tube([(x,y,z),(x-.02,y,z+.34)],.007,rn)
    light('SPOT',(0,7.2,9.5),(0,8.8,0),1500,'#ffc684',.5,spot_size=rad(37),spot_blend=.35);light('AREA',(-7,2,10),(0,13,1),700,'#9db2ea',7);flat('#5a6c96',.42);haze('#4a5878',75,('haze1','vg'));cam((.25,-4.6,4.4),(.25,10,2.15),26)
def marcus():
    G=stone('dat','#5d7a4c','#86824e',.06,1,.5,.3);hf=lambda x,y:-46+3.5*fbm(x/26,y/26,6)+np.clip(y-150,0,200)*.16*fbm(x/22,y/22,5);grid('dat',-170,170,10,330,300,300,hf,G)
    w=mat('song','#3d7f9a',.08);P=[(-60+.55*y+22*math.sin(y/26),y) for y in np.linspace(10,330,80)];v=[];
    for x,y in P: v+=[(x-5.5,y,-43.6),(x+5.5,y,-43.6)]
    obj('s',mesh('s',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(P)-1)],w))
    r=R(7);wl=[mat('n%d'%i,c,.9) for i,c in enumerate(('#efe3cc','#e0cca4','#d9a982'))];rf=[mat('m%d'%i,c,.9) for i,c in enumerate(('#b4563a','#9c4429'))]
    for cx,cy,n,sp in((38,92,120,17),(-52,120,70,13),(70,190,70,15),(-10,210,60,14)):
        for _ in range(n):
            x,y=r.gauss(cx,sp*.5),r.gauss(cy,sp*.5);h=r.uniform(.9,2);a,b=r.uniform(1.2,2.4),r.uniform(1.2,2.4);box(a,b,h,r.choice(wl),(x,y,-43.4+h/2),bev=0);box(a*1.1,b*1.1,.3,r.choice(rf),(x,y,-43.3+h),bev=0)
    for _ in range(40): a=_/40*6.283;box(.8,.8,2.6,wl[0],(38+5*math.cos(a),88+4*math.sin(a),-42),bev=0)
    M=marble('cot','#efe6d6','#b5a791',.6,.35);obj('dai',lathe('dai',[(.01,0),(2.3,0),(2.3,-.35),(2.05,-.5),(1.75,-1.2),(1.7,-1.5),(1.7,-60)],M,80),(1.3,8.8,0));tr=mat('kh','#c9b996',.8)
    for k in range(7): tube([(1.3+1.73*math.cos(t),8.8+1.73*math.sin(t),-1.9-k*1.25-.2*t) for t in np.linspace(0,6.283,60)],.07,tr)
    robe((1.3,8.8,0),rad(18),1.55,'#8c2318','#f2e6cc','#4a3626',arm=(.5,.45,1.3))
    cl=mat('maytr','#f6f0ea',1,Subsurface_Weight=.3)
    for _ in range(30):
        x,y,z=r.uniform(-75,80),r.uniform(45,190),r.uniform(-25,-15)
        for k in range(5): obj('ma',lathe('ma',sphere(r.uniform(2,4.6),14,.5),cl,20),(x+r.uniform(-6,6),y+r.uniform(-3,3),z+r.uniform(-.6,.9)))
    sky(9,-50,.3,1,1.4,clouds=(3.1,2.2,0),cover=.52,ctint='#ffd0a8',cst=1.3);sun(20,-58,4.6,'#ffcf98',1);light('AREA',(-2,0,7),(1.3,9,1),420,'#ffe0bc',4);haze('#d3c6c8',900,('haze1',));cam((-.9,-2.6,4.3),(.9,14,-2.3),23)
def sextus():
    S=stone('san','#c79a5c','#a0703c',.6,.9,.3,.03);box(90,90,.3,S,(0,30,-.15),bev=0);W=stone('tu','#b86a4a','#8f4a32',.4,.95,.3,.04);M=marble('tr','#ece2cf','#b0a28c',.7,.4)
    for i in range(46): box(2.5,.62,.24,M,(-4.9-i*.10,10+i*.6,.12+i*.24),(0,0,.16),.02)
    X,Y=.3,13.5;rd=stone('dg','#eadfc8','#cdbb98',.8,.8,.3,.03);v=[];n=100
    for i in range(n): a=i/n*6.2832;v+=[(X+2.0*math.cos(a),Y+2.0*math.sin(a),.03),(X+3.0*math.cos(a),Y+3.0*math.sin(a),.03),(X+3.0*math.cos(a),Y+3.0*math.sin(a),.34),(X+2.0*math.cos(a),Y+2.0*math.sin(a),.34)]
    fs=[];[fs.extend([(4*i+1,4*((i+1)%n)+1,4*((i+1)%n)+2,4*i+2),(4*i+3,4*i+2,4*((i+1)%n)+2,4*((i+1)%n)+3),(4*i,4*i+3,4*((i+1)%n)+3,4*((i+1)%n))]) for i in range(n)];obj('vg',mesh('vg',v,fs,rd))
    ar=mat('mt','#8c2318',.7)
    for k in range(4): a=k*math.pi/2+.5;e=obj('mt',mesh('mt',[(-.22,-.3,0),(.22,-.3,0),(0,.35,0)],[(0,1,2)],ar),(X+2.5*math.cos(a),Y+2.5*math.sin(a),.36),(0,0,a));e.scale=(1.2,1.5,1)
    robe((X-2.5,Y-.1,.34),rad(180),1,'#d98a4a',None,'#3a2418');robe((X+1.9,Y+1.6,.34),rad(30),1,'#8fa39a','#e6d6b4','#1f1712')
    box(2.3,7.5,.16,rd,(6.6,9.4,.08),(0,0,-.13),.03);box(4.4,.9,5.2,W,(7.25,13.6,2.6),(0,0,-.13),.04);box(4.7,1.1,.3,M,(7.25,13.6,5.3),(0,0,-.13),.04);robe((6.95,12.0,.16),rad(-8),1.05,'#e6c76a','#3f6f78','#5a3a24')
    robe((.9,6.9,0),rad(168),1.2,'#f0e6d0','#3f4f7c','#6a5a48',arm=(.55,.2,1.2));
    cloudsea(-.2,3,(-60,60,44,140),'#f0dcc8',6,(160,120))
    day(28,-50,'#ffd9a2',4.8,.48,.26,'#ecd5b8',330);cam((.4,-4.6,5.0),(.7,11,2.25),25)
def plotinus():
    X=1.0;Y=12;g=emis('mot','#fff6dc',26);obj('mot',lathe('mot',sphere(.55,24),g,40),(X,Y,9.3));light('POINT',(X,Y-1,8.6),(0,0,0),2600,'#ffedc4',.7)
    for q,z,c,s in((1.5,7.7,'#ffe2a0',5),(1.62,7.7,'#ffcf7a',2)): ring(X,Y,z,q,.035,emis('v%.1f'%q,c,s))
    cr=mat('tinh','#ffe9c0',.05,Transmission_Weight=.85,IOR=1.4,Emission_Color=hexc('#ffdf9a'),Emission_Strength=.5)
    for i in range(9): a=i/9*6.283;k=i%3;obj('yn',[lathe('a',[(.01,.32),(.24,0),(.01,-.32)],cr,4,smooth=False),lathe('a',sphere(.22,16),cr,24),lathe('a',[(.01,.3),(.28,-.2),(.01,-.2)],cr,3,smooth=False)][k],(X+1.5*math.cos(a),Y+1.5*math.sin(a),7.75),(0,0,a))
    gl=mat('hon2','#7f9be0',.25,Alpha=.75,Emission_Color=hexc('#8fa8f0'),Emission_Strength=.35);ring(X,Y,5.15,2.9,.05,emis('vh','#9fb6ff',2.4))
    for i in range(12): a=i/12*6.283+.1;robe((X+2.9*math.cos(a),Y+2.9*math.sin(a),5.0),a+rad(90),.72,'#c9d4f4',None,'#9fb0e0',False,skin='#dfe6fa')
    r=R(9);ln=emis('tia','#ffe6b0',.9)
    for i in range(26): a=i/26*6.283;tube([(X+.5*math.cos(a),Y+.5*math.sin(a),9.0),(X+1.5*math.cos(a),Y+1.5*math.sin(a),7.7),(X+2.9*math.cos(a),Y+2.9*math.sin(a),5.15),(X+4.6*math.cos(a),Y+4.2*math.sin(a),1.3)],.007,ln)
    D=stone('dat','#7a5f44','#4c3a2a',.6,1,.7,.1);Gs=stone('co','#5f7a4a','#48603a',.7,1,.5,.05)
    obj('dao',lathe('dao',smoothprof([(.01,-3),(1.4,-2.4),(3.6,-.9),(4.9,.2),(4.9,.7)],6),D,90,lambda t,z:1+.06*math.sin(5*t+z)+.03*math.sin(11*t)),(X,Y,0),(0,0,0),(1.3,.9,1));obj('m',lathe('m',[(.01,.95),(3,.9),(4.88,.7)],Gs,90,lambda t,z:1+.06*math.sin(5*t+.7)+.03*math.sin(11*t)),(X,Y,0),(0,0,0),(1.3,.9,1))
    for x,y,h in((-3.6,12.4,2.3),(-2.5,14,2.6),(5.6,12.6,2.4),(4.3,14.2,2.7),(6.2,11,1.7)): tree(x,y,.75,h,.75,'#6f8a4a',4,.09,int(x*9+70),dens=700)
    house(-1.3,12.7,.85,1.2,1.0,.85);house(3.4,12.3,.85,1.1,.9,.8,'#e0cca4');robe((.9,9.3,.72),rad(10),.95,'#f2e8d4','#3f4f7c','#8d8378',arm=(.3,.45,1.9));robe((2.3,9.6,.72),rad(160),.85,'#d98a4a',None,'#3a2418')
    stars(900);grad('#1e2450','#0f1434','#060818',.5);light('AREA',(-5,0,5),(1,11,1),420,'#a8b8ee',5);cam((.1,-6.2,4.4),(.55,12,4.35),26)
if __name__=='__main__': go(sys.argv[4:],globals(),{'epicurus':.2,'epictetus':.25,'plotinus':.5})
