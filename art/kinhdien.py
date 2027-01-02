"""Cảnh Ấn Độ thời kinh điển. python kinhdien.py RỘNG CAO SỐ_MẪU tên ... (cảnh tư tưởng mang tên idea_…)"""
from india import *
from india import day
YT='#b0481f';XAM='#9a8f84'
def voi(loc,rot=0,s=1,c='#6f6a68',sac=True,gio=None):
    """Voi, đầu về +y; sac: phủ vải thêu. gio: chất liệu phủ cả con."""
    M=gio or stone('voi'+c,c,'#57524f',1.6,.9,.3,.03);N=gio or mat('nga','#efe6d0',.3);K=gio or mat('mat','#1b1512',.4);S=lambda q,l,sc,r=(0,0,0),m=M:obj('o',lathe('o',sphere(q,22),m,32),l,r,sc);os=[S(.95,(0,-.1,2.0),(.9,1.5,1)),S(.72,(0,-.95,1.95),(1,1,1.05)),S(.68,(0,1.55,2.55),(.86,.95,1.05)),S(.34,(-.2,1.6,3.05),(1,1,.9)),S(.34,(.2,1.6,3.05),(1,1,.9))]
    os+=[tube([(0,2.0,2.5),(0,2.45,1.9),(0,2.5,1.15),(0,2.62,.6),(0,2.95,.55)],.17,M)]
    for q in(-1,1):
        os+=[S(.62,(q*.72,1.25,2.45),(.16,.85,1.1),(0,0,q*.5)),tube([(q*.28,2.05,2.15),(q*.36,2.5,1.85),(q*.34,2.95,1.95)],.06,N),S(.035,(q*.42,1.98,2.68),(1,1,1),m=K)]
        for y in(-.85,.75): os+=[tube([(q*.48,y,1.7),(q*.5,y+.03,.8),(q*.5,y,.05)],.25,M)]
    os.append(tube([(0,-1.65,2.2),(.05,-1.8,1.5),(0,-1.75,1.0)],.045,M))
    if sac and not gio:
        V=mat('vaivoi','#a8321f',.8);G=mat('vangn','#e0a63a',.25,1);os+=[obj('p',lathe('p',sphere(.98,20),V,36),(0,-.15,2.08),(0,0,0),(.92,.95,1)),tube([(.9*math.cos(t),-.15+.05*math.sin(t),2.08+1.0*math.sin(t)) for t in np.linspace(0,math.pi,20)],.05,G),box(1.0,1.1,.16,G,(0,-.15,3.1)),S(.1,(0,2.15,2.95),(1,.5,1.3),m=G)]
    return grp(loc,rot,s,os)
def thap(x,y,z,s=1,c='#b5683f',n=7):
    """Tháp gạch nhiều tầng kiểu Nālandā/Bodh Gaya."""
    M=stone('gacht'+c,c,'#8a4a2e',1.6,.95,.5,.05);K=mat('toi','#2a1710',1);os=[box(6.4,6.4,1.2,M,(0,0,.6)),box(5.4,5.4,2.4,M,(0,0,2.4))]
    for i in range(n):
        w=4.7*(1-i/(n+1.6));z0=3.6+i*1.05;os+=[box(w,w,.8,M,(0,0,z0+.4)),box(w+.3,w+.3,.24,M,(0,0,z0+.92))]
        for k in(-1,0,1): os.append(obj('n',mesh('n',[(.17*w*.5*math.cos(t),0,.5*math.sin(t)**.8 if 0<t<math.pi else 0) for t in np.linspace(0,math.pi,11)],[tuple(range(11))],K),(k*w*.3,-w/2-.02,z0+.14)))
    zz=3.6+n*1.05;os+=[obj('a',lathe('a',smoothprof([(.5,0),(.95,.3),(.5,.65),(.15,.9),(.1,1.9),(.01,2.0)],6),M,32),(0,0,zz))]
    for k in(-1,0,1): os.append(obj('n',mesh('n',[(.55*math.cos(t),0,1.5*math.sin(t)**.7 if 0<t<math.pi else 0) for t in np.linspace(0,math.pi,15)],[tuple(range(15))],K),(k*1.6,-2.72,1.5)))
    return grp((x,y,z),0,s,os)
def dayphong(x,y,z,L,rot=0,s=1,tang=2,c='#b9744a',den=None):
    """Dãy phòng tu viện: tường gạch, cửa vòm, hành lang cột đá."""
    M=stone('gachv'+c,c,'#945234',1.5,.95,.4,.04);P=stone('cotda','#d9b98c','#b8935f',1,.8,.3,.03);K=den or mat('toi','#2a1710',1);os=[box(L+.6,4.4,.5,P,(0,-.6,.25))];n=max(2,int(L/2.1))
    for t in range(tang):
        z0=.5+t*3.1;os+=[box(L,2.6,2.9,M,(0,.6,z0+1.45)),box(L+.5,4.2,.24,P,(0,-.3,z0+3.0))]
        for i in range(n):
            X=-L/2+(i+.5)*L/n;V=[(.5,0,0),(.5,0,1.35)]+[(.5*math.cos(a),0,1.35+.5*math.sin(a)) for a in np.linspace(.2,math.pi-.2,9)]+[(-.5,0,1.35),(-.5,0,0)];os+=[obj('cu',mesh('cu',V,[tuple(range(len(V)))],K),(X,-.73,z0+.02)),tube([(v[0]*1.12,-.76,z0+.02+v[2]*1.05) for v in V],.05,P)]
        for i in range(n+1): os.append(obj('c',lathe('c',[(.2,0),(.2,.25),(.13,.4),(.12,2.3),(.26,2.6),(.26,2.9)],P,18),(-L/2+i*L/n,-2.1,z0)))
    for i in range(int(L/.8)): os.append(box(.42,.3,.4,M,(-L/2+.4+i*.8,-2.2,.5+tang*3.1+.2)))
    return grp((x,y,z),rot,s,os)
def stupa(x,y,z,s=1,c='#efe6d4'):
    M=stone('stupa'+c,c,'#cfc0a4',.8,.9,.3,.03);G=mat('vangn','#e0a63a',.25,1);os=[obj('s',lathe('s',smoothprof([(3.6,0),(3.6,.9),(3.1,.95),(3.05,1.5),(2.9,2.6),(2.1,3.7),(1.0,4.25),(.01,4.35)],7),M,64),(0,0,0)),box(1.3,1.3,.7,M,(0,0,4.6)),box(1.6,1.6,.16,M,(0,0,5.0)),tube([(0,0,5),(0,0,7.2)],.06,G)]+[obj('l',lathe('l',[(.01,.12),(.75-.16*i,0),(.7-.16*i,-.03)],G,32),(0,0,5.5+.45*i)) for i in range(4)]
    return grp((x,y,z),0,s,os)
def sach(loc,rot=0,s=1,n=7,mo=True):
    """Sách lá cọ: các lá dài xâu dây, hai tấm gỗ kẹp."""
    L=mat('laco2','#e6cd92',.8);W=mat('bia','#7a2c1c',.5);I=mat('mucs','#3a2416',1);os=[box(1.5,.26,.035,W,(0,0,.02))]+[box(1.45,.23,.012,L,(.01*(i%2),.008*(i%3),.045+.016*i),bev=0) for i in range(n)];z=.05+.016*n
    os+=[box(1.25,.008,.003,I,(0,-.07+.045*k,z),bev=0) for k in range(4)] if mo else [box(1.5,.26,.035,W,(0,0,z+.02))];os.append(tube([(-.35,0,z+.02),(-.5,-.3,.03),(-.3,-.5,.02)],.008,mat('daysach','#b5452a',.9)));return grp(loc,rot,s,os)
def su(loc,rot=0,s=1,sit=False,i=0,**k):
    """Nhà sư."""
    c=('#b5401f','#c9702a','#a8481f','#d98a2b')[i%4];return nguoi(loc,rot,s,c,ao=c,top='troc',sit=sit,**k)
def den_(x,y,z,s=1,p=60):
    """Đèn dầu đất."""
    obj('d',lathe('d',smoothprof([(.01,0),(.09,.01),(.17,.08),(.15,.08),(.01,.04)],5),mat('datden','#a8522e',.7),24),(x,y,z),(0,0,0),s);obj('l',lathe('l',smoothprof([(.01,0),(.04,.06),(.025,.15),(.01,.26)],5),emis('luad','#ffc060',9),10),(x,y-.1*s,z+.07*s),(0,0,0),s);light('POINT',(x,y-.12*s,z+.35*s),(0,0,0),p,'#ffae5a',.12)
def sen_(x,y,z,s=1,c='#e88aa0',no=True):
    P=mat('sen'+c,c,.5);os=[]
    for k,(m,t,q) in enumerate(((9,1.05,.30),(8,.6,.26),(6,.25,.2)) if no else ((6,.12,.26),)):
        for i in range(m):
            a=i*6.283/m+k*.3;d=Vector((math.cos(a)*math.sin(t),math.sin(a)*math.sin(t),math.cos(t)));u=Vector((-math.sin(a),math.cos(a),0));os.append(obj('c',mesh('c',[(0,0,0),tuple(d*q*.55+u*.075),tuple(d*q),tuple(d*q*.55-u*.075)],[(0,1,2,3)],P)))
    return grp((x,y,z),0,s,os)
def lasen(x,y,z,q,seed=0): obj('ls',lathe('ls',[(.01,0),(q*.6,.015),(q,.05)],mat('lasen','#4f8a4a',.45),30),(x,y,z),(0,0,seed))
def nui_khoi(x,y,z,r_,h,seed,c='#5f7a4a',khoi=True,s=1,rong=.35):
    mountain(x,y,z,r_,h,mat('nuik'+c,c,1),seed)
    if khoi:
        r=R(seed);K=mat('khoin','#e6e0d8',1,Alpha=.16)
        for i in range(34): t=i/33;obj('k',lathe('k',sphere(rong*(.45+1.9*t),12),K,16),(x+s*2.2*t*t+r.gauss(0,.12)*rong,y,z+h*.93+s*5*t))
def xe(loc,rot=0,s=1,nguoi_=()):
    """Chiến xa bốn ngựa trắng."""
    W=mat('goxe2','#5a2a18',.55);C=mat('sonxe','#b0321f',.45);G=mat('vangn','#e0a63a',.25,1);os=[wheel(q*.98,0,.85,.85,G,16) for q in(-1,1)]+[tube([(-1,0,.85),(1,0,.85)],.06,W),box(1.6,1.9,.12,W,(0,0,1.02)),box(1.6,.1,.75,C,(0,.95,1.42)),box(1.7,.14,.08,G,(0,.95,1.82)),box(.08,1.9,.5,C,(-.78,0,1.3)),box(.08,1.9,.5,C,(.78,0,1.3)),tube([(0,.9,1.0),(0,2.2,1.25),(0,3.6,1.4)],.06,W),tube([(-1.5,3.3,1.5),(1.5,3.3,1.5)],.05,W)]
    os+=[tube([(.68,-.85,1),(.68,-.85,5.6)],.04,W),mesh_co(.68,-.85,5.5,'#e0862a')]
    for q in(-1.35,-.45,.45,1.35): os.append(ngua((q,2.9,0),0,1.02,'#ece6dc'))
    return grp(loc,rot,s,os+list(nguoi_))
def mesh_co(x,y,z,c,w=1.5,h=.8):
    n=12;V=[(x+w*i/n,y+.14*math.sin(i*.9),z-q*h*(1-.75*i/n)-.12*(i/n)) for i in range(n+1) for q in(0,1)];return obj('co',mesh('co',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],mat('cov'+c,c,.8),True))
def quan(x0,x1,y,hf,n,c,seed=1,voi_=2):
    """Hàng quân ở xa: người, giáo, cờ, voi."""
    r=R(seed);P=mat('giao','#4a3222',.8);I=mat('mui2','#cfd4d8',.3,1);B=mat('than'+c,c,.9);H=mat('da'+DA,DA,.5)
    for i in range(n):
        X=r.uniform(x0,x1);Y=y+r.uniform(0,7);z=Hh(hf,X,Y);obj('q',lathe('q',[(.01,0),(.2,0),(.22,.9),(.25,1.35),(.08,1.55),(.01,1.55)],B,10),(X,Y,z));obj('q',lathe('q',sphere(.13,8),H,10),(X,Y,z+1.68));tube([(X+.25,Y,z),(X+.25,Y,z+2.9)],.022,P)
        if i%7==0: tube([(X,Y,z),(X,Y,z+4.6)],.04,P);mesh_co(X,Y,z+4.5,c,1.6,.9)
    for i in range(voi_): X=x0+(i+.6)*(x1-x0)/voi_;voi((X,y-1,Hh(hf,X,y-1)),rad(r.uniform(150,210)),.95)
def hang(x,y,z,w=3.2,h=3.8,M=None,sau=1.0):
    """Cửa hang chạm đá kiểu Ajanta: vòm móng ngựa, cột, lòng tối có đèn."""
    M=M or stone('dahang','#a08a72','#75614e',1,.95,.4,.04);K=emis('longhang','#c9702a',sau*.35);os=[box(w+1.0,.6,h*.5,M,(0,0,h*.25)),box(w+1.4,.9,.35,M,(0,-.2,h*.52))];A=[(1.0*w*.42*math.cos(t)*(1.08 if .3<t<2.84 else .92),-.1,h*.56+h*.42*math.sin(t)) for t in np.linspace(-.25,math.pi+.25,27)]
    os+=[obj('v',mesh('v',A,[tuple(range(27))],K),(0,-.15,0)),tube([(a*1.1,-.35,h*.56+(b-h*.56)*1.08) for a,_,b in A],.2,M),tube([(a*1.32,-.2,h*.56+(b-h*.56)*1.2) for a,_,b in A],.12,M)]+[tube([(a*w,-.32,h*.56),(a*w,-.32,h*(.56+.36*math.cos(a*3)))],.05,M) for a in(-.22,0,.22)]
    os+=[obj('c',mesh('c',[(-.5,-.33,0),(.5,-.33,0),(.5,-.33,h*.4),(-.5,-.33,h*.4)],[(0,1,2,3)],mat('toi','#2a1710',1)))]+[obj('c',lathe('c',[(.24,0),(.24,.3),(.16,.45),(.16,h*.38),(.3,h*.46),(.3,h*.5)],M,20),(q*w*.34,-.5,0)) for q in(-1,1)];return grp((x,y,z),0,1,os)

# ---------- Mở đầu thời kỳ ----------
def courtyard():
    """Sân tu viện lớn: nhà sư, Bà-la-môn và khách xa tranh luận dưới tháp gạch."""
    hf=ground('#c08a5a','#a87448',.15,120,9);dayphong(-12.5,24,0,17,rad(28),1.15);dayphong(15.5,26,0,17,rad(-24),1.15);thap(2.6,38,0,1.5);stupa(-3.8,25,0,.62);stupa(10.5,30,0,.5)
    tree(8.6,16,0,7.8,3.9,'#5f8a3a',6,.15,5,dens=3000);B=stone('be','#cfa878','#a07c50',.8,.95,.3,.03);obj('be',lathe('be',[(.01,.45),(2.0,.45),(2.1,.35),(2.1,0)],B,48),(8.4,15.6,0))
    box(7.4,4.6,.12,mat('tham','#9a3320',.95),(3.5,10.6,.06),bev=0);box(7.0,4.2,.02,mat('tham2','#d9a04a',.95),(3.5,10.6,.13),bev=0);box(6.4,3.6,.02,mat('tham','#9a3320',.95),(3.5,10.6,.15),bev=0)
    su((1.6,10.8,.16),rad(-78),1.5,i=0,arm=(.14,.6,1.35));nguoi((5.2,10.9,.16),rad(80),1.5,'#efe4cc',SAF,'#211713',True,arm=(.32,.5,1.25))
    for i,(x,y) in enumerate(((.2,8.4),(1.9,7.7),(4.9,7.6),(6.7,8.5),(8.0,10.2),(-.9,10.4),(-.4,12.6),(7.5,12.4),(3.4,13.6),(5.2,13.5),(1.6,13.4))):
        a=math.atan2(-(3.4-x),10.8-y);z=.16 if 0<x<7 and 8.4<y<12.8 else 0
        if i%3==2: nguoi((x,y,z),a,1.2,('#efe4cc','#3f6b5c')[i%2],(TER,'#5a4a7a')[i%2],beard=i%2==0,sit=True,top='khan' if i==2 else 'bui')
        else: su((x,y,z),a,1.2,True,i)
    sach((3.3,9.5,.18),.1,1.1);sach((4.3,9.9,.18),-.5,1,mo=False)
    for i,(x,y,a) in enumerate(((-5.5,15.5,-60),(-6.6,16.1,-70),(-1.5,19,160),(12.4,18.6,120),(13.4,18.1,110),(4.6,21.5,175))): su((x,y,0),rad(a),1.25,i=i)
    voi((-7.0,20.5,0),rad(-60),.95);[co_(x,y,0,h,int(h*3+x)) for x,y,h in((-16,17,8),(-9,34,10),(17,19,9),(20,36,11))];xa_nui('#8fa8a8');rung(75);light('AREA',(-3,2,9),(3,11,1),500,'#ffe0b0',6)
    day(20,-58,'#ffcf96',5.0,.48,.27,'#ecd2a8',317,'#ffe0b8');cam((-.3,-4.6,4.7),(1.4,14,3.1),26)
# ---------- Trang từng người ----------
def gita():
    """Giữa hai đạo quân: Arjuna buông cung ngồi xuống, Kṛṣṇa quay lại nói."""
    hf=ground('#b08a4e','#8f7a3c',.7,140,10,near=14);quan(-32,-2,30,hf,70,'#3a5a7a',2,3);quan(10,36,31,hf,60,'#a8321f',5,2)
    A=nguoi((.1,-.45,1.08),rad(15),1.12,'#efe4cc','#3a5a7a','#211713',sit=True,top='khan',arm=(.12,.30,.55),arm2=(-.05,.32,.95));K=nguoi((-.05,.62,1.08),rad(160),1.16,'#e8b030','#e8b030','#1a1420',top='khan',arm=(.3,.5,1.35),skin='#3f6f9a')
    xe((4.6,11.2,0),rad(-62),1.35,(A,K));G=mat('vangn','#e0a63a',.25,1);tube([(1.2+2.5*t,8.3+.5*math.sin(math.pi*t),.08) for t in np.linspace(0,1,20)],.045,G);tube([(1.2,8.3,.08),(3.7,8.3,.08)],.01,mat('daycung','#efe6d0',.6));[tube([(1.4+i*.3,7.5+.12*i,.06),(2.8+i*.3,7.8+.1*i,.06)],.016,mat('ten','#6a4428',.7)) for i in range(4)]
    r=R(4)
    for i in range(18): X,Y=r.uniform(-16,18),r.uniform(20,28);obj('b',lathe('b',sphere(r.uniform(.8,1.8),12),mat('buib','#d8b888',1,Alpha=.13),16),(X,Y,.8),(0,0,0),(1.7,1,.7))
    coday(hf,-16,18,4,28,11000,.24,lambda p:math.hypot(p[0]-4.6,p[1]-10)<3.4);xa_nui('#8f98a8');light('AREA',(-2,2,8),(4,11,2),700,'#ffd8a8',5);day(11,-70,'#ffb870',5.4,.55,.27,'#f0c48c',251,'#ffd09a');cam((-.3,-4.4,3.9),(1.7,12,2.8),27)
def nagarjuna():
    """Bên hồ dưới chân núi: nhà sư đọc sách lá, rắn thần từ nước trồi lên dâng sách."""
    hf=lambda x,y:np.where(y<11.5+.16*x,.5*(fbm(x/7,y/7,5)-.5)+.1,0)-np.clip((y-10.5-.16*x)/3,0,1)*1.1+np.clip((y-27)/8,0,1)*2.6;grid('dat',-90,90,-7,150,300,300,hf,stone('dat','#7f8f46','#62702f',.25,1,.5,.12));song(-120,120,8,34,-.38,'#3f7f86')
    z=Hh(hf,3.2,8.8);B=stone('be','#a8957c','#7a6850',1,.95,.5,.05);obj('be',lathe('be',sphere(1.6,20,.3),B,44,lambda t,q:1+.06*math.sin(3*t)),(3.0,8.8,z));su((3.0,8.9,z+.42),rad(-50),1.6,True,0,arm=(.16,.5,.85),arm2=(-.12,.5,.85));sach((3.75,9.55,z+1.02),rad(-50),.75,5)
    V=mat('naga','#2f6f5a',.3);G=mat('vangn','#e0a63a',.25,1)
    X,Y=8.3,15.0;tube([(X+1.9*math.cos(t)*(1-.08*t),Y+.9*math.sin(t),-.25+.11*t) for t in np.linspace(0,11,80)],.3,V);tube([(X+.4,Y,1.0),(X+.1,Y-.1,2.1),(X,Y-.1,3.2),(X,Y-.3,4.2)],.32,V)
    for k in range(-3,4): a=k*.36;tip=(X+1.5*math.sin(a),Y-.5,4.0+1.45*math.cos(a));tube([(X,Y-.2,3.5),(X+.8*math.sin(a),Y-.3,3.9+.7*math.cos(a)),tip],.17,V);obj('d',lathe('d',sphere(.2,12),V,18),tip,(0,0,0),(1,1.5,.9));[obj('m',lathe('m',sphere(.035,8),G,10),(tip[0]+q*.09,tip[1]-.25,tip[2]+.06)) for q in(-1,1)]
    sach((X-.1,Y-1.0,2.75),0,1.25,9,False);[ring(X-.1,Y-1,2.75,.95+.14*k,.014,emis('hao','#ffdf9a',1.4),rad(90)) for k in range(2)];light('POINT',(X-.3,Y-1.8,3.2),(0,0,0),160,'#ffd890',.4)
    r=R(3)
    for i in range(26): x,y=r.uniform(-9,14),r.uniform(13.5,24);lasen(x,y,-.33,r.uniform(.3,.6),i);(i%3==0 and sen_(x+.2,y,-.25,r.uniform(.9,1.4)))
    stupa(-4.5,34,1.9,1.0);stupa(2.5,40,2.3,.65);dayphong(13,40,2.2,13,rad(-14),.95,1);da(-5.2,13.0,-.1,6.6,4.2,'#5f8a3c',3,14,2600)
    for x,y,q,h,s in((-26,70,22,11,3),(6,80,26,14,6),(36,72,22,10,9)): mountain(x,y,0,q,h,mat('nuigan','#7f9a72',1),s)
    coday(hf,-14,13,2,11,12000,.28,lambda p:math.hypot(p[0]-3,p[1]-8.8)<1.7);xa_nui('#8fa8a8');day(22,-50,'#ffd6a0',4.8,.5,.27,'#e6d8b4',207,'#ffe6c4');cam((-.2,-3.9,3.9),(1.8,12,2.35),27)
def nyaya():
    """Cuộc tranh luận có trọng tài, sau lưng là ngọn núi bốc khói."""
    hf=ground('#9a8f4c','#7f7a38',.5,130,12,near=18);F=stone('san','#c9a070','#a87c4c',.5,.8,.3,.03);box(15,9.5,.45,F,(4.0,12,.1),bev=.05);P=mat('cotd','#8f3a22',.5);G=mat('vangn','#e0a63a',.25,1)
    for x in(-2.6,10.8):
        for y in(9.0,15.6): obj('c',lathe('c',smoothprof([(.34,0),(.34,.3),(.19,.5),(.18,4.2),(.34,4.6),(.34,4.8)],5),P,26),(x,y,.3))
    T=mat('maitranh','#b08a4e',1);obj('mai',roof(16.5,10.5,2.1,T,.5,.1),(4.6,12.3,5.1));box(14.2,.3,.34,P,(4.1,9.0,5.0));box(14.2,.3,.34,P,(4.1,15.6,5.0));box(.3,7,.34,P,(-2.6,12.3,5.0));box(.3,7,.34,P,(10.8,12.3,5.0))
    box(2.1,1.5,.5,stone('be','#d8b07c','#b58a58',.8,.9,.3,.03),(4.2,13.9,.58));nguoi((4.2,13.9,.85),rad(180),1.5,'#f4ead4','#a8321f','#e6e0d4',True,True,arm=(.07,.42,.9))
    nguoi((1.0,11.2,.32),rad(-82),1.5,'#efe4cc',SAF,'#3a2a20',True,arm=(.16,.6,1.38));su((7.5,11.3,.32),rad(82),1.5,i=0,arm=(.28,.5,1.1))
    # cái cân
    x,y=4.2,10.4;tube([(x,y,.3),(x,y,1.9)],.045,G);obj('d',lathe('d',[(.01,.1),(.34,.06),(.38,0)],G,30),(x,y,.33));tube([(x-.85,y,1.76),(x,y,1.9),(x+.85,y,2.0)],.03,G)
    for q,zt in((-1,1.76),(1,2.0)): obj('p',lathe('p',smoothprof([(.01,0),(.2,.03),(.3,.12),(.28,.12),(.01,.04)],5),G,28),(x+q*.85,y,zt-.85));[tube([(x+q*.85,y,zt),(x+q*.85+.28*math.cos(a),y+.28*math.sin(a),zt-.73)],.008,G) for a in(0,2.09,4.19)]
    obj('v',lathe('v',sphere(.12,12),G,16),(x-.85,y,.98));box(.16,.16,.16,mat('qua','#4a4a50',.4,1),(x+.85,y,1.25))
    for i,(X,Y) in enumerate(((-1.4,9.5),(-1.6,13.2),(.6,14.6),(7.8,14.6),(9.8,13),(9.9,9.8),(2.0,8.0),(6.6,8.0))):
        a=math.atan2(-(4.2-X),11.3-Y);(su((X,Y,.32),a,1.2,True,i) if X>5 else nguoi((X,Y,.32),a,1.2,('#efe4cc','#e0c48a')[i%2],(TER,'#3f6b5c','#5a4a7a')[i%3],beard=i%2==0,sit=True,top=('bui','xoa')[i%2]))
    nui_khoi(-12.5,40,0,11,10.5,4,'#6a7f3c',True,1.0,.9);mountain(22,62,0,20,8,mat('nuigan3','#76863f',1),8);tree(-11.5,17,0,6.5,3.0,'#5f8a3c',6,.15,5,dens=2400);[co_(a,b,0,h,int(h+a+30)) for a,b,h in((15,20,9),(13,26,10),(-16,27,9))]
    coday(hf,-17,18,2,30,12000,.26,lambda p:-4<p[0]<12 and p[1]>6.6);xa_nui('#8fa8a8');rung(75);light('AREA',(2,1,6),(4.2,12,1),650,'#ffe0b0',6);day(26,-42,'#ffd8a4',4.6,.5,.3,'#ecd6ae',291,'#ffe6c4');cam((-.4,-4.2,3.7),(2.0,12.5,2.8),27)
def patanjali():
    """Ngồi vững và thoải mái bên mặt hồ phẳng lúc rạng đông."""
    hf=lambda x,y:np.where(y<10,.35*(fbm(x/6,y/6,5)-.5),0)-np.clip((y-9.5)/3,0,1)*1.2+np.clip((y-60)/20,0,1)*4;grid('dat',-90,90,-7,150,280,280,hf,stone('dat','#6f7a4a','#545f36',.25,1,.5,.12));song(-140,140,8,75,-.4,'#5f8fa0')
    M=stone('dab','#8f857c','#625a54',1,.95,.5,.05);obj('da',lathe('da',sphere(2.0,22,.34),M,48,lambda t,z:1+.06*math.sin(3*t+1)+.03*math.sin(7*t)),(5.0,10.2,0));box(1.7,1.4,.05,mat('cokusa','#a8b05a',.95),(5.0,10.1,.68),bev=0)
    nguoi((5.0,10.1,.7),rad(172),1.75,'#efe4cc',SAF,'#3a2a20',True,True,top='bui',arm=(.50,.30,.32),arm2=(-.50,.30,.32))
    chum(7.1,9.0,0,.55,'#b5592f');sach((3.3,8.5,.2),.3,.95,6);r=R(6)
    for i in range(34): x,y=r.uniform(-12,16),r.uniform(12.5,30);lasen(x,y,-.35,r.uniform(.28,.62),i);(i%3==0 and sen_(x+.25,y,-.28,r.uniform(.9,1.5),'#f0a0b0' if i%2 else '#f6e6e0'))
    sn=snowy('tuyet',line=9);[mountain(x,y,-2,q,h,sn,s) for x,y,q,h,s in((-52,140,44,26,2),(-22,128,36,30,12),(6,140,44,34,5),(34,130,36,27,9),(62,140,44,25,14))];[mountain(x,y,-1,q,h,mat('nuigan2','#6f8378',1),s) for x,y,q,h,s in((-30,84,24,10,3),(0,90,24,8,7),(32,86,26,12,4))]
    da(-6.5,12.2,0,7.6,4.6,'#55803a',9,18,3000);G=mat('coM','#6f8f3a',.8,0);blades([(x,y,-.3) for x,y in((r.uniform(-3,2),r.uniform(11,13)) for _ in range(160))]+[(r.uniform(8.5,12),r.uniform(11,13),-.3) for _ in range(160)],1.5,G,.25,.025,3)
    [tree(x,y,1,h,3.2,'#5f7f4a',6,.17,int(x+50),dens=1100) for x,y,h in((-24,66,7),(-14,68,8),(18,67,8),(27,66,7))];coday(hf,-14,14,2,10,8000,.24,lambda p:math.hypot(p[0]-5,p[1]-10)<2.2)
    day(8,-28,'#ffb27a',4.6,.5,.27,'#f4cfae',199,'#ffd2ac');cam((-.3,-3.9,3.0),(1.9,12,2.7),27)
def vasubandhu():
    """Hẻm núi Ajanta: các hang chạm trong vách đá, hai anh em nói chuyện trên lối đi."""
    M=stone('vach','#a88a6c','#75593f',.35,1,.9,.14);hv=lambda x,y:np.clip((y-20-1.6*np.sin(x/9)+.05*x)/1.5,0,1)*9+np.clip((y-27)/7,0,1)*6+1.1*(fbm(x/3.4,y/1.6,5)-.5)*np.clip((y-17)/3,0,1);grid('vach',-50,50,8,60,420,300,hv,M)
    hf=ground('#8a8a48','#6c7036',.5,60,8,near=8);D=stone('dahang','#b5977a','#86694f',1,.95,.4,.04)
    for i,(x,w,h) in enumerate(((-10.5,3.0,4.4),(-4.6,3.6,5.2),(2.0,4.4,6.4),(8.9,3.6,5.2),(15.0,3.0,4.6))): y=19.2+1.6*math.sin(x/9)-.05*x;hang(x,y,.35,w,h,D,1.3);light('POINT',(x,y-2.2,1.8),(0,0,0),90,'#ffb060',.3)
    box(44,4.6,.5,D,(2,16.6,.1),bev=.05)
    su((4.3,10.6,0),rad(100),1.55,i=0,arm=(.26,.5,1.15));su((2.2,10.9,0),rad(-85),1.55,i=3,arm=(.12,.45,1.05));sach((3.1,10.9,1.55),rad(8),.55,5)
    for i,(x,y,a) in enumerate(((-3.0,15.6,-60),(9.6,15.8,70),(10.6,16.3,90),(-9,15.4,20))): su((x,y,.35),rad(a),1.2,i=i+1)
    nguoi((-4.4,12.2,0),rad(-40),1.3,'#efe4cc',TER,'#211713',False,top='khan',arm=(.2,.55,1.3));C=mat('chen','#c9793f',.5);[obj('m',lathe('m',smoothprof([(.01,0),(.1,.01),(.14,.1),(.01,.08)],5),C,18),(-3.2+.35*i,11.4+.1*(i%2),0)) or obj('mm',lathe('mm',[(.01,.085),(.12,.085)],mat('mau'+c,c,.6),16),(-3.2+.35*i,11.4+.1*(i%2),0)) for i,c in enumerate(('#b5401f','#e0a63a','#2f6f6a','#3a5a9a'))]
    for x,y,h in((-13,12,7),(12.5,12.4,6.5),(-17,16,8)): tree(x,y,0,h,3.0,'#6f9440',6,.15,int(h*5+x+40),dens=1900)
    r=R(7);[tree(x,30+r.uniform(-1,2),11+r.uniform(0,2),r.uniform(3,5),1.9,'#7a9a48',5,.15,int(x+60),dens=800) for x in range(-26,30,5)]
    coday(hf,-15,16,2,14,13000,.28,lambda p:1<p[0]<5.6 and 9.4<p[1]<12);light('AREA',(-4,0,10),(3,12,1),600,'#ffdcae',6);day(30,-48,'#ffd6a0',5.0,.5,.3,'#e6d6b4',231,'#ffe6c8');cam((-.3,-4.0,3.6),(1.9,13,3.1),27)
def dignaga():
    """Trong cửa hang trên núi: viết câu kệ mở đầu lên vách đá, bên dưới là đồng bằng."""
    M=stone('vachd','#8f7a68','#5f4c3e',.45,1,.9,.14);r=R(3)
    for sgn,x0 in((1,10.2),(-1,-6.6)):
        hv=lambda u,v:1.5*(fbm(u/2.6+x0,v/2.6,5)-.5);V=[];F=[];N=90
        for j in range(N):
            for i in range(N): u=i/(N-1)*22-4;v=j/(N-1)*13-1;V.append((x0-sgn*(.055*v*v*.9+float(hv(np.array(u),np.array(v)))) if sgn>0 else x0+(.05*v*v+float(hv(np.array(u),np.array(v)))),u,v))
        for j in range(N-1):
            for i in range(N-1): a=j*N+i;F.append((a,a+1,a+N+1,a+N))
        obj('hv',mesh('hv',V,F,M,True))
    hf=lambda x,y:np.where(y<15,.35*(fbm(x/4,y/4,5)-.5),0)-np.clip((y-15)/3,0,1)*9;grid('dat',-90,90,-7,160,300,300,hf,stone('dat','#8a6f58','#665040',.5,1,.6,.1));grid('db',-120,120,20,170,120,120,lambda x,y:-8.6+2.2*(fbm(x/22,y/22,4)-.5),stone('db','#7f9450','#64783c',.12,1,.4,.1))
    K=stone('daviet','#a89078','#8a725c',.8,.95,.25,.02);box(4.4,.7,4.0,K,(5.6,13.0,1.9),(0,0,rad(-16)),.25);I=mat('phan','#f4ecd8',.9);rr=R(9)
    for L in range(4):
        for k in range(9 if L<3 else 4):
            u=-1.6+k*.36;z=3.1-.5*L;c,s_=math.cos(rad(-16)),math.sin(rad(-16));pt=lambda a,b:(5.6+(u+a)*c+.38*s_,13.0+(u+a)*s_-.38*c,z+b);tube([pt(-.14,.12),pt(.14,.12)],.016,I);tube([pt(.04,.12),pt(.05,-.1)],.016,I);tube([pt(-.1,.05),pt(-.1+rr.uniform(0,.1),-.08*rr.random()),pt(.04,rr.uniform(-.05,.08))],.014,I)
    su((6.3,11.0,0),rad(8),1.6,i=0,arm=(.3,.62,1.25));tube([(6.9,12.0,2.0),(7.0,12.2,2.15)],.03,I);den_(3.4,11.3,.1,1.5,130);den_(8.1,11.2,.1,1.3,110);sach((4.0,9.5,.12),.25,1.1);sach((2.9,9.2,.1),-.35,1,mo=False);chum(8.3,9.8,0,.6,'#a8522e');box(1.9,1.3,.05,mat('chieu','#c9a35c',.95),(1.1,9.4,.08),(0,0,.2),0)
    for i in range(26): x=-30+i*2.5+r.uniform(-1,1);tree(x,48+r.uniform(-6,16),-8.6,r.uniform(4,7),2.6,'#6f9040',5,.3,i,dens=420)
    thap(-9,66,-8.5,1.3);stupa(2,60,-8.5,.8);xa_nui('#8fa0a8');light('AREA',(-1,1,7),(5.5,12.5,2),520,'#ffcf98',4);day(13,-35,'#ffc27c',4.8,.5,.3,'#f0cf9a',223,'#ffd8a4');cam((.2,-3.6,3.1),(1.6,12,2.3),27)
def dharmakirti():
    """Đêm ở Nālandā: nhà sư giữa hàng đèn, sân trường và tháp gạch phía sau."""
    hf=ground('#5f5048','#4a3e3a',.15,120,9);sm=emis('cuasang','#ff9a3a',.55);dayphong(-11,23,0,15,rad(26),1.15,den=sm);dayphong(15,25,0,15,rad(-26),1.15,den=sm);thap(1.0,36,0,1.35,'#9a5a3c')
    box(3.2,2.2,.45,stone('be','#a88460','#80603f',.8,.95,.3,.03),(5.0,11.0,.22),bev=.05);su((5.0,11.2,.46),rad(168),1.7,True,0,arm=(.2,.5,.72),arm2=(-.14,.44,.66));box(1.5,.6,.34,mat('goxe2','#5a2a18',.55),(5.0,10.2,.62));sach((5.0,10.2,.8),0,.9,6);den_(6.05,10.3,.46,1.5,130)
    for i,(x,y) in enumerate(((1.4,9.4),(.4,11.6),(2.2,13.2),(8.2,13.4),(9.6,11.4),(8.6,9.2))): su((x,y,0),math.atan2(-(5-x),11-y),1.25,True,i);den_(x+(.55 if x<5 else -.55),y-.45,.02,1.0,34)
    for i in range(9): den_(-5+i*.95-.02*i*i,15.4+.55*i,.03,1.1,22)
    su((-3.6,13.3,0),rad(-70),1.3,i=3,arm=(.3,.45,1.1));tree(-7.6,14,0,7.5,3.6,'#3f5f3a',6,.15,8,dens=2600);co_(12.8,17,0,9,5);co_(-15,18,0,9,8)
    starry('#1c2644','#3a4a6c',.5,520,lo=12);light('AREA',(-7,0,13),(3,12,1),900,'#8fa4dc',9);obj('tr',lathe('tr',sphere(4.2,26),emis('trang','#fff2d0',2.4),40),(-34,140,62));cam((-.3,-4.2,3.9),(1.7,13,2.9),27)

# ---------- Tư tưởng ----------
def idea_gita():
    """Trái: ngồi im mà dây vàng buộc vào quả. Giữa: kéo cung hết lòng. Phải: mũi tên đã bay, tay buông."""
    hf=ground('#8f9a46','#6a7a34',.5,120,9);G=emis('dayv','#ffcf5a',1.6);Q=mat('quav','#f0a830',.25,.6);r=R(3)
    nguoi((-6.3,10.8,0),rad(-25),1.5,'#a8836a','#7a4a3a',sit=True,top='xoa',arm=(.16,.5,.62),arm2=(-.16,.5,.62));tree(-8.0,15.5,0,6.6,3.3,'#5f8230',6,.16,5,dens=2400)
    for i in range(9): a=i*.7;p=(-8.0+2.9*math.cos(a)*(.6+.4*(i%2)),13.2+1.0*math.sin(a),3.3+.45*(i%4));obj('q',lathe('q',sphere(.2,12),Q,18),p);tube([p,((p[0]-6.2)/2,(p[1]+10.9)/2,1.9+.1*i),(-6.2+.25*math.cos(a),10.9+.2*math.sin(a),.75+.06*i)],.022,G)
    for k in range(4): ring(-6.3,10.8,.55+.18*k,.5,.022,G,.15)
    # cung thủ
    nguoi((.2,11.2,0),rad(-90),1.75,'#efe4cc',SAF,top='khan',arm=(.02,.72,1.42),arm2=(-.16,-.06,1.42));W=mat('cungt','#8a3a1c',.4);X=.2+.72*1.75;tube([(X-.5*(z*z)/1.9,11.2,2.48+z) for z in np.linspace(-1.5,1.5,25)],.045,W);e=X-.5*2.25/1.9;S=mat('daycung','#fff6e0',.6);tube([(e,11.2,.98),(.1,11.05,2.48),(e,11.2,3.98)],.012,S);tube([(.1,11.05,2.48),(2.35,11.2,2.5)],.022,mat('ten','#6a4428',.7));obj('mt',lathe('mt',[(.07,0),(.01,.26)],mat('mui2','#cfd4d8',.3,1),12),(2.35,11.2,2.5),(0,rad(90),0))
    # mũi tên đã rời tay
    pth=[(6.2+3.6*t,12.2+2*t,3.0+3.0*t-1.9*t*t) for t in np.linspace(0,1,40)];tube(pth,.012,emis('vet','#ffe6a8',1.2));tube([pth[-5],pth[-1]],.035,mat('ten','#6a4428',.7));obj('mt',lathe('mt',[(.09,0),(.01,.3)],mat('mui2','#cfd4d8',.3,1),12),pth[-1],(0,rad(85),0))
    nguoi((6.0,12.2,0),rad(-80),1.6,'#efe4cc',SAF,top='khan',arm=(.42,.4,1.05),arm2=(-.42,.4,1.05));tube([(6.9+.35*math.sin(math.pi*t),11.3+.2*t,.06+2.2*0*t) for t in np.linspace(0,1,2)],.04,W);tube([(5.0+2.2*t,10.6+.45*math.sin(math.pi*t),.07) for t in np.linspace(0,1,20)],.045,W)
    for i in range(9): a=r.uniform(0,6.28);q=r.uniform(.5,1.9);obj('q',lathe('q',sphere(.17,12),Q,18),(8.4+q*math.cos(a),10.9+.6*q*math.sin(a),.13))
    for x,y,h in((-15,24,7),(13,22,7),(4,30,7.5),(-4,30,7)): tree(x,y,0,h,3.1,'#7a9444',6,.16,int(x+44),dens=1500)
    coday(hf,-16,17,2,28,15000,.24);xa_nui('#8fa8a8');rung(72);day(23,-50,'#ffd6a0',5,.52,.27,'#ecdab0',243,'#ffe8c8');cam((0,-3.9,3.5),(.4,12,2.6),27)
def idea_nagarjuna():
    """Trái: thế giới có bản chất cố định, mọi thứ hoá đá. Phải: những bó sậy tựa vào nhau mà đứng, mầm mọc, xe chở củi."""
    hf=ground('#8a9646','#68782f',.35,120,9);S=stone('da0','#a8a49c','#85817a',1,.95,.3,.03);box(11,22,.16,stone('sanda','#9a968e','#7f7b74',.4,.95,.4,.04),(-7.2,13,.06),bev=0)
    for x,y,a,sit in((-8.2,11.0,-30,False),(-5.2,10.0,20,True),(-3.3,12.6,-70,False)): nguoi((x,y,.14),rad(a),1.5,'#efe4cc','#efe4cc',sit=sit,gio=S,arm=(.3,.45,1.2) if not sit else None)
    for x,y in((-7.6,15.4),): tube([(x,y,0),(x+.1,y,2.2),(x+.5,y,3.9)],.2,S);[tube([(x+.1,y,2.0+.3*i),(x+1.3*math.cos(i*1.3),y+.5*math.sin(i*1.3),3.2+.33*i)],.07,S) for i in range(7)];[obj('l',lathe('l',sphere(.45,10,.6),S,14),(x+1.3*math.cos(i*1.3),y+.5*math.sin(i*1.3),3.3+.33*i)) for i in range(7)]
    tube([(-4.4,8.6,.14),(-4.4,8.6,.5)],.05,S);[obj('l',lathe('l',sphere(.15,10,.4),S,12),(-4.4+q*.14,8.6,.54)) for q in(-1,1)]
    # bó sậy
    Y=mat('say','#d9b860',.9);D=mat('dayl','#8a5a2a',1);r=R(2);X=2.9
    for k in range(3):
        a0=k*2.094+.5;B=Vector((X+1.25*math.cos(a0),11.3+1.0*math.sin(a0),0));T=Vector((X-.35*math.cos(a0),11.3-.3*math.sin(a0),3.5))
        for i in range(34): u,v=r.gauss(0,.13),r.gauss(0,.13);tube([B+Vector((u*1.5,v*1.5,0)),(B+T)/2+Vector((u*.8,v*.8,0)),T+Vector((u*2,v*2,r.uniform(-.2,.5)))],.022,Y)
        m=B+(T-B)*.55;ring(m.x,m.y,m.z,.2,.035,D,.35)
    # mầm, cây non, cây lớn
    L=mat('mam','#6fae3a',.5,0)
    for i,(x,h) in enumerate(((5.4,.45),(6.4,.9),(7.6,1.6))): y=9.4+.35*i;tube([(x,y,0),(x+.05,y,h)],.03+.01*i,L);[obj('l',leaves('l',[(x+.05+.16*h*math.cos(k*2.4)*(1+k%3),y+.16*h*math.sin(k*2.4),h*(.55+.06*(k%8))) for k in range(6+10*i)],.16+.03*i,L))]
    tree(10.6,13.2,0,5.6,2.6,'#6fa03a',6,.15,9,dens=2400)
    W=mat('goxe2','#5a2a18',.55);e=[wheel(q*.75,0,.7,.7,W,12) for q in(-1,1)]+[box(1.3,2.2,.1,W,(0,0,.9))]+[box(.07,2.2,.3,W,(q*.64,0,1.1)) for q in(-1,1)]+[tube([(q*.4,1.1,.9),(0,2.9,1.2)],.05,W) for q in(-1,1)]
    for i in range(22): e.append(tube([(-.45+.15*(i%7),-1.0,1.0+.15*(i//7)),(-.45+.15*(i%7)+r.uniform(-.05,.05),1.0,1.02+.15*(i//7))],.065,mat('cui2','#8a6440',1)))
    e.append(bo((0,3.5,0),0,.95));grp((6.0,14.6,0),rad(-82),1.05,e);su((1.0,9.0,0),rad(-60),1.55,i=0,arm=(.26,.55,1.25))
    for x,y,h in((-14,26,7),(0,26,7),(15,26,7),(7,32,7.5)): tree(x,y,0,h,3.0,'#7a9444',6,.16,int(x+44),dens=1500)
    coday(hf,-16,17,2,28,14000,.25,lambda p:-12.8<p[0]<-1.6);xa_nui('#8fa8a8');rung(72);day(25,-50,'#ffd8a0',5,.52,.27,'#ecdab0',245,'#ffe8c8');cam((0,-3.9,3.6),(.3,12,2.5),27)
def idea_nyaya():
    """Bốn cánh cửa vào sự thật: thấy, suy luận, so sánh, lời chứng."""
    F=stone('san','#b98a62','#946a46',.5,.7,.3,.03);box(60,26,.3,F,(0,12,-.15),bev=0);M=stone('vachc','#c07a4a','#96552e',.5,.95,.4,.04);G=mat('vangn','#e0a63a',.25,1);XX=(-7.2,-2.4,2.4,7.2)
    for i in range(5): x=-9.6+4.8*i;box(1.5,1.3,5.95,M,(x,13,2.975));obj('ct',lathe('ct',smoothprof([(.42,0),(.42,.35),(.25,.6),(.24,3.0),(.45,3.4),(.45,3.6)],5),F,28),(x,12.1,0))
    box(21.5,1.3,1.7,M,(0,13,6.8));box(22,1.6,.3,F,(0,12.9,7.7))
    for i,x in enumerate(XX):
        tube([(x+1.72*math.cos(t),12.3,3.6+1.9*math.sin(t)) for t in np.linspace(0,math.pi,25)],.14,G);V=[(x+q*1.66,12.9,3.6) for q in(-1,1)]
        n=21;A=[(x+1.66*math.cos(t),12.95,3.55+1.8*math.sin(t)) for t in np.linspace(0,math.pi,n)];B=[(a[0],12.95,6.3) for a in A];obj('t',mesh('t',A+B,[(k,k+1,n+k+1,n+k) for k in range(n-1)],M))
        for k in range(8): obj('h',lathe('h',sphere(.09,10),G,12),(x+1.95*math.cos(.4+.32*k),12.25,3.6+2.15*math.sin(.4+.32*k)))
    gr=lambda a,b,c,n:box(c,14,.2,stone(n,a,b,.5,.95,.3,.04),(0,0,0),bev=0)
    for i,x in enumerate(XX): box(4.0,24,.12,stone('nencua%d'%i,('#8a5a3a','#7f9440','#8f9a48','#a8764a')[i],('#6b432a','#62782f','#6f7a34','#85583a')[i],.5,.95,.3,.04),(x,26,-.02),bev=0)
    # 1 cái bình thật gần, người nhìn
    box(1.4,1.2,1.1,F,(-7.2,15.2,.55));chum(-7.2,15.2,1.1,1.5,'#b5502c');light('AREA',(-7.2,13.6,5.2),(-7.2,15.2,1.8),150,'#ffe0b0',1)
    # 2 núi khói
    nui_khoi(-5.0,50,0,7,5.2,4,'#6a7f3c',True,.5,.6);rr=R(4);[tree(-4.6+1.5*i,30+rr.random()*4,0,2.6,1.3,'#6f9440',5,.13,i,dens=700) for i in range(4)]
    # 3 bò nhà bên này, bò rừng bên kia cửa
    bo((.75,9.6,0),rad(-62),1.05,'#eadfca');bo((3.9,20.5,0),rad(70),1.75,'#4a3a34',vang=False);[tree(x,y,0,6,2.5,'#55803a',5,.15,int(x*3),dens=1300) for x,y in((1.2,27),(4.6,28),(6.0,31))]
    # 4 người kể
    nguoi((7.9,14.6,0),rad(150),1.65,'#efe4cc','#a8321f','#e6e0d4',True,top='khan',arm=(.3,.55,1.35));Z=emis('tieng','#ffe2a0',1.3);[tube([(7.3-.28*k+.16*math.cos(t)*0,14.0-.25*k,2.75+(.22+.14*k)*math.sin(t)) if False else (7.25-.3*k-.10*math.cos(t),13.8-.2*k,2.78+(.18+.13*k)*math.sin(t)) for t in np.linspace(-1.2,1.2,13)],.022,Z) for k in range(3)]
    for i,(x,a,c) in enumerate(((-8.3,-25,'#efe4cc'),(-3.1,-8,'#e0c48a'),(1.9,-35,'#efe4cc'),(6.3,-15,'#e0c48a'))): nguoi((x,(9.0,9.2,7.9,9.4)[i],0),rad(a),1.35,c,(SAF,TER,'#3f6b5c','#5a4a7a')[i],top=('bui','khan','xoa','bui')[i],arm=(.2,.55,1.35))
    xa_nui('#8fa8a8');light('AREA',(-4,0,9),(0,11,2),1150,'#ffdcb0',8);light('AREA',(8,2,9),(6,11,2),420,'#d8e0f8',5);day(32,-45,'#ffd8a4',4.2,.5,.3,'#dfe0cc',333,'#ffe8cc');cam((0,-4.4,3.7),(0,12,3.5),26)
def idea_patanjali():
    """Sân khấu rực sáng, vũ nữ đang múa; trong bóng tối có một người ngồi xem, tự sáng."""
    W=stone('sanku','#8a4a2a','#6b3820',.8,.5,.3,.02);box(60,60,.3,stone('nentoi','#3a2a2c','#2c2024',.4,.9,.3,.03),(0,20,-.15),bev=0);box(11,6.5,1.0,W,(3.6,16.2,.5),bev=.06);G=mat('vangn','#e0a63a',.25,1);P=mat('cotd','#9a3320',.45)
    for x in(-1.6,8.8): obj('c',lathe('c',smoothprof([(.42,0),(.42,.3),(.22,.55),(.21,5.0),(.4,5.4),(.4,5.7)],5),P,28),(x,13.6,1.0))
    box(12.4,.7,.7,P,(3.6,13.6,7.0));box(12.6,.74,.16,G,(3.6,13.58,6.7),bev=0)
    for sg,x0 in((1,-1.4),(-1,8.6)):
        R_=mat('man','#a8261f',.7);n=40;V=[(x0+sg*(3.1*(1-.72*math.sin(math.pi*min(1,j/12)*.5))*i/n)+0,13.9+.14*math.sin(i*1.1),6.7-5.7*j/16) for j in range(17) for i in range(n+1)];obj('m',mesh('m',V,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(16) for i in range(n)],R_,True))
    box(11,.3,6.2,mat('phong','#2f4a6a',.9),(3.6,19.2,4.0),bev=0);obj('mt',lathe('mt',[(.01,0),(1.15,0),(1.15,.05)],emis('mtv','#ffc060',1.4),48),(6.9,18.95,5.3),(rad(90),0,0));r=R(5)
    for i in range(26): obj('m',lathe('m',sphere(r.uniform(.3,.6),12,.6),mat('may','#d8cfd8',.9),16),(-1.2+r.uniform(0,9.8),18.8,1.6+.5*r.random()))
    # vũ nữ
    d=nguoi((3.9,15.6,1.0),rad(185),1.95,'#c9304a','#f0b83a','#1a1014',top='nu',ao='#d98a2b',arm=(.46,.22,1.95),arm2=(-.52,.2,1.15),skin='#a86f49');d.rotation_euler=(0,rad(7),rad(185));obj('v',lathe('v',smoothprof([(.24,.98),(.42,.7),(.85,.32),(1.0,.2)],6),mat('vay','#c9304a',.7),90,lambda t,z:1+.10*max(0,1.0-z)*math.sin(14*t)),(3.9,15.6,1.0),(0,rad(7),0),1.7)
    K=mat('khanm','#f0b83a',.5);[tube([(3.9+q*(.85+2.0*t),15.3,(4.5 if q<0 else 3.3)+.55*math.sin(2.6*math.pi*t)*(1-.3*t)-1.2*t*t+dd) for t in np.linspace(0,1,40)],.022,K) for q in(-1,1) for dd in(0,.05,.10,.15)]
    for i,x in enumerate((-.6,7.6)): nguoi((x,16.6,1.0),rad(170),1.25,'#efe4cc',(TER,'#3f6b5c')[i],sit=True,top='khan',arm=(.3,.34,.7),arm2=(-.3,.34,.7));obj('tr',lathe('tr',smoothprof([(.01,0),(.18,.02),(.27,.3),(.18,.56),(.01,.58)],5),mat('trong','#8a4a24',.5),26),(x,16.0,1.35),(0,rad(90),0),1.2)
    for i in range(9): den_(-1.4+i*1.25,13.2,1.0,1.2,46)
    # người xem
    nguoi((-5.1,9.0,0),rad(-50),1.85,gio=sang('xem','#ffd27a','#ff9a3a',.7),sit=True,top='bui');light('POINT',(-5.0,8.4,2.0),(0,0,0),170,'#ffcf7a',.5);[ring(-5.1,9.0,.05,1.3+.45*k,.02,emis('qv','#ffcf8a',1.1),0) for k in range(3)]
    for i,(x,y) in enumerate(((-1.9,8.4),(.6,7.4),(3.4,7.0),(6.2,7.6),(8.6,8.8))): nguoi((x,y,0),math.atan2(-(3.9-x),15.6-y),1.3,'#4a3a48','#3a2f40','#120d12',sit=True,top=('bui','khan','troc')[i%3],skin='#5a4038')
    light('SPOT',(3.9,8.5,9.5),(3.9,15.6,2.4),1500,'#ffdca8',.6);light('AREA',(3.6,13,8),(3.6,16,2),420,'#ffcf98',5);light('AREA',(-9,2,9),(-3,9,0),160,'#8fa4dc',6);light('AREA',(2,1,10),(3,9,0),420,'#a8a4dc',9);flat('#2a2a48',.8);cam((-.3,-4.0,3.9),(.5,12.5,2.75),27)
def idea_vasubandhu():
    """Nhà ảo thuật, khúc gỗ và con voi ánh sáng."""
    hf=ground('#a87c50','#8a6640',.15,120,9);VS=mat('voisang','#ffe2a0',.3,0,Alpha=.34,Emission_Color=hexc('#ffc864'),Emission_Strength=.75);voi((2.3,13.2,.9),rad(-72),1.5,sac=False,gio=VS)
    T=stone('go','#7a5236','#55361f',1.5,.95,.5,.05);obj('go',lathe('go',smoothprof([(.01,0),(.42,.02),(.4,1.6),(.44,2.8),(.01,2.84)],5),T,30,lambda t,z:1+.06*math.sin(5*t+z)),(1.0,11.1,.42),(0,rad(90),rad(8)));[obj('v',lathe('v',[(.01,0),(.1+.1*k,0),(.11+.1*k,.01)],mat('vango%d'%(k%2),('#c99a68','#a8784a')[k%2],.9),24),(3.86,11.5,.42),(0,rad(90),rad(8))) for k in(3,2,1,0)]
    M=nguoi((-3.1,10.2,0),rad(-72),1.75,'#5a2a5a','#e0a63a','#2a1c16',True,top='khan',ao='#5a2a5a',arm=(.24,.66,1.6),arm2=(-.24,.6,1.3));r=R(2);S=emis('bui2','#ffe0a0',3.5)
    for i in range(190): t=r.random();obj('s',lathe('s',sphere(r.uniform(.012,.04),6),S,6),(-1.7+3.6*t+r.gauss(0,.15+.5*t),10.8+1.6*t+r.gauss(0,.2),2.5+1.1*math.sin(2.6*t)+r.gauss(0,.12+.5*t)))
    for k in range(3): tube([(-1.8+3.0*t,10.7+1.3*t,2.6+.9*math.sin(math.pi*t+k*.5)+.16*math.sin(9*t+k*2)) for t in np.linspace(0,1,40)],.018,S)
    for i,(x,y) in enumerate(((-6.8,7.8),(-4.6,6.9),(4.5,7.3),(6.5,7.9),(8.4,8.9),(9.6,10.6),(-8.2,9.6))):
        a=math.atan2(-(2.2-x),13-y);nguoi((x,y,0),a,1.35,('#efe4cc','#c9a25a','#a8321f','#3f6b5c')[i%4],(TER,SAF,'#5a4a7a')[i%3],beard=i%3==0,sit=i%2==1,top=('khan','bui','nu')[i%3],ao='#a8321f' if i%3==2 else None,arm=(.34,.42,1.5) if i%2==0 else(.2,.4,1.05))
    su((7.9,13.6,0),rad(95),1.6,i=0,arm=(.2,.5,1.0));den_(-4.2,9.4,0,1.5,90);den_(5.6,9.8,0,1.5,90)
    for x in(-9.8,-6.2,10.9): vom(x,22+abs(x)*.2,0,6,4,2.8,rad(-x*1.5),c=(TER,'#a8502c')[x>0])
    co_(-5,19,0,8,4);co_(8.6,19,0,8.5,7);starry('#2a2a4c','#5a4a6a',.6,420,lo=10);light('AREA',(-6,0,11),(1,11,1),800,'#a8b0e8',8);light('POINT',(2.2,11.2,3.4),(0,0,0),300,'#ffcf80',1);cam((-.2,-4.0,3.6),(.7,12,2.6),27)
def idea_dignaga():
    """Ba phép thử: núi có khói, bếp có khói và lửa, mặt hồ không khói không lửa."""
    hf=lambda x,y:.35*(fbm(x/7,y/7,5)-.5)-np.clip((x-3.0)/1.6,0,1)*np.clip((y-9.0)/1.2,0,1)*np.clip((30-y)/3,0,1)*.9;grid('dat',-90,90,-7,150,420,420,hf,stone('dat','#8a9646','#68782f',.25,1,.5,.12));song(4.0,60,9.6,30,-.3,'#3f8090')
    nui_khoi(-9.5,40,0,13,12,4,'#6a8450',True,1.1,1.0);nui_khoi(-20,50,0,13,8,6,'#7a946a',False)
    # bếp
    B=stone('vachb','#c99a68','#a8784a',.8,.95,.3,.03);box(4.8,4.0,.3,B,(-.9,12.6,.1),bev=.05);box(4.6,.25,3.2,B,(-.9,14.4,1.8));box(.25,3.0,3.2,B,(-3.1,13.0,1.8));P=mat('cotv'+TER,TER,.6);[obj('c',lathe('c',[(.13,0),(.1,3.2)],P,14),(x,10.9,.25)) for x in(-3.0,1.2)]
    T=mat('maitranh','#b08a4e',1);V=[(-3.7,10.3,3.25),(1.9,10.3,3.25),(1.9,15,4.6),(-3.7,15,4.6)];box(5.8,5.2,.22,T,(-.9,12.7,3.95),(rad(14),0,0),.06)
    box(2.0,1.0,.7,stone('bep','#a8603a','#85462a',1.2,.95,.4,.04),(-.7,12.9,.6));lua_(-1.1,12.5,.35,.55,170);chum(-1.1,13.0,.95,.75,'#5a3a2a');chum(-.1,13.0,.95,.55,'#8a4528');K=mat('khoin','#e6e0d8',1,Alpha=.16);r=R(3);[obj('k',lathe('k',sphere(.14+.5*i/24,10),K,14),(-.9+1.3*(i/24)**2+r.gauss(0,.05),12.4-2.2*min(1,i/9),2.2+4.3*i/24)) for i in range(25)]
    nguoi((.5,11.5,.25),rad(50),1.35,'#a8321f','#e0a63a',top='nu',ao='#a8321f',arm=(.2,.5,1.1),skin='#a86f49');[chum(x,y,0,s,'#b5592f') for x,y,s in((1.9,11.2,.8),(2.3,10.3,.55))]
    # hồ
    for i in range(22): x,y=r.uniform(5,15),r.uniform(11,24);lasen(x,y,-.26,r.uniform(.28,.55),i);(i%3==0 and sen_(x+.2,y,-.2,r.uniform(.9,1.3)))
    V_=mat('hac','#f4f0e6',.6);[grp((x,y,-.25),a,1,[tube([(0,0,0),(0,0,.9)],.025,mat('chan','#3a302a',.6)),obj('b',lathe('b',sphere(.24,14),V_,20),(0,0,1.05),(0,0,0),(.75,1.6,.85)),tube([(0,.3,1.15),(0,.45,1.45),(0,.36,1.75),(0,.46,1.9)],.05,V_),obj('m',lathe('m',[(.035,0),(.01,.3)],mat('mo','#d98a2b',.5),8),(0,.5,1.9),(rad(-95),0,0))]) for x,y,a in((6.0,12.4,-.9),(7.4,13.5,.7))]
    su((-5.6,9.4,0),rad(-12),1.6,i=0,arm=(.3,.55,1.5));nguoi((-4.3,8.9,0),rad(10),1.5,'#efe4cc',SAF,top='bui',arm=(.1,.45,1.0))
    for x,y,h in((3.0,19,6.5),(-15,22,7),(13,33,7),(5,36,7),(20,34,8)): tree(x,y,0,h,3.0,'#7a9444',6,.16,int(x+44),dens=1500)
    G=mat('coM','#6f8f3a',.8,0);blades([(r.uniform(3.2,4.4),r.uniform(9.6,16),-.1) for _ in range(150)],1.3,G,.25,.025,3);coday(hf,-16,17,2,28,15000,.24,lambda p:(-3.6<p[0]<1.8 and 10<p[1]<15) or (p[0]>3.6 and p[1]>9.2));xa_nui('#8fa8a8');rung(74);day(25,-48,'#ffd8a0',5,.5,.28,'#e6dcb8',247,'#ffe8c8');cam((-.1,-4.0,3.7),(.4,12,2.7),27)
def idea_dharmakirti():
    """Một ngọn đèn cháy suốt đêm là một chuỗi ngọn lửa, mỗi ngọn chỉ một khoảnh khắc."""
    box(70,70,.3,stone('nentoi','#4a3a3c','#36292e',.35,.55,.4,.03),(0,24,-.15),bev=0);r=R(6);D=mat('datden','#a8522e',.7);n=13
    for i in range(n):
        t=i/(n-1);x=-8.6+17.2*t;y=9.6+5.2*math.sin(math.pi*t*1.0)+0;s=3.2;y=10.2+4.6*t;x=-7.6+15.5*t;h=(.9+.5*math.sin(i*2.1)) ;lx=.10*math.sin(i*1.7);br=.35+.65*math.exp(-((i-8)/2.6)**2)
        obj('d',lathe('d',smoothprof([(.01,0),(.2,.02),(.34,.16),(.3,.17),(.01,.08)],5),D,30),(x,y,.55),(0,0,0),1.35);box(.95,.8,.55,stone('bed','#7a5a4a','#5a4036',1,.9,.3,.03),(x,y,.27))
        for k,(w,c,e) in enumerate(((1,'#ff7a1e',1.1),(.68,'#ffb040',2.6),(.38,'#fff0b0',6))): o=obj('l',lathe('l',smoothprof([(.01,0),(.19*w,.14*h),(.23*w,.34*h),(.15*w,.66*h),(.05*w,.98*h*w+.1),(.01,1.2*h*w+.1)],7),mat('lua%d%d'%(k,int(br*9)),c,.6,0,Alpha=.38+.25*k,Emission_Color=hexc(c),Emission_Strength=e*br),22),(x,y-.1,.78),(lx*.8,lx*2.2,0),1.25)
        light('POINT',(x,y-.35,1.6),(0,0,0),110*br,'#ffa850',.2)
    for i in range(n-1):
        for k in range(7): t=(i+(k+1)/8)/(n-1);obj('s',lathe('s',sphere(.022,6),emis('hat','#ffd890',2.6),6),(-7.6+15.5*t,10.2+4.6*t-.1,1.25+.28*math.sin(math.pi*(k+1)/8)))
    su((-3.3,7.2,0),rad(-28),1.5,True,0,arm=(.24,.5,.9));nguoi((3.9,8.3,0),rad(10),1.45,'#efe4cc',SAF,'#3a2a20',True,True,arm=(.12,.5,.95))
    W=stone('gachv#7a4a38','#7a4a38','#5a3428',1.5,.95,.4,.04)
    for i in range(7): x=-15+5*i;box(3.0,.6,7,W,(x,21,3.5));sm=mat('troi','#26345e',1,Emission_Color=hexc('#3f5a9a'),Emission_Strength=.55)
    box(44,.1,7.6,sm,(0,21.6,3.6),bev=0);box(44,.9,1.2,W,(0,20.9,7.2));S=emis('sao','#fff3d4',4);[obj('s',lathe('s',sphere(r.uniform(.02,.05),6),S,6),(r.uniform(-16,16),21.5,r.uniform(1.5,6.4))) for _ in range(150)];obj('tr',lathe('tr',sphere(.7,20),emis('trang','#fff2d0',2.0),30),(-7.5,21.6,5.1))
    light('AREA',(-6,2,11),(0,12,0),330,'#8fa4dc',9);light('AREA',(5,1,9),(0,8,0),420,'#b8a4cc',8);flat('#202644',.7);cam((-.2,-3.9,3.9),(.2,12,2.1),27)
if __name__=='__main__':
    for a in sys.argv[4:]:
        reset();random.seed(7);np.random.seed(7);t=time.time();globals()[a.replace('-','_')]();render(f'{HERE}/out/{a}.png',int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),{'dharmakirti':1.0,'idea-patanjali':.35,'idea-dharmakirti':.5,'idea-vasubandhu':.8}.get(a,.62),look='AgX - Punchy',bounces=8);print('DONE',a,round(time.time()-t),flush=True)
