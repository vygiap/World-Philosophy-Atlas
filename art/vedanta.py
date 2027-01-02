"""Cảnh Vedānta và Tân luận lý. python vedanta.py RỘNG CAO SỐ_MẪU tên ... (cảnh tư tưởng mang tên idea_…)"""
from kinhdien import *
from kinhdien import day
def _s(q,l,m,sc=(1,1,1),r=(0,0,0)): return obj('o',lathe('o',sphere(q,16),m,24),l,r,sc)
def dagranit(): return stone('granit','#c9a27c','#977254',.9,.9,.45,.05)
def vimana(x,y,z,s=1,n=9,rot=0):
    """Đền tháp Chola: thân vuông có hốc tượng, kim tự tháp nhiều tầng, chỏm bát giác."""
    M=dagranit();K=mat('toi','#2a1710',1);G=mat('vangn','#dba33c',.25,1);os=[box(9.4,9.4,.7,M,(0,0,.35)),box(8.4,8.4,3.6,M,(0,0,2.5)),box(9,9,.4,M,(0,0,4.45))];z=4.6
    for sx in(-1,0,1): os+=[box(1.1,.2,2.2,K,(sx*2.6,-4.2,2.3),bev=0),_s(.72,(sx*2.6,-4.25,3.5),M,(1,.3,.7))]+[box(.22,.34,2.7,M,(sx*2.6+q*.72,-4.28,2.35)) for q in(-1,1)]
    for i in range(n):
        w=7.9*(1-.083*i);h=1.25*(1-.035*i);os+=[box(w,w,h*.72,M,(0,0,z+h*.36)),box(w+.45,w+.45,h*.16,M,(0,0,z+h*.8))];k=max(3,7-i//2)
        for j in range(k):
            u=-w/2+(j+.5)*w/k
            for(a,b)in((u,-w/2-.05),(w/2+.05,u),(-w/2-.05,u)): os+=[box(w/k*.62,w/k*.62,h*.5,M,(a,b,z+h*.45)),_s(w/k*.34,(a,b,z+h*.86),M,(1,1,.9))]
        z+=h*.9
    os+=[obj('ch',lathe('ch',smoothprof([(1.25,0),(1.2,.5),(1.75,.75),(1.85,1.2),(1.35,1.9),(.4,2.3),(.01,2.35)],5),M,8,smooth=False),(0,0,z)),obj('k',lathe('k',smoothprof([(.1,0),(.4,.3),(.3,.6),(.1,.8),(.01,1.25)],5),G,20),(0,0,z+2.3))];return grp((x,y,z and 0),rot,s,os)
def gopura(x,y,z,s=1,n=6,rot=0,mau=True):
    """Cổng tháp miền nam: khối chữ nhật thu dần, phủ hình nhỏ, mái vòm nằm ngang."""
    M=dagranit();K=mat('toi','#2a1710',1);G=mat('vangn','#dba33c',.25,1);os=[box(3.1,4,5,M,(q*3.1,0,2.5)) for q in(-1,1)]+[box(9.3,4,1.2,M,(0,0,5.3)),box(9.9,4.6,.35,M,(0,0,6)),box(3.1,.3,4.7,K,(0,1.5,2.35),bev=0)]
    for q in(-1,1): os+=[box(.24,.3,3.6,M,(q*(3.1+d),-2.1,2.4)) for d in(-.9,.9)]+[box(1.3,.12,2.4,K,(q*3.1,-2.0,2.4),bev=0)]
    z=6.1;cs=[mat('vua%d'%i,c,.8) for i,c in enumerate(('#c9785a','#d8a860','#6f9a90','#c9b08a','#a85848'))];r=R(7)
    for i in range(n):
        w=9*(1-.095*i);d=4*(1-.105*i);h=1.55*(1-.045*i);os+=[box(w,d,h*.75,M,(0,0,z+h*.37)),box(w+.5,d+.5,h*.17,M,(0,0,z+h*.82)),box(1.2*(1-.08*i),.2,h*.62,K,(0,-d/2-.02,z+h*.36),bev=0)];k=int(11-i)
        for j in range(k):
            u=-w/2+(j+.5)*w/k
            if abs(u)<.8: continue
            c=r.choice(cs);os+=[box(.34,.25,h*.36,c,(u,-d/2-.12,z+h*.28),bev=.04),_s(.15,(u,-d/2-.16,z+h*.56),c),_s(.2,(u,-d/2+.05,z+h*1.0),M,(1,1,.9))]
        z+=h*.92
    w=9*(1-.095*n);os.append(obj('m',lathe('m',[(1.0,-w/2),(1.15,-w/2+.1),(1.15,w/2-.1),(1.0,w/2),(.01,w/2)],M,30),(0,0,z+.35),(0,rad(90),0),(.95,1,1)));os+=[obj('k',lathe('k',smoothprof([(.06,0),(.2,.2),(.06,.45),(.01,.75)],5),G,14),(-w/2+.3+j*(w-.6)/6,0,z+1.35)) for j in range(7)];return grp((x,y,0),rot,s,os)
def nataraja(loc,rot=0,s=1,M=None,lua=True):
    """Śiva múa trong vòng lửa, bốn tay, chân trái nhấc ngang. Mặt nhìn về -y khi rot=180 độ như các hình người khác (mặt +y)."""
    M=M or mat('dongchola','#8a5a30',.28,1);T=lambda p,w:tube(p,w,M);F=emis('lualo','#ffb050',2.2) if lua else M;os=[obj('b',lathe('b',smoothprof([(.01,0),(.72,0),(.8,.12),(.6,.24),(.72,.36),(.5,.42),(.01,.42)],5),M,40)),ring(0,0,1.72,1.26,.035,M,rad(90)),ring(0,0,1.72,1.18,.02,M,rad(90))]
    for i in range(25): a=rad(-62+i*304/24);x,z=1.27*math.cos(a+rad(0)),1.72+1.27*math.sin(a);os.append(obj('l',lathe('l',smoothprof([(.01,0),(.055,.05),(.05,.12),(.01,.26)],4),F,10),(x,0,z),(0,math.pi/2-a,0),(1,.6,1)))
    os+=[T([(.02,0,1.45),(.16,.05,1.05),(.02,.03,.55)],.085),_s(.08,(0,.08,.52),M,(.9,1.9,.6)),T([(0,.02,1.42),(.38,.18,1.52),(.02,.28,1.30),(-.30,.26,1.16)],.08),_s(.07,(-.36,.27,1.12),M,(1.8,.8,.7)),_s(.2,(0,0,1.46),M,(1.1,.8,.8)),T([(0,0,1.45),(.03,0,1.72),(0,0,1.98)],.13),_s(.2,(0,0,1.92),M,(1.15,.75,.75)),_s(.15,(0,.02,2.26),M,(.9,.95,1.15)),obj('m',lathe('m',smoothprof([(.15,0),(.17,.08),(.1,.25),(.04,.4),(.01,.45)],5),M,18),(0,0,2.34))]
    os+=[T([(.2,0,2.02),(.5,0,1.9),(.72,0,2.2)],.045),T([(-.2,0,2.02),(-.5,0,1.9),(-.72,0,2.2)],.045),T([(.2,.02,1.98),(.42,.2,1.72),(.38,.32,2.0)],.045),T([(-.2,.02,1.98),(-.1,.28,1.78),(.22,.34,1.66)],.045),_s(.09,(.72,0,2.28),M,(1,1,1.3)),_s(.06,(.38,.33,2.05),M,(1,.6,1.5))]
    if lua: os.append(obj('l',lathe('l',smoothprof([(.01,0),(.08,.05),(.06,.14),(.01,.3)],4),F,10),(-.72,0,2.24)))
    os+=[T([(q*.12,-.02,2.34),(q*(.5+.1*k),-.05,2.42-.14*k),(q*(.85+.06*k),-.05,2.48-.22*k)],.018) for q in(-1,1) for k in range(4)]+[_s(.2,(.1,.0,.5),M,(1.9,.8,.5))]
    return grp(loc,rot,s,os)
def phunu(loc,rot=0,s=1,c='#a8323a',sit=False,arm=None,arm2=None,tre=False,skin=DA): return nguoi(loc,rot,s,c,None,sit=sit,arm=arm,arm2=arm2,top='nu',ao=c,skin=skin)
def thay(loc,rot=0,s=1,sit=True,arm=None,arm2=None,c='#d9822c',top='troc',beard=False,ao='#d9822c',**k): return nguoi(loc,rot,s,c,None,sit=sit,arm=arm,arm2=arm2,top=top,beard=beard,ao=ao,**k)
def nuituyet(pts):
    S=stone('nuituyet','#e9edf2','#8796a8',.06,1,.7,.5);[mountain(x,y,-3,q,h,S,i+3) for i,(x,y,q,h) in enumerate(pts)]
def chinar(x,y,h=7,seed=1,c='#c9702a'): tree(x,y,0,h,3.4,c,6,.17,seed,dens=2500)
def ran_(pts,w,m):
    """Rắn: thân thuôn hai đầu, đầu ở điểm cuối."""
    n=len(pts);return [_s(w*(.45+.55*min(1,4*i/n)),p,m) for i,p in enumerate(pts)]+[_s(w*1.35,pts[-1],m,(1.1,1.3,.7))]

# ---------- Mở đầu thời kỳ ----------
def bronze():
    """Sân đền Thanjavur: tháp đá, tượng Śiva múa bằng đồng được rước ra, người hát và dâng hoa."""
    box(70,60,.3,stone('sandd','#c9a078','#9c7752',.4,.9,.35,.04),(0,30,-.15),bev=0);vimana(7.0,36,0,1.25);M=dagranit()
    for i in range(12): x=-26+i*4.9;box(.6,.6,3.4,M,(x,50,1.7));box(5,2.5,.5,M,(x+2.4,50.5,3.6))
    gopura(-15,46,0,1.1,5)
    B=stone('nen','#b98f68','#8a6444',.8,.9,.3,.03);box(4.2,3.2,.5,B,(4.2,12.6,.25),bev=.06);box(3.2,2.4,.4,B,(4.2,12.8,.7),bev=.05);nataraja((4.2,12.9,.9),rad(180),1.35);r=R(4)
    H=[mat('hoacuc%d'%i,c,.8) for i,c in enumerate(('#f0a020','#e0602a','#f6e6c8'))];[_s(.07,(4.2+r.uniform(-1.9,1.9),11.3+r.uniform(-.2,.3),.55),H[i%3]) for i in range(70)]
    for x in(1.6,6.8): tube([(x,11.6,0),(x,11.6,1.3)],.06,mat('dongchola','#8a5a30',.28,1));den_(x,11.6,1.3,1.6,90)
    nguoi((1.0,9.9,0),rad(-50),1.45,'#efe4cc','#c9452a',arm=(.07,.34,1.42),arm2=(-.07,.34,1.42));phunu((7.6,10.3,0),rad(52),1.4,'#a8323a',arm=(.1,.4,1.3),arm2=(-.1,.4,1.3));phunu((8.7,11.4,0),rad(70),1.38,'#2f7a6a',arm=(.1,.4,1.25),arm2=(-.1,.4,1.25));nguoi((-.3,11.6,0),rad(-72),1.45,'#f0e6d0','#d9a33a',arm=(.12,.4,1.15),arm2=(-.12,.4,1.15),beard=True,hair='#cfc6b8');nguoi((-1.4,10.2,0),rad(-58),1.15,'#d9a33a')
    voi((-7.0,18,0),rad(-60),1.5);nguoi((-4.9,16.9,0),rad(-60),1.4,'#efe4cc','#2f6f6a',top='khan');[nguoi((x,y,0),a,1.35,c,'#efe4cc',top=t) for x,y,a,c,t in((-1.6,20,-1,'#efe4cc','bui'),(.6,23,2,'#d9822c','bui'),(13,21,1.2,'#efe4cc','khan'),(11.3,17.5,1.4,'#c9452a','bui'))]
    co_(-12.5,24,0,8,3);co_(17.5,28,0,9,6);co_(-17,30,0,9,9);day(20,-58,'#ffcf92',5.0,.45,.28,'#f0d4a4',217,'#ffdfb4');light('AREA',(0,3,7),(4,12,2),420,'#ffdcae',4);cam((-.3,-4.3,3.4),(1.7,13,3.6),26)
# ---------- Trang từng người ----------
def shankara():
    """Bậc đá bên sông: nhà tu rất trẻ giảng cho học trò già hơn mình."""
    B=stone('bacda','#c9a87e','#9c7c56',.7,.9,.35,.04)
    for i in range(7): box(40,1.1,.34,B,(2,18.0-1.1*i,1.9-.3*i),bev=.03)
    box(40,10,2.1,B,(2,23.4,1.02));box(40,12,.3,B,(2,5.6,-.15));song(-60,60,24,120,1.0,'#5f8f96')
    nen=box(2.6,1.9,.3,mat('thamtu','#a8452a',.95),(4.4,11.6,.15),bev=.05);da(4.2,16.6,1.9,6.5,4.2,seed=4);thay((4.4,11.7,.3),rad(176),1.65,skin='#a8734c',arm=(.2,.5,.78),arm2=(-.14,.42,.7));sach((5.9,11.0,.35),.3,.8,6)
    for i,(x,y,t,c,b) in enumerate(((1.6,10.2,'bui','#efe4cc',1),(2.9,8.7,'troc','#d9822c',0),(6.9,9.0,'bui','#efe4cc',1),(8.0,10.9,'troc','#d9822c',0),(.6,12.3,'troc','#c9702a',0))): a=math.atan2(-(4.4-x),11.7-y);(nguoi((x,y,0),a,1.35,c,'#d9a33a',sit=True,beard=b,hair='#d8d0c4' if b else '#211713') if t=='bui' else thay((x,y,0),a,1.35))
    den2=mat('denthap','#c9875a',.9)
    for x,y,s in((-9,24,1.0),(14,24.5,1.2)): os=[box(3,3,2.4,den2,(0,0,1.2)),obj('sh',lathe('sh',smoothprof([(1.7,0),(1.75,1.2),(1.35,3),(.6,4.6),(.35,4.8)],6),den2,8,smooth=False),(0,0,2.4),(0,0,rad(22.5))),_s(.5,(0,0,7.2),den2,(1,1,.5)),obj('k',lathe('k',smoothprof([(.06,0),(.2,.2),(.01,.8)],5),mat('vangn','#dba33c',.25,1),14),(0,0,7.3)),box(1,.1,1.5,mat('toi','#2a1710',1),(0,-1.52,1))];grp((x,y,2.0),0,s,os)
    for x,y,a in((-6,34,.4),(8,42,-.5),(19,36,.2)): thuyen(x,y,1.1,1.3,a)
    phunu((-3.6,14.0,.7),rad(-120),1.35,'#2f7a6a');chum(-2.9,13.6,.7,.5);nguoi((-5.6,13.1,.4),rad(40),1.35,'#c9452a','#efe4cc');xa_nui('#b0a8a0');day(15,-48,'#ffc68c',5.0,.45,.27,'#f0d6b0',228,'#ffe0b8');light('AREA',(-1,2,7),(4,11,1),360,'#ffdcb0',4);cam((-.2,-3.9,3.7),(1.8,13,2.5),27)
def dan_veena(loc,rot,s):
    W=mat('dando','#7a3a1c',.35,0,Coat_Weight=.6);os=[tube([(-1.0,0,0),(1.0,0,0)],.045,W),_s(.24,(-.85,0,-.17),W),_s(.24,(.85,0,-.17),W)]+[tube([(-1,.02*k,.06),(1,.02*k,.06)],.004,mat('dayv','#f0dca0',.3,1)) for k in(-1,0,1)];return grp(loc,rot,s,os)
def abhinavagupta():
    """Vườn nho Kashmir: ông ngồi trong đình gỗ gảy đàn vīṇā, học trò quanh mình, núi tuyết sau lưng."""
    hf=ground('#8f9a4c','#6a7a36',.25,120,9);nuituyet(((-26,74,16,17),(-8,86,18,24),(12,80,16,19),(30,74,16,16)));song(-60,60,30,58,.0,'#6f98a8');G=mat('godinh','#7a4a2c',.6);T=mat('thamk','#9a2f2a',.95)
    box(6.4,4.6,.5,stone('nen','#b98f68','#8a6444',.8,.9,.3,.03),(4.2,13.0,.25),bev=.05);box(5.2,3.6,.06,T,(4.2,12.9,.53));box(4.6,3.0,.03,mat('thamk2','#d9a33a',.95),(4.2,12.9,.56));box(4.2,2.6,.03,T,(4.2,12.9,.58))
    for x in(1.3,7.1):
        for y in(11.1,15.0): tube([(x,y,.5),(x,y,4.0)],.13,G);_s(.22,(x,y,3.8),G,(1,1,.6))
    for y in(11.1,15.0): box(6.3,.2,.28,G,(4.2,y,4.05))
    obj('m',roof(8.2,6.4,1.7,mat('maig','#5f4636',.85),.3,.25),(4.2,13.0,4.15))
    L=mat('lanho','#7a9a3a',.6);N=mat('nho','#5a2a5a',.35);r=R(5);P=[(1.0+r.random()*6.4,11.0+r.gauss(0,.15),4.0+r.gauss(-.05,.18)) for _ in range(420)]+[(x+r.gauss(0,.13),11.0+r.gauss(0,.13),r.uniform(1,4)) for x in(1.3,7.1) for _ in range(150)];obj('l',leaves('l',P,.24,L))
    for x in(1.9,2.9,5.6,6.5): [_s(.06,(x+r.gauss(0,.07)*(1-k/20),11.0+r.gauss(0,.06),3.75-.033*k),N) for k in range(20)]
    nguoi((4.2,13.3,.6),rad(178),1.65,'#efe4cc','#b5322a',sit=True,beard=True,top='xoa',arm=(.40,.34,.78),arm2=(-.36,.34,.74),skin='#c08a62',quang=False);dan_veena((4.15,12.65,1.78),rad(-3),1.15)
    for i,(x,y,w,c) in enumerate(((1.8,11.9,0,'#efe4cc'),(6.7,12.0,1,'#2f7a8a'),(2.3,14.3,1,'#d98a3a'),(6.4,14.2,0,'#c9702a'))): a=math.atan2(-(4.2-x),13.2-y);(phunu if w else nguoi)((x,y,.6),a,1.35,c,sit=True)
    for i,(x,y) in enumerate(((1.0,8.6),(3.2,7.9),(6.0,8.1),(8.6,9.4))): nguoi((x,y,Hh(hf,x,y)),math.atan2(-(4.2-x),13-y),1.35,('#efe4cc','#d9822c','#c9b48a','#a8452a')[i],'#2f6f6a',sit=True)
    chinar(-6.5,17,7.5,3);chinar(12.6,18,7.5,5);chinar(-12,25,8,8);chinar(18.5,27,8,2);coday(hf,-13,17,2,24,9000,.18,lambda p:.9<p[0]<7.6 and 10.5<p[1]<15.5);day(26,-50,'#ffe0b0',4.8,.45,.28,'#dfe2e0',213,'#fff0d8');light('AREA',(1,4,6),(4,13,1.4),420,'#ffe4bc',4);cam((-.2,-4.0,3.5),(1.9,13,3.0),27)
def ramanuja():
    """Đứng trên lầu cổng đền, nói to cho mọi người phía dưới cùng nghe."""
    box(70,60,.3,stone('sandd','#c9a078','#9c7752',.4,.9,.35,.04),(0,30,-.15),bev=0);gopura(4.6,22,0,1.15,6);M=dagranit();wallm=box(16,1.2,4.4,M,(-8.8,23.5,2.2));box(16,1.2,4.4,M,(18,23.5,2.2));box(16.4,1.6,.3,M,(-8.8,23.5,4.5));box(16.4,1.6,.3,M,(18,23.5,4.5))
    box(7.5,1.7,.35,M,(4.6,18.6,4.1));[box(.4,1.2,4,M,(4.6+q*3.3,18.9,2)) for q in(-1,1)];rao(1.0,17.9,8.2,17.9,4.25,.8,'#a8784c');thay((4.6,18.4,4.25),rad(180),1.85,False,arm=(.62,.25,1.95),arm2=(-.62,.25,1.95),ao='#d98a2a',skin='#a8734c');tube([(5.95,18.5,4.25),(5.95,18.5,8.2)],.05,mat('gay','#7a4a2c',.7))
    light('SPOT',(1,8,9),(4.6,18.4,5.8),1100,'#ffe6b8',.25)
    r=R(6);C=('#efe4cc','#a8323a','#2f7a6a','#d9a33a','#c9702a','#5f4a7a','#c9b48a')
    for i in range(34):
        x,y=r.uniform(-4.5,12.5),r.uniform(7.6,14.8)
        if r.random()<.45: phunu((x,y,0),math.atan2(-(4.6-x),18-y),1.3*r.uniform(.9,1.08),r.choice(C),arm=(.07,.34,1.4) if i%3==0 else None,arm2=(-.07,.34,1.4) if i%3==0 else None)
        else: nguoi((x,y,0),math.atan2(-(4.6-x),18-y),1.35*r.uniform(.85,1.08),r.choice(C),r.choice(C),top=r.choice(('bui','khan','xoa')),arm=(.07,.34,1.45) if i%2==0 else None,arm2=(-.07,.34,1.45) if i%2==0 else None)
    co_(-9,19,0,9,3);co_(-12,27,0,10,5);co_(17,28,0,10,7);co_(15,18.5,0,8,9);day(24,-52,'#ffd69c',5.0,.45,.28,'#ecd8b0',219,'#ffe6c0');cam((-.4,-4.6,3.3),(2.0,14,4.6),26)
def sriharsha():
    """Triều đình Kannauj: nhà thơ kiêm nhà bẻ chữ, đĩa kẹo giữa sảnh, các nhà logic vò đầu."""
    F=stone('san','#c9a07c','#9a7250',.5,.35,.25,.02);box(44,34,.3,F,(3,15,-.15),bev=0);M=stone('cotda','#c98a5c','#96603c',.8,.8,.3,.03);G=mat('vangn','#dba33c',.25,1)
    for x in(-7,-1.5,9.5,15): obj('c',lathe('c',smoothprof([(.6,0),(.6,.35),(.36,.5),(.33,2.2),(.44,2.5),(.33,2.8),(.3,4.6),(.55,5),(.6,5.3)],5),M,16,smooth=False),(x,17.6,0))
    for i,x in enumerate((-4.25,4,12.25)): w=5.5 if i!=1 else 11;tube([(x+w/2*.92*math.cos(t),17.6,5.2+(1.5)*abs(math.sin(t))**.8) for t in np.linspace(0,math.pi,30)],.16,M)
    box(40,.6,1.6,M,(4,17.9,7.3));box(44,.3,10,mat('vachd','#a8553a',.9),(3,23,5),bev=0);V=mat('rem','#7a2436',.9);[tube([(x,22.5,7),(x+.1,22.4,3.5),(x,22.5,0)],.22,V) for x in np.linspace(-9,17,46) if not(1<x<7)]
    B=stone('nen','#b98f68','#8a6444',.8,.9,.3,.03);box(5,3.4,.5,B,(4,18.6,.25));box(2.6,1.5,.7,mat('goi2','#7a2436',.9),(4,19.0,.85),bev=.15);nguoi((4,18.8,1.2),rad(180),1.6,'#efe4cc','#c9452a',top='khan',sit=True,beard=True);tube([(4,19.9,.5),(4,19.9,5)],.05,G);obj('l',lathe('l',smoothprof([(.01,.6),(.7,.45),(1.5,0)],5),mat('long','#f0e0c0',.8),30),(4,19.6,4.7))
    nguoi((1.5,11.0,0),rad(-62),1.65,'#efe4cc','#d9a33a',arm=(.34,.5,1.35),arm2=(-.2,.34,1.1),top='bui',hair='#211713',beard=False)
    K=[mat('keo%d'%i,c,.5) for i,c in enumerate(('#f0c060','#e88a4a','#f6ead0','#c9585a'))];box(1.5,1.5,.5,mat('goxe2','#5a2a18',.55),(4.1,11.3,.25),bev=.06);obj('d',lathe('d',[(.01,.02),(.72,.04),(.82,.12),(.8,.12),(.7,.07),(.01,.05)],G,40),(4.1,11.3,.5));n=0
    for k in range(5):
        for j in range(max(1,10-2*k)): a=j*2*math.pi/max(1,10-2*k)+k*.3;q=.52-.12*k;_s(.14,(4.1+q*math.cos(a),11.3+q*math.sin(a),.68+.2*k),K[n%4]);n+=1
    for i,(x,y,c,h) in enumerate(((7.0,11.7,'#d9822c','#cfc6b8'),(8.4,10.2,'#efe4cc','#211713'),(7.6,13.7,'#c9b48a','#211713'),(9.9,12.0,'#a8452a','#8f8478'))): nguoi((x,y,0),math.atan2(-(1.5-x),11-y),1.5,c,'#efe4cc',sit=True,hair=h,beard=True,arm=((.13,.16,1.06),None,(.2,.5,.9),(.13,.16,1.06))[i],arm2=((-.13,.16,1.06),None,None,None)[i]);sach((x-.7,y-.3,.04),.5,.55,4)
    for i,(x,y,w) in enumerate(((-3.2,13.4,1),(-4.6,12.2,0),(-5.4,14.2,1),(-2.4,15.3,0))): (phunu if w else nguoi)((x,y,0),rad(-75),1.4,('#2f7a6a','#efe4cc','#a8323a','#d9a33a')[i],sit=True)
    light('AREA',(-5,1,9),(4,12,1),1500,'#ffe0b0',6);light('AREA',(12,5,8),(6,13,1),500,'#ffd0a0',5);light('AREA',(4,15,6),(4,18.8,1),260,'#ffe0b4',3);flat('#7a5a50',.5);cam((-.2,-3.8,3.7),(1.9,12.5,2.5),27)
def madhva():
    """Bờ biển Udupi: con thuyền mắc cạn vì sóng, nhà tu phất khăn gọi vào."""
    hf=lambda x,y:np.clip((12.5+.28*x+1.0*np.sin(x/4)-y)*.10,-1.4,1.0)+.12*(fbm(x/5,y/5,3)-.5)-.0;grid('cat',-60,60,-7,80,260,200,hf,stone('cat','#dcb884','#b8905c',.3,1,.3,.04));song(-120,120,6,220,-.02,'#2f7f88');FO=mat('bot','#f4f4ec',.6)
    r=R(4)
    for k in range(4): tube([(x,12.9+.28*x+1.0*math.sin(x/4)+1.5*k+.25*math.sin(x*1.3+k*2),.02+.05*k) for x in np.linspace(-26,30,150)],.07+.05*k,FO)
    W=mat('vothuyen','#6a3a20',.7);SA=mat('buom','#efe0c0',.9);os=[obj('v',mesh('v',[(x*1.0,y,z) for x in(0,) for y in(0,) for z in(0,)],[],W))] if False else []
    V=[];n=14
    for i in range(n+1):
        t=i/n*2-1;w=1.35*(1-abs(t)**2.6);h=1.0+1.1*abs(t)**2.4
        for q,zz in((-1,h),(-.75,.35*h),(0,0.0+.5*abs(t)**3),(.75,.35*h),(1,h)): V.append((q*w,t*4.6,zz))
    F=[(5*i+j,5*i+j+1,5*i+j+6,5*i+j+5) for i in range(n) for j in range(4)];o=obj('tv',mesh('tv',V,F,W));md=o.modifiers.new('s','SOLIDIFY');md.thickness=.12;os=[o,box(2.1,7,.08,W,(0,0,.95)),tube([(0,.4,.6),(0,.4,7.2)],.1,W),tube([(-.1,-2.6,6.0),(.1,3.6,7.0)],.07,W)]
    S=[(.02+.75*math.sin(math.pi*u)*math.sin(math.pi*(.15+.7*v)),-2.6+6.2*u*(1)-(1-v)*.3,1.7+(4.3+1.0*u)*v) for v in np.linspace(0,1,9) for u in np.linspace(0,1,11)];o=obj('b',mesh('b',S,[(11*i+j,11*i+j+1,11*i+j+12,11*i+j+11) for i in range(8) for j in range(10)],SA));o.modifiers.new('s','SOLIDIFY').thickness=.03;os.append(o);os+=[nguoi((.1,y,1.0),a,.95,c,top='khan') for y,a,c in((-2.2,2,'#efe4cc'),(1.8,1.2,'#a8452a'),(3.1,2.2,'#2f6f6a'))]
    e=grp((10.5,24.5,.1),rad(118),1.25,os);e.rotation_euler=(rad(5),rad(-9),rad(118))
    x,y=3.9,10.4;thay((x,y,Hh(hf,x,y)),rad(-32),1.75,False,arm=(.50,.34,1.95),arm2=(-.3,.3,1.0),ao='#d9822c',skin='#8a5a3c');C=mat('khanphat','#e8902c',.85);a=rad(-32);hx,hy=x+1.75*(.5*math.cos(a)-.34*math.sin(a)),y+1.75*(.5*math.sin(a)+.34*math.cos(a));V=[(hx+.16*i,hy+.05*i+.10*math.sin(i*.9),3.55+Hh(hf,x,y)+.30*math.sin(i*.55)+q*(.05+.035*i)) for i in range(14) for q in(-1,1)];obj('kh',mesh('kh',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(13)],C)).modifiers.new('s','SOLIDIFY').thickness=.02
    for i,(x,y) in enumerate(((1.3,10.3),(.2,9.2),(6.4,10.1),(7.6,9.3))): (thay((x,y,Hh(hf,x,y)),rad(-20+6*i),1.4,False) if i%2 else nguoi((x,y,Hh(hf,x,y)),rad(-25),1.4,'#efe4cc','#a8452a'))
    for x,y,h,s in((-7.5,9.5,9,3),(-5.5,7.6,7.5,5),(-10.5,11,10,7),(-9,5.5,8,2)): z=Hh(hf,x,y);P=mat('thandua','#8a6a4a',.9);b=1.6+.3*s%1;tube([(x+b*t*t,y,z+h*t) for t in np.linspace(0,1,10)],.16,P);L=mat('ladua','#5f8a3a',.55);[obj('l',leaves('l',[(x+b+u*2.6*math.cos(k*.7),y+u*2.6*math.sin(k*.7),z+h+.6*u-1.9*u*u+d) for u in np.linspace(.1,1,26) for d in(0,-.12)],.2,L)) for k in range(9)];[_s(.16,(x+b+.25*math.cos(k*2),y+.25*math.sin(k*2),z+h-.25),mat('dua','#a87a3a',.6)) for k in range(4)]
    thuyen(-2.2,8.2,Hh(hf,-2.2,8.2)+.05,1.2,1.2);day(17,-40,'#ffcf94',4.6,.7,.32,'#d8d4c4',223,'#ffe2bc');light('AREA',(-1,2,7),(4,10.5,1.6),420,'#ffe0b4',4);cam((-.3,-4.0,3.0),(1.9,13,2.8),26)
def tuongve(w,h,loc,seed=1):
    """Vách đất vẽ kiểu Mithilā: viền, hoa sen, cá, chim, mặt trời."""
    C=[mat('mv%d'%i,c,.9) for i,c in enumerate(('#b8321f','#1f4a5a','#e0a02a','#3f7a3a','#2a1a14'))];x,y,z=loc;box(w,.3,h,mat('vachdat','#ecd8b0',.95),(x,y,z+h/2),bev=0);yy=y-.17;r=R(seed)
    for zz in(.25,h-.3): [box(w,.03,.06,C[4],(x,yy,z+zz+d),bev=0) for d in(-.16,.16)];[_s(.10,(x-w/2+.2+.32*i,yy,z+zz),C[i%3],(1,.2,1)) for i in range(int(w/.32))]
    def hoa(cx,cz,q,c): [obj('p',lathe('p',sphere(q*.3,10),C[c],12),(cx+q*.62*math.cos(a),yy,cz+q*.62*math.sin(a)),(0,-a,0),(1.7,.12,.8)) for a in np.linspace(0,6.2832,11)[:-1]];_s(q*.26,(cx,yy-.02,cz),C[2],(1,.2,1));ring(cx,yy,cz,q*1.12,.02,C[4],rad(90))
    def ca(cx,cz,q,c): _s(q*.5,(cx,yy,cz),C[c],(1.5,.1,.6));obj('t',mesh('t',[(cx-q*.6,yy-.03,cz),(cx-q*1.15,yy-.03,cz+q*.36),(cx-q*1.15,yy-.03,cz-q*.36)],[(0,1,2)],C[c]));_s(q*.08,(cx+q*.45,yy-.04,cz+q*.06),C[4],(1,.5,1));[tube([(cx-q*.3+q*.2*k,yy-.05,cz-q*.2),(cx-q*.22+q*.2*k,yy-.05,cz),(cx-q*.3+q*.2*k,yy-.05,cz+q*.2)],.014,C[2]) for k in range(4)]
    return hoa,ca
def gangesha():
    """Trường nhà ở Mithilā: vách đất vẽ hoa cá, thầy viết sách lá, trò đọc thuộc lòng."""
    hf=ground('#a8804c','#86643a',.15,120,9);hoa,ca=tuongve(11.5,3.6,(5.2,16.5,0),3);hoa(1.6,2.0,.62,0);hoa(8.9,2.0,.62,0);ca(3.3,2.35,.55,1);ca(3.5,1.35,.45,3);ca(7.2,2.35,.55,1);ca(7.0,1.35,.45,3);hoa(5.25,1.95,.8,1);ca(.35,1.9,.4,0);ca(10.5,1.9,.4,0)
    K=mat('maira','#b08a4c',.95);obj('m',roof(14,6.5,2.2,K,.1,.2),(5.2,15.6,3.6));[tube([(x,13.0,0),(x,13.0,3.7)],.1,mat('goxe2','#5a2a18',.55)) for x in(-.9,11.3)];box(12.4,3.8,.3,stone('them','#b5854f','#8f653a',.6,1,.3,.03),(5.2,14.4,.12),bev=.06)
    nguoi((5.2,13.7,.28),rad(178),1.65,'#efe4cc','#c9452a',sit=True,beard=False,hair='#8f8478',arm=(.16,.44,.70),arm2=(-.16,.44,.66));sach((5.2,12.75,1.02),0,.75,4);box(1.5,.6,.5,mat('goxe2','#5a2a18',.55),(5.2,12.75,.5));den_(6.6,13.1,.28,1.4,60);[sach((3.3+.05*i,13.9,.34+.17*i),.1*i,.75,5,False) for i in range(5)]
    for i,(x,y) in enumerate(((2.2,11.2),(3.6,9.7),(5.5,9.3),(7.3,9.9),(8.6,11.4))): nguoi((x,y,0),math.atan2(-(5.2-x),13.5-y),1.3,('#efe4cc','#d9a33a','#efe4cc','#c9702a','#efe4cc')[i],'#a8452a' if i%2 else None,sit=True);sach((x+(5.2-x)*.16,y+.72,.05),0,.5,3)
    nguoi((-2.6,12.2,0),rad(-60),1.35,'#efe4cc','#2f6f6a',arm=(.15,.4,1.2));bo((-6.6,16,0),rad(-70),1.15,vang=False);tree(-5.6,20,0,7,3.6,'#4f7f34',6,.16,4,dens=3000);tree(14.8,18,0,7,3.4,'#4f7f34',6,.16,8,dens=2800);chum(-1.9,15.5,0,.9);chum(-2.9,15.9,0,.7);song(-40,-4,23,40,.02,'#5f8f86');leu(-13,27,0,1.2,.3);leu(-17,31,0,1.2,.8);[mesh_co for _ in()];[co_(x,y,0,h,s) for x,y,h,s in((-11,24,8,3),(-15,35,9,5))];xa_nui('#8fa89a');day(20,-54,'#ffd69c',4.9,.45,.28,'#e8dcb4',214,'#ffe6c0');light('AREA',(2,3,6),(5,13,1),520,'#ffe2b6',4);cam((-.2,-4.0,3.3),(2.0,13,2.3),27)
def lalla():
    """Bên hồ Kashmir mùa thu: người đàn bà tóc xoã vừa đi vừa hát, người đạo này đạo kia cùng nghe."""
    hf=ground('#a8884a','#86703a',.25,60,9);nuituyet(((-28,80,18,19),(-6,90,19,26),(16,84,17,20),(36,78,17,17)));song(-80,80,17.5,62,.0,'#5f8c9c');x,y=4.4,10.6
    nguoi((x,y,Hh(hf,x,y)),rad(150),1.65,'#e6dcc8',None,top='xoa',ao='#e6dcc8',skin='#c98f68',arm=(.48,.42,1.62),arm2=(-.34,.36,1.15),hair='#3a2c26')
    for i,(px,py,k,c,sit) in enumerate(((1.6,9.6,'n','#a8323a',1),(.3,11.0,'m','#efe8d8',0),(2.3,7.9,'t','#c9702a',1),(7.2,9.0,'m','#4f7a5a',1),(8.4,10.9,'n','#2f6f8a',0),(6.2,7.6,'b','#efe4cc',1),(-.9,9.3,'b','#d9a33a',0))): a=math.atan2(-(x-px),y-py);z=Hh(hf,px,py);(phunu((px,py,z),a,1.35,c,sit=sit) if k=='n' else nguoi((px,py,z),a,1.4,c,'#f4efe4',top='khan',ao=c,beard=True,sit=sit,skin='#c98f68') if k=='m' else nguoi((px,py,z),a,1.0 if k=='t' else 1.35,c,'#c9452a',sit=sit))
    # nhà gỗ mái nhọn nhiều tầng trên bờ và đền đá
    G=mat('gok','#7a4a2c',.7);T=mat('maik','#5f5a4a',.9)
    def nhago(px,py,s,n=3): z=0;os=[];[ (os.append(box(4.4-1.1*i,4.4-1.1*i,1.5,G,(0,0,2.25*i+.75))),os.append(obj('m',roof(6.2-1.3*i,6.2-1.3*i,1.1,T,.12,.06),(0,0,2.25*i+1.5)))) for i in range(n)];os+=[obj('c',lathe('c',[(.75,0),(.01,3.2)],T,8,smooth=False),(0,0,2.25*n+.2))];return grp((px,py,0),.2,s,os)
    nhago(-10.5,23,1.0);M=dagranit();os=[box(3.4,3.4,3,M,(0,0,1.5)),obj('m',lathe('m',[(2.7,0),(.1,2.3)],M,4,smooth=False),(0,0,3),(0,0,rad(45))),obj('m',lathe('m',[(1.6,0),(.05,1.7)],M,4,smooth=False),(0,0,4.5),(0,0,rad(45))),box(1,.1,1.9,mat('toi','#2a1710',1),(0,-1.72,1))];grp((14.5,22,0),-.2,1.2,os)
    chinar(-5.6,14.5,7.5,3,'#d0682a');chinar(11.4,15.2,7.5,5,'#c9522a');chinar(-15,18,8,8,'#d88a2a');chinar(20,20,8,2,'#d0682a');thuyen(3.5,25,.05,1.5,.3);thuyen(-4,31,.05,1.4,1.1);r=R(3);L=mat('larung','#c95a2a',.8);obj('l',leaves('l',[(r.uniform(-10,14),r.uniform(3,15),.06+Hh(hf,0,8)*0+.12) for _ in range(900)],.17,L))
    coday(hf,-14,18,2,16,5000,.16);day(19,-50,'#ffd098',4.9,.45,.28,'#e4dccc',217,'#ffe6c4');light('AREA',(0,2,7),(4.4,10.6,1.5),420,'#ffe2b8',4);cam((-.2,-3.9,3.1),(1.9,12,2.7),27)

# ---------- Tư tưởng ----------
def idea_shankara():
    """Trái: chạng vạng, người lùi lại trước con rắn. Phải: cùng lối đi ấy, có đèn, chỉ là sợi dây."""
    hf=ground('#8a7250','#63503a',.15,120,9);M=stone('tuongdat','#a8845c','#7f6040',.6,1,.4,.05);box(.5,13,3.6,M,(0,17.5,1.8),bev=.1)
    K=mat('ranbong','#1f2a1c',.4);V=mat('ranvan','#5a6a2a',.45);pts=[(-6.6+4.6*t+.0,10.0+.55*math.sin(t*9.5),.13+ (1.1*max(0,t-.82)/.18 if t>.82 else 0)) for t in np.linspace(0,1,80)];ran_(pts,.15,V);[_s(.157,pts[i],K,(.6,1.02,1.02)) for i in range(4,76,6)];hd=pts[-1];_s(.3,(hd[0]-.05,hd[1],hd[2]-.15),V,(.4,1.15,1.2));[_s(.03,(hd[0]+.12,hd[1]+q*.1,hd[2]+.05),emis('matran','#ffb040',3)) for q in(-1,1)];tube([(hd[0]+.16,hd[1],hd[2]),(hd[0]+.42,hd[1],hd[2]+.02)],.015,mat('luoi','#c9302a',.5))
    nguoi((-.95-.0,11.5,0),rad(118),1.5,'#efe4cc','#a8452a',arm=(.3,.35,1.75),arm2=(-.42,.1,1.7)).location.x=-1.5
    D=mat('daythung','#c9a468',.95);tube([(2.2+4.9*t,10.0+.55*math.sin(t*9.5),.12) for t in np.linspace(0,1,90)],.12,D);[tube([(2.2+4.9*t,10.0+.55*math.sin(t*9.5)-.1,.03),(2.2+4.9*t+.1,10.0+.55*math.sin(t*9.5),.245),(2.2+4.9*t+.2,10.0+.55*math.sin(t*9.5)+.1,.05)],.022,mat('daysoi','#8f6c3a',.95)) for t in np.linspace(.02,.96,34)]
    nguoi((4.8,11.9,0),rad(172),1.55,'#efe4cc','#d9a33a',arm=(.3,.52,1.1));p=(4.8-.3*1.55-.1,11.9-.52*1.55,1.72);den_(p[0],p[1],p[2],1.8,420);light('AREA',(5,7,5),(5,10.4,0),260,'#ffcf88',3)
    thay((8.8,12.9,0),rad(120),1.45,False,skin='#a8734c',arm=(.25,.5,1.25));da(-8.6,17,0,6.5,3.6,seed=6);leu(10.5,20,0,1.35,.3);leu(-4.4,24,0,1.3,1.2);co_(7,26,0,9,4);tree(13.5,17,0,6,2.6,'#4f6a3a',5,.15,8,dens=2000);r=R(3);blades([(r.choice((-1,1))*r.uniform(.6,11),r.uniform(13.4,18),0) for _ in range(900)],.55,mat('cokho','#8a8a4a',1),.4,.02,3);coday(hf,-15,15,1.5,7.0,4500,.16)
    starry('#3a3f66','#c9785a',.55,260,lo=16);light('AREA',(-7,0,11),(-4,11,0),620,'#9aa4dc',8);light('AREA',(-5,6,4),(-3.5,10,.3),330,'#b8c0f0',3);cam((0,-4.4,3.9),(.1,12,1.9),26)
def idea_abhinavagupta():
    """Viên pha lê nhận ánh sáng mà không biết; đứa bé chỉ và gọi tên; ý thức múa."""
    F=stone('sand','#5a4a5a','#42364a',.5,.3,.25,.03);box(60,44,.3,F,(0,18,-.15),bev=0);B=stone('nen','#b98f68','#8a6444',.8,.9,.3,.03)
    box(1.9,1.9,.9,B,(-7.0,11.8,.45),bev=.06);I=mat('phale','#e6f2ff',.02,0,Transmission_Weight=.92,IOR=1.45);V=[(0,0,0)]+[(.95*math.cos(a),.95*math.sin(a),1.1) for a in np.linspace(0,6.2832,7)[:-1]]+[(.75*math.cos(a),.75*math.sin(a),2.3) for a in np.linspace(0,6.2832,7)[:-1]]+[(0,0,3.1)];F_=[(0,1+(i+1)%6,1+i) for i in range(6)]+[(1+i,1+(i+1)%6,7+(i+1)%6,7+i) for i in range(6)]+[(7+i,7+(i+1)%6,13) for i in range(6)];obj('pl',mesh('pl',V,F_,I),(-7.0,11.8,.95));[box(.5,.5,.5,mat('mauvai%d'%i,c,.6),(-9.0+.8*i,14.2,.25+.0),(0,0,.4*i)) for i,c in enumerate(('#c9302a','#2f8a6a','#e0a02a','#2f5f9a'))];light('SPOT',(-9,8,8),(-7,11.8,2.2),900,'#fff0dc',.3)
    G=sang('nguoisang','#ffcf7a','#ffac48',.6);nguoi((-2.2,12.2,.1),rad(180),1.75,gio=G,sit=True,top='bupha');[ring(-2.2,12.2,.06,1.5+.55*i,.028,emis('vongs','#ffcf88',1.5)) for i in range(4)];light('POINT',(-2.2,11.0,2.2),(0,0,0),170,'#ffc470',.4)
    phunu((1.5,12.7,0),rad(-130),1.5,'#a8323a',arm=(.2,.4,1.1));nguoi((2.5,11.0,0),rad(-60),.95,'#d9a33a',arm=(.28,.62,1.5));tree(4.3,15.6,0,3.9,1.6,'#6f9a4a',5,.13,4,dens=1700);_s(.14,(4.0,13.0,2.9),mat('chimx','#3f8ac0',.5),(.8,1.7,.8));obj('c',mesh('c',[(4.0,13,2.95),(4.5,12.9,3.25),(4.2,13.2,2.95),(3.55,12.9,3.25),(3.8,13.2,2.95)],[(0,1,2),(0,3,4)],mat('chimx','#3f8ac0',.5)));bo((5.3,16.6,0),rad(100),.95,vang=False)
    box(3.4,3.0,.5,B,(8.0,12.4,.25),bev=.06);nataraja((8.0,12.6,.5),rad(180),1.5,mat('dongsang','#d99a48',.22,1,Emission_Color=hexc('#ff9a40'),Emission_Strength=.12));[ring(8.0,13.3,3.1,2.25+.5*i,.02,emis('rung%d'%i,'#ffb868',1.5-.35*i),rad(90)) for i in range(4)];light('POINT',(8.0,10.4,3.0),(0,0,0),260,'#ffb060',.5)
    starry('#231c3a','#5a3a5a',.5,420,lo=9);light('AREA',(-6,0,11),(-1,12,1),1000,'#d8c4e8',8);light('AREA',(5,1,10),(4,13,1),620,'#ffd8b0',7);cam((0,-4.4,3.7),(.2,12.5,2.3),26)
def idea_ramanuja():
    """Một dáng người lớn bằng ánh sáng, trong thân là núi, cây, muông thú và người."""
    box(160,100,.2,water('guong','#244a5a',.06,.25,.08),(0,46,-.1),bev=0);Q=mat('thanlon','#ffd890',.35,0,Alpha=.13,Emission_Color=hexc('#ffc060'),Emission_Strength=.45);S=6.6;X,Y=0,17.5;nguoi((X,Y,.1),rad(180),S,gio=Q,sit=True,top='troc');E=emis('vienlon','#ffd890',1.5)
    _s(.42,(X,Y-1.6,5.1),emis('tam','#fff0c0',3.5));light('POINT',(X,Y-2.6,5.1),(0,0,0),260,'#ffd890',.5);[ring(X,Y-1.6,5.1,.75+.42*i,.022,E,rad(90)) for i in range(3)]
    # thế giới trong thân
    C=stone('dao2','#8a9a4a','#5f7236',.8,1,.5,.07);obj('dao',lathe('dao',sphere(3.6,24,.16),C,44),(X,Y-3.1,.55),(0,0,0),(1.15,.55,1));mountain(X-1.2,Y-2.0,.8,1.5,2.3,stone('nuin','#8f9a8a','#5f6a5a',.8,1,.6,.08),3);mountain(X+.4,Y-1.9,.8,1.2,1.6,stone('nuin','#8f9a8a','#5f6a5a',.8,1,.6,.08),5);tree(X+2.3,Y-3.0,.95,2.2,1.1,'#5f8f3a',5,.12,3,dens=1100);tree(X-2.9,Y-3.1,.9,1.8,.9,'#6f9a3a',5,.12,6,dens=900)
    nguoi((X-.5,Y-4.1,.85),rad(170),.85,'#efe4cc','#a8452a');phunu((X+.35,Y-4.2,.85),rad(190),.82,'#2f7a6a');nguoi((X+1.0,Y-4.0,.85),rad(200),.55,'#d9a33a');bo((X-1.9,Y-4.0,.85),rad(100),.55,vang=False);nai((X+1.9,Y-4.0,.88),rad(-110),.55)
    for x,y,s in((-4.2,10.0,1.5),(-5.6,9.0,1.0),(4.9,9.6,1.3)): lasen(x,y,.03,.9*s,x);lasen(x+.9*s,y+.3,.03,.6*s,y)
    sen_(-4.2,10.0,.25,3.4,'#3f6fd0');sen_(4.9,9.6,.2,2.6,'#3f6fd0');sen_(-6.3,11.4,.2,2.0,'#3f6fd0')
    B=stone('nen','#b98f68','#8a6444',.8,.9,.3,.03);box(2.2,1.6,.3,B,(7.4,10.4,.1),bev=.05);thay((7.4,10.5,.25),rad(125),1.5,ao='#d98a2a',skin='#a8734c',arm=(.07,.36,1.0),arm2=(-.07,.36,1.0));box(1.8,1.3,.25,B,(-8.4,12.0,.08),bev=.05);phunu((-8.4,12.0,.2),rad(-120),1.4,'#a8323a',arm=(.07,.36,1.45),arm2=(-.07,.36,1.45));starry('#1f2c50','#8a5a5a',.55,480,lo=12);light('AREA',(-7,0,11),(-2,12,1),900,'#c8c4ec',8);light('AREA',(6,2,8),(3,12,1),420,'#ffd8a8',5);cam((0,-4.5,3.6),(0,13,4.0),26)
def idea_sriharsha():
    """Nắm vỏ ốc đoán bừa; sương tưởng là khói mà trên núi có lửa thật; tấm lưới vá mãi vẫn lọt cá."""
    hf=ground('#8a9a50','#677a38',.25,120,9)
    # đoán vỏ ốc
    nguoi((-8.7,11.7,0),rad(-82),1.5,'#efe4cc','#a8452a',arm=(.16,.62,1.32));nguoi((-6.0,11.7,0),rad(82),1.5,'#d9a33a','#2f6f6a',arm=(.14,.5,1.25),top='khan');box(1.5,1.2,.55,mat('goxe2','#5a2a18',.55),(-7.35,10.9,.27),bev=.05);r=R(5);O=mat('vooc','#f6ecd8',.3,0,Coat_Weight=.6);[(_s(.11,(-7.35+.28*(i%4)-.42,10.75+.28*(i//4),.63),O,(1,.75,.7)),) for i in range(5)];[ring(-7.35,11.5,2.9,.5,.03,emis('hoi','#fff0c8',1.2),rad(90))]
    # núi sương và lửa
    nui_khoi(1.2,33,0,11,10.5,5,'#5f7a4a',False);W=mat('suong','#f2f4f2',1,Alpha=.30);[_s(r.uniform(.9,1.9),(1.2+r.gauss(0,3.0),25.5+r.uniform(-1,1),5.2+r.gauss(0,.8)),W,(1.6,.8,.5)) for _ in range(30)];lua_(4.6,24.4,4.0,1.5,500);_s(.5,(4.6,24.0,3.85),stone('danui','#7f8a76','#5a6450',.8,1,.7,.1),(2,1,.5));nguoi((-.9,12.9,0),rad(-8),1.5,'#efe4cc','#c9452a',arm=(.3,.45,1.75));nguoi((.5,13.3,0),rad(8),1.45,'#c9b48a','#2f6f6a',hair='#cfc6b8')
    # lưới vá
    L=mat('luoid','#e8d8b0',.9);P=mat('coc','#6a4428',.8);x0,x1,zt=4.6,10.2,3.5;[tube([(x,11.4,0),(x,11.4,3.9)],.09,P) for x in(x0,x1)];tube([(x0,11.4,3.7),(x1,11.4,3.7)],.05,P);sag=lambda u:.5*math.sin(math.pi*u);holes=((.24,.35),(.52,.62),(.80,.30),(.62,.15));ok=lambda u,v:all((u-a)**2*2.4+(v-b)**2>.011 for a,b in holes)
    for i in range(25):
        for d in(-1,1):
            seg=[]
            for t in np.linspace(0,1,34):
                u=(i/24+d*.5*t);v=t
                if 0<=u<=1 and ok(u,v): seg.append((x0+(x1-x0)*u,11.4-.25*sag(u),.45+3.25*v-.0))
                else:
                    if len(seg)>1: tube(seg,.014,L)
                    seg=[]
            if len(seg)>1: tube(seg,.014,L)
    for k,(a,b) in enumerate(((.38,.48),(.68,.45),(.40,.80))): box(.62,.05,.55,mat('mieng%d'%k,('#c9452a','#2f6f8a','#d9a33a')[k],.9),(x0+(x1-x0)*a,11.10,.45+3.25*b),(0,.15*k,0),.03);[box(.16,.07,.025,mat('chi','#f6ecd8',.9),(x0+(x1-x0)*a+q*.3,11.05,.45+3.25*b+j*.16),bev=0) for q in(-1,1) for j in(-1,0,1)]
    C=mat('cabay','#e8823a',.35);[grp((x0+(x1-x0)*a,11.0-.5*(k%2),.45+3.25*b+.05),0,.95,[_s(.2,(0,0,0),C,(1.7,.6,.85)),obj('t',mesh('t',[(.28,0,0),(.62,0,.2),(.62,0,-.2)],[(0,1,2)],C)),_s(.03,(-.24,-.1,.04),mat('mat','#1b1512',.4))]) for k,(a,b) in enumerate(holes)]
    nguoi((3.7,10.3,0),rad(-62),1.5,'#efe4cc','#d9a33a',arm=(.3,.45,1.3),hair='#211713');nguoi((11.4,10.8,0),rad(75),1.5,'#a8452a','#efe4cc',arm=(.3,.5,1.5),beard=True,hair='#8f8478');tree(-12,17,0,6.5,3,'#4f7f34',5,.15,4,dens=2200);tree(13.5,17,0,6.5,3,'#4f7f34',5,.15,7,dens=2200);rung(56,26);coday(hf,-15,15,2,18,11000,.2);day(24,-54,'#ffdca6',4.8,.45,.28,'#e6dfc4',211,'#fff0d4');light('AREA',(0,1,9),(0,12,1.5),600,'#ffe8c4',7);cam((0,-4.6,3.6),(.2,13,2.9),26)
def idea_madhva():
    """Ba thứ không tan vào nhau: Thượng đế, linh hồn, vật. Năm lằn sáng ở giữa."""
    box(60,44,.3,stone('sandd','#a8805c','#7c5a3e',.4,.6,.3,.03),(0,18,-.15),bev=0);B=stone('nen','#b98f68','#8a6444',.8,.9,.3,.03);G=mat('vangn','#dba33c',.25,1)
    for i in range(4): box(5.0-.9*i,3.6-.6*i,.5,B,(0,17.6+.1*i,.25+.5*i),bev=.05)
    g=sang('thanh','#4f7fd8','#3f78ff',.35);e=nguoi((0,17.7,2.0),rad(180),2.1,gio=g,top='bupha',arm=(.2,.3,1.35),arm2=(-.2,.3,1.35));tube([(-.95,17.0,4.75),(.75,17.0,4.95)],.04,G);obj('q',lathe('q',[(.01,0),(1.25,0),(1.25,.04)],emis('quanglon','#ffdf9a',1.0),60),(0,18.3,5.6),(rad(90),0,0));[tube([(1.3*math.cos(a),18.3,5.6+1.3*math.sin(a)),(1.75*math.cos(a),18.3,5.6+1.75*math.sin(a))],.03,emis('tiaq','#ffdf9a',1.4)) for a in np.linspace(0,6.2832,25)[:-1]]
    def be(x,y): box(1.9,1.7,.7,B,(x,y,.35),bev=.05)
    be(-7.3,11.6);be(-3.7,11.0);nguoi((-7.3,11.6,.7),rad(190),1.5,'#efe4cc','#a8452a');phunu((-3.7,11.0,.7),rad(170),1.45,'#2f7a6a')
    be(3.7,11.0);be(7.3,11.6);chum(3.7,11.0,.7,.95);rocks([(7.3,11.6,1.0,.85)],'#8f9098','#5f606a')
    for x in(-3.7,-7.3,3.7,7.3): light('SPOT',(x*.9,6,8),(x,11.3,1.6),420,'#ffe4bc',.3)
    L=emis('lan','#fff2cc',5);ln=lambda p,q:tube([p,q],.035,L);ln((-5.5,10.7,.05),(-5.5,10.7,3.6));ln((0,10.2,.05),(0,10.2,1.9));ln((5.5,10.7,.05),(5.5,10.7,3.6));ln((-2.0,13.6,.05),(-2.0,13.6,4.0));ln((2.0,13.6,.05),(2.0,13.6,4.0))
    thay((.0,7.4,0),0,1.35,True,skin='#8a5a3c');M=dagranit();[obj('c',lathe('c',smoothprof([(.6,0),(.6,.3),(.4,.5),(.36,6),(.6,6.5)],5),M,12,smooth=False),(x,22,0)) for x in(-12,-7.5,7.5,12)];box(30,.8,1,M,(0,22,6.9));starry('#28223e','#a8604a',.55,300,lo=14);light('AREA',(-7,0,12),(-2,13,1),1000,'#e0c8d8',8);light('AREA',(5,1,11),(2,14,2),640,'#ffd6a8',7);cam((0,-4.4,4.0),(0,13,3.1),26)
def idea_gangesha():
    """Khói trên đỉnh, lửa dưới sườn; khỉ trên cành, không ở gốc. Vòng sáng ghi rõ phạm vi."""
    hf=ground('#8f9a4e','#6c7a38',.25,120,9);nui_khoi(-7.5,32,0,10,11.5,6,'#6a7f4a',True,1.1,.3);lua_(-5.6,23.2,2.9,1.5,520);_s(.6,(-5.6,22.9,2.7),stone('danui','#7f8a76','#5a6450',.8,1,.7,.1),(2,1,.5))
    V=emis('vongvang','#ffcf50',3.2);X=emis('vongxanh','#50d8ff',3.0);ring(-6.35,23.6,9.55,1.9,.085,X,rad(90));ring(-5.6,22.3,3.4,1.75,.085,V,rad(90))
    # cây và khỉ
    P=mat('thancay','#6a4a30',.95);x,y=5.6,13.4;tube([(x,y,0),(x+.1,y,1.6),(x-.1,y,3.3),(x+.2,y,5.2)],.42,P);tube([(x-.05,y,3.0),(x-1.5,y-.3,3.6),(x-3.1,y-.5,3.75)],.17,P);tube([(x,y,3.6),(x+1.5,y-.1,4.5),(x+2.7,y-.2,5.2)],.18,P);[tube([(x,y,.35),(x+.9*math.cos(a),y+.7*math.sin(a),.02)],.16,P) for a in np.linspace(0,6.28,7)[:-1]]
    r=R(6);L=mat('laxoai','#4f7f34',.55);PP=[]
    for cx,cy,cz,q in((x+.2,y,6.2,1.9),(x-1.7,y,5.7,1.3),(x+2.5,y,5.9,1.5),(x-3.2,y-.3,4.6,.7)):
        for _ in range(int(900*q)): a,b=r.uniform(0,6.28),math.acos(r.uniform(-1,1));u=q*r.uniform(.72,1.05);PP.append((cx+u*math.sin(b)*math.cos(a),cy+u*.85*math.sin(b)*math.sin(a),cz+u*.62*math.cos(b)))
    obj('l',leaves('l',PP,.2,L));[_s(.13,(x+dx,y-1.2,z),mat('xoai','#f0b030',.4),(.85,.85,1.15)) for dx,z in((1.6,5.0),(-.6,5.1),(2.9,5.1),(.6,5.2))]
    K=mat('khi','#8a6a4a',.95);KF=mat('khimat','#d9a888',.7);kx,ky,kz=x-2.0,y-.42,3.85;S=lambda q,l,sc=(1,1,1),m=K:_s(q,(kx+l[0],ky+l[1],kz+l[2]),m,sc);S(.3,(0,0,.28),(.9,.85,1.15));S(.22,(0,-.1,.75));S(.15,(0,-.25,.72),(1,.6,1.1),KF);[S(.08,(q*.21,-.05,.8),(.5,1,1),KF) for q in(-1,1)];[S(.022,(q*.055,-.345,.77),m=mat('mat','#1b1512',.4)) for q in(-1,1)];T=lambda p,w:tube([(kx+a,ky+b,kz+c) for a,b,c in p],w,K);[T([(q*.2,-.05,.45),(q*.38,-.25,.25),(q*.18,-.4,.12)],.065) for q in(-1,1)];[T([(q*.15,-.1,.1),(q*.34,-.3,.28),(q*.24,-.3,-.05)],.085) for q in(-1,1)];T([(0,.2,.1),(.1,.3,-.5),(.3,.25,-1.1),(.6,.2,-1.2),(.65,.2,-.9)],.045)
    ring(kx,ky-.5,kz+.35,1.05,.06,V,rad(90));ring(x,y,.55,1.15,.06,X,rad(0))
    nguoi((1.9,10.4,0),rad(-28),1.55,'#efe4cc','#c9452a',arm=(.3,.45,1.75),hair='#8f8478');nguoi((.5,10.0,0),rad(-18),1.3,'#d9a33a');nguoi((-3.0,11.0,0),rad(35),1.45,'#efe4cc','#2f6f6a',arm=(.28,.5,1.6))
    song(7.8,30,8,13.5,.02,'#5f93a0') if False else None;[(lasen(a,b,.03,.5,a)) for a,b in()];leu(13.5,23,0,1.4,.4);rung(58,26);tree(-14,18,0,6.5,3,'#5f8a3a',5,.15,5,dens=2000);coday(hf,-15,15,2,19,11000,.2);day(25,-52,'#ffdca4',4.8,.45,.28,'#e8e0c0',213,'#fff0d4');light('AREA',(2,2,8),(3,12,2.5),560,'#ffe8c2',6);cam((0,-4.6,3.5),(0,13,3.5),26)
def idea_lalla():
    """Những khung cửa lồng nhau đi vào trong; trong cùng là ngọn đèn và tấm gương."""
    F=stone('sanden','#6a564a','#4a3a34',.5,.35,.3,.03);box(30,60,.3,F,(0,26,-.15),bev=0);cs=('#8a6a50','#9a5f48','#a8553f','#b5603a','#c9783a')
    for i,c in enumerate(cs):
        M=stone('cua%d'%i,c,'#5a3a2c',.7,.9,.35,.04);y=10.5+3.1*i;w=4.0-.52*i;h=4.3-.35*i;W=13-1.2*i;H=8.6-.35*i;n=20;ar=[(w/2,0)]+[(w/2*math.cos(a),h-w/2*.0+w/2*1.15*math.sin(a)) for a in np.linspace(0,math.pi,n)]+[(-w/2,0)];k=len(ar);out=[]
        for(px,pz)in ar: out.append((W/2 if px>w/2*.999 and pz<=h else -W/2 if px<-w/2*.999 and pz<=h else px*W/w, pz if pz<=h and abs(px)>w/2*.999 else H))
        out[0]=(W/2,0);out[-1]=(-W/2,0);V=[(a,y,b) for a,b in ar+out]+[(a,y+.7,b) for a,b in ar+out];FF=[(j,j+1,k+j+1,k+j) for j in range(k-1)]+[(2*k+j,3*k+j,3*k+j+1,2*k+j+1) for j in range(k-1)]+[(j,2*k+j,2*k+j+1,j+1) for j in range(k-1)];obj('cua',mesh('cua',V,FF,M));tube([(a,y-.04,b) for a,b in ar],.09,mat('vangn','#dba33c',.25,1))
        light('POINT',(0,y+1.6,3.0),(0,0,0),22+34*i,'#ffb868',.3)
    Y=27.2;box(2.0,1.4,.8,mat('beden','#7a3a24',.6),(0,Y,.4),bev=.05);den_(0,Y-.1,.8,3.2,520);obj('g',lathe('g',[(.01,0),(1.15,0)],mat('guongdong','#f4ead4',.03,1),56),(0,Y+1.4,2.9),(rad(90),0,0));ring(0,Y+1.36,2.9,1.2,.08,mat('vangn','#dba33c',.25,1),rad(90));box(12,.3,8,mat('vachtrong','#b5603a',.9),(0,Y+1.9,4),bev=0)
    nguoi((.15,9.0,0),rad(4),1.55,'#e6dcc8',None,top='xoa',ao='#e6dcc8',hair='#3a2c26',skin='#c98f68',arm=(.24,.5,1.15));den_(.0,15.0,0,0.01,1) if False else None
    thay((-4.9,9.3,0),rad(-62),1.5,False,ao='#a8452a',c='#a8452a',top='xoa',beard=True,hair='#d8d0c4',arm=(.35,.6,1.35));S=stone('bui_','#9a948c','#6a645c',.8,1,.5,.06);rocks([(4.6,9.6,.1,.7),(5.5,10.0,0,.5)],'#9a948c','#6a645c');phunu((6.3,8.9,0),rad(70),1.4,'#4f6a8a',sit=True);r=R(3);[_s(.035,(r.gauss(0,1.5),r.uniform(12,26),r.uniform(.5,4)),emis('buisang','#ffd898',1.6)) for _ in range(60)]
    box(260,.2,90,mat('demngoai','#1f2438',1,Emission_Color=hexc('#2a3452'),Emission_Strength=.5),(0,44,10),bev=0);light('AREA',(-6,0,9),(-1,10,1.5),700,'#a8b0dc',7);light('AREA',(5,1,8),(2,10,1),300,'#c8b0c0',6);flat('#2a2a40',.6);cam((0,-4.6,3.7),(0,14,3.3),26)
if __name__=='__main__':
    for a in sys.argv[4:]:
        reset();random.seed(7);np.random.seed(7);t=time.time();globals()[a.replace('-','_')]();render(f'{HERE}/out/{a}.png',int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),{'idea-shankara':1.45,'idea-lalla':1.0,'idea-abhinavagupta':.85,'idea-ramanuja':1.15,'idea-madhva':.85,'sriharsha':.55}.get(a,.62),look='AgX - Punchy',bounces=8);print('DONE',a,round(time.time()-t),flush=True)
