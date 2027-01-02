"""Cảnh Gặp phương Tây (Ấn Độ và Trung Hoa, 1850 – 2000). python cando.py RỘNG CAO SỐ_MẪU tên ..."""
from tongminh import *
from tongminh import day
from industry import smoke
from modern import winmat,uvbox,cup
def _s(q,l,m,sc=(1,1,1),r=(0,0,0)): return obj('o',lathe('o',sphere(q,16),m,24),l,r,sc)
NAU='#a8714a'
def text(t,loc,size,m,rot=(rad(90),0,0),ex=.01):
    cu=bpy.data.curves.new('c','FONT');cu.body=t;cu.size=size;cu.extrude=ex;cu.align_x='CENTER';cu.align_y='CENTER';cu.materials.append(m);return obj('chu',cu,loc,rot)
def kinh(e,Z=1.735,r=.04,c='#2a201a'):
    """Đeo kính tròn cho một người đã dựng."""
    G=mat('gong'+c,c,.3,.6)
    for o in [tube([(q*.045+r*math.cos(t),.155,Z+.02+r*math.sin(t)) for t in np.linspace(0,6.2832,20)],.006,G) for q in(-1,1)]+[tube([(-.01,.157,Z+.025),(.01,.157,Z+.025)],.006,G)]+[tube([(q*.085,.15,Z+.025),(q*.118,.03,Z+.03)],.006,G) for q in(-1,1)]: o.parent=e
    return e
def au(loc,rot=0,s=1,c='#3a4658',q2=None,skin=NAU,hair='#1c1512',arm=None,arm2=None,sit=False,mu=None,cv='#a8321f',som=False,kinh_=False,ria=False):
    """Người mặc đồ Âu: áo vét, quần, cà vạt; som: chỉ sơ mi. mu: 'luoi' mũ lưỡi trai, 'phot' mũ phớt, 'khan' khăn cuốn, 'linh' mũ lính."""
    e=obj('ng',None,loc,(0,0,rot),s);m=mat('vet'+c,c,.8);p=mat('quan'+(q2 or c),q2 or c,.85);sk=mat('da'+skin,skin,.5);h=mat('toc'+hair,hair,.9);w=mat('somi','#f2ead8',.8);z=-.42 if sit else 0;os=[];A=os.append;K=mat('giay','#1c1614',.4)
    for q in(-1,1):
        if sit: A(tube([(q*.11,.02,.52),(q*.13,.45,.54)],.098,p));A(tube([(q*.13,.45,.54),(q*.13,.47,.08)],.075,p));A(box(.12,.28,.1,K,(q*.13,.54,.05),bev=.04))
        else: A(obj('ch',lathe('ch',smoothprof([(.08,.04),(.085,.3),(.105,.7),(.12,.95)],5),p,20),(q*.105,0,0)));A(box(.13,.29,.1,K,(q*.11,.07,.05),bev=.04))
    A(obj('a',lathe('a',smoothprof([(.235,.80),(.225,.95),(.205,1.10),(.235,1.34),(.21,1.46),(.09,1.545),(.06,1.56)],8),w if som else m,40),(0,0,z),(0,0,0),(1,.66,1)))
    if not som:
        A(obj('sm',mesh('sm',[(-.065,.095,1.535+z),(.065,.095,1.535+z),(.0,.172,1.16+z)],[(0,1,2)],w)));A(tube([(0,.118,1.50+z),(.0,.166,1.34+z),(0,.178,1.20+z)],.018,mat('cv'+cv,cv,.6)))
        for q in(-1,1): A(tube([(q*.07,.08,1.55+z),(q*.10,.13,1.42+z),(q*.01,.185,1.13+z)],.022,mat('ve'+c,c,.55)))
    a1=arm or((.15,.42,.66+.0) if sit else(.29,.05,.80));a2=arm2 or((-.15,.42,.66) if sit else(-.29,.05,.80))
    for q,hh in((1,a1),(-1,a2)):
        sh=(q*.215,0,1.41+z);el=Vector(((sh[0]+hh[0])/2+q*.07,(sh[1]+hh[1])/2-.07,(sh[2]+hh[2])/2-.03));M=w if som else m;A(_s(.082,sh,M));A(tube([sh,el],.068,M));A(tube([el,tuple(el.lerp(Vector(hh),.86))],.055,M));A(_s(.05,hh,sk,(1,1,1.2)))
    Z=1.735+z;os+=[obj('co',lathe('co',[(.055,1.5),(.055,1.66)],sk,18),(0,0,z)),_s(.116,(0,.02,Z),sk,(1,1,1.2)),_s(.021,(0,.14,Z-.012),sk,(1,1,1.4)),_s(.125,(0,-.028,Z+.035),h,(1,1,1.08))]
    os+=[_s(.013,(q*.042,.131,Z+.022),mat('mat','#1b1512',.4)) for q in(-1,1)]+[tube([(q*.022,.137,Z+.055),(q*.045,.136,Z+.062),(q*.068,.118,Z+.052)],.006,h) for q in(-1,1)]+[tube([(-.028,.131,Z-.055),(0,.137,Z-.06),(.028,.131,Z-.055)],.006,mat('moi','#7a3a2c',.6))]+[_s(.026,(q*.117,.01,Z-.01),sk,(1,1,1.5)) for q in(-1,1)]
    if ria: A(tube([(-.05,.137,Z-.042),(0,.15,Z-.032),(.05,.137,Z-.042)],.014,h))
    if mu=='luoi': os+=[_s(.145,(0,-.01,Z+.085),m,(1,1.05,.62)),box(.2,.14,.02,m,(0,.15,Z+.075),(rad(-12),0,0),.008)]
    if mu=='phot': A(obj('m',lathe('m',smoothprof([(.22,.0),(.2,.012),(.135,.02),(.13,.12),(.09,.155),(.01,.145)],5),m,36),(0,0,Z+.07)))
    if mu=='linh': A(obj('m',lathe('m',smoothprof([(.2,-.02),(.15,.03),(.14,.11),(.07,.17),(.01,.18)],5),mat('mulinh','#c9b27c',.7),32),(0,0,Z+.06)))
    if mu=='khan': A(obj('m',lathe('m',smoothprof([(.12,0),(.175,.05),(.165,.12),(.08,.19),(.01,.2)],6),mat('khantrang','#f2ead6',.85),32,lambda t,zz:1+.05*math.sin(7*t+zz*40)),(0,-.01,Z+.06)))
    for o in os: o.parent=e
    if kinh_: kinh(e,Z)
    return e
def sam(loc,rot=0,s=1,c='#4f5f74',hair='#1c1512',hat=None,beard=False,skin='#dcae88',kinh_=False,**k):
    """Áo dài trơn kiểu Dân Quốc: cổ đứng, khuy cài bên phải."""
    e=nguoihan(loc,rot,s,c,c,hair,beard,hat,skin=skin,**k);z=-.42 if k.get('sit') else 0;m=mat('coao'+c,c,.5);V=mat('khuy','#e6d8b0',.5)
    for o in [obj('ca',lathe('ca',[(.072,1.55),(.078,1.61)],m,24),(0,0,z)),tube([(.0,.10,1.56+z),(.10,.15,1.44+z),(.20,.11,1.32+z)],.014,m)]+[_s(.013,p,V) for p in((.03,.125,1.535+z),(.11,.16,1.43+z),(.19,.13,1.33+z))]: o.parent=e
    if kinh_: kinh(e,1.72+z)
    return e
def nu(loc,rot=0,s=1,c='#b3402a',c2='#2a2a30',sit=False,arm=None,hair='#17110f'):
    """Phụ nữ đầu thế kỷ 20: búi tóc thấp sau gáy, không trâm."""
    e=robe(loc,rot,s,c,c2,hair,False,None,arm,sit,'#e6bd9a');z=-.42 if sit else 0;h=mat('tocnu'+hair,hair,.7)
    for o in(_s(.085,(0,-.145,1.70+z),h),_s(.126,(0,-.03,1.765+z),h,(1.05,1,1))): o.parent=e
    return e
def bao(loc,rot=(0,0,0),s=1,t=None):
    """Tờ báo."""
    G=mat('giaybao','#efe6cc',.95);I=mat('mucbao','#3a342c',1);os=[box(.62,.86,.012,G,bev=0),box(.5,.09,.004,I,(0,.33,.008),bev=0)]+[box(.2,.016,.004,I,(q*.13,.2-.05*i,.008),bev=0) for q in(-1,1) for i in range(11) if not(q>0 and i<5)]+[box(.2,.2,.004,mat('anhbao','#9a8f78',1),(.13,.11,.008),bev=0)];e=grp(loc,0,s,os);e.rotation_euler=rot;return e
def tauhoa(loc,rot,s=1,toa=3,mau='#5c2a20',den=True):
    """Đầu máy hơi nước và các toa, chạy về phía +x."""
    I=mat('satden','#15161a',.35,.7);B=mat('dongtau','#c08a3a',.25,1);D=mat('dotau','#8a2418',.4);W=emis('cuatau','#ffcf80',2.4);P=[obj('n',lathe('n',[(.01,0),(.78,0),(.8,.1),(.8,4.2),(.01,4.2)],I,40),(1,0,1.75),(0,rad(90),0)),obj('ok',lathe('ok',[(.16,0),(.18,.9),(.34,1.25),(.3,1.3),(.01,1.3)],I,24),(4.5,0,2.45)),obj('vm',lathe('vm',[(.3,0),(.3,.35),(.2,.55),(.01,.62)],B,24),(3,0,2.45)),box(6,1.5,.22,D,(2.8,0,.98),bev=.02),box(1.7,1.8,1.9,I,(.1,0,1.95),bev=.03),box(2.1,2.1,.1,I,(.1,0,2.95),bev=.03),obj('dn',lathe('dn',sphere(.16,10),emis('den','#ffe2a0',20),16),(5.35,0,2.3))]
    for q in(1.0,2.35,3.7): P+=[obj('bx',lathe('b',[(.6,-.06),(.7,-.06),(.7,.06),(.6,.06),(.6,-.06)],D,40),(q,u*.82,.72),(rad(90),0,0)) for u in(-1,1)]+[box(.06,.06,1.2,D,(q,u*.82,.72),(0,a,0),0) for u in(-1,1) for a in(0,1.05,2.1)]
    for c in range(toa): cx=-3.4-c*5.8;P+=[box(5.3,1.8,1.8,mat('toa'+mau,mau,.5),(cx,0,1.9),bev=.05),box(5.5,2.0,.12,I,(cx,0,2.86),bev=.03),box(5.32,1.84,.08,mat('vangtau','#d8a850',.4),(cx,0,1.55),bev=0)]+[box(.72,1.84,.66,W,(cx-1.9+i*.95,0,2.18),bev=0) for i in range(5)]+[obj('bx',lathe('b',[(.01,-.05),(.42,-.05),(.42,.05),(.01,.05)],I,24),(cx+q,u*.8,.5),(rad(90),0,0)) for q in(-1.8,1.8) for u in(-1,1)]
    return grp(loc,rot,s,P)
def banhrang(loc,q,m,n=14,day_=.25,rot=(rad(90),0,0)):
    """Bánh răng dựng đứng."""
    e=obj('br',None,loc,rot);os=[obj('v',lathe('v',[(q*.55,-day_/2),(q,-day_/2),(q,day_/2),(q*.55,day_/2),(q*.55,-day_/2)],m,60)),obj('t',lathe('t',[(.01,-day_*.7),(q*.2,-day_*.7),(q*.2,day_*.7),(.01,day_*.7)],m,30))]+[box(q*1.2,q*.13,day_*.6,m,(0,0,0),(0,0,a),bev=.01) for a in(0,1.05,2.1)]+[box(q*.2,q*.22,day_,m,(q*1.07*math.cos(a),q*1.07*math.sin(a),0),(0,0,a),bev=.01) for a in np.linspace(0,2*math.pi,n+1)[:-1]]
    for o in os: o.parent=e
    return e
def tauthuy(loc,rot=0,s=1,ok=2):
    """Tàu thuỷ chạy hơi nước."""
    V=[];F=[];n=24;D=mat('votau','#22303a',.5);R_=mat('daytau','#a83a2a',.6);T=mat('tangtau','#f0e6d0',.6);O=mat('ongkhoi','#d8742e',.5);K=mat('satden','#15161a',.35,.7)
    for i in range(n+1):
        t=2*i/n-1;w=1.5*(1-max(0,t)**3.2)*(1-.55*max(0,-t)**6);z=1.9+.75*abs(t)**3;V+=[(t*9,-w,z),(t*8.6,-w*.86,.7),(t*8.4,-w*.7,0),(t*8.4,w*.7,0),(t*8.6,w*.86,.7),(t*9,w,z)]
    for i in range(n):
        for j in range(5): k=i*6+j;F.append((k,k+6,k+7,k+1))
    F+=[(0,1,2,3,4,5)]+[(i*6,i*6+5,i*6+11,i*6+6) for i in range(n)];os=[obj('v',mesh('v',V,F,D)),box(16.9,2.1,.35,R_,(0,0,.1),bev=0),box(9,2.3,.9,T,(-.6,0,2.4),bev=.03),box(6.5,2.0,.8,T,(-.4,0,3.2),bev=.03),box(1.6,2.1,.9,T,(3.2,0,3.3),bev=.03)]+[box(.3,2.34,.3,emis('cuatau','#ffcf80',2.4),(-4.4+.75*i,0,2.45),bev=0) for i in range(11)]
    for i in range(ok): x=-1.8+2.2*i;os+=[obj('ok',lathe('ok',[(.42,0),(.42,2.3),(.34,2.3)],O,30),(x,0,3.5),(0,rad(-7),0)),obj('ok',lathe('ok',[(.43,1.75),(.43,2.32),(.3,2.32)],K,30),(x,0,3.5),(0,rad(-7),0))]
    os+=[tube([(x,0,2),(x-.3,0,7.4)],.07,mat('cotbuom','#6a4a2c',.8)) for x in(6,-6.4)]+[tube([(5.7,0,7.3),(0,0,6.1),(-6.7,0,7.3)],.015,K)];return grp(loc,rot,s,os)
def dientin(pts,h=6):
    G=mat('cotdien','#4a3526',.9);[(tube([(x,y,0),(x,y,h)],.07,G),box(1.3,.09,.09,G,(x,y,h-.35)),box(1.0,.09,.09,G,(x,y,h-.8))) for x,y in pts]
    for a,b in zip(pts,pts[1:]): [tube([(a[0]+(b[0]-a[0])*t+q,a[1]+(b[1]-a[1])*t,h-.32-.5*math.sin(math.pi*t)) for t in np.linspace(0,1,12)],.012,G) for q in(-.55,.55)]
def vomvang(x,y,z,s=1,c='#ece2cc'):
    """Toà nhà thuộc địa có vòm và hàng cột."""
    W=mat('tuongtd'+c,c,.85);K=mat('cuatd','#3a4a52',.5);os=[box(12,4,3.6,W,(0,0,1.8)),box(12.6,4.4,.3,W,(0,0,3.7)),box(4.4,4.6,4.6,W,(0,0,2.3)),obj('tr',lathe('tr',[(1.9,4.6),(1.9,5.9),(2.05,6.0),(.01,6.1)],W,36)),obj('v',lathe('v',smoothprof([(1.85,6),(1.75,7),(1.1,8.0),(.3,8.45),(.22,9.2),(.01,9.5)],7),mat('vomxanh','#6f9a8e',.5),40))]+[box(.7,.1,1.6,K,(x_,-2.02,1.7),bev=.02) for x_ in(-5.1,-3.9,-2.9,2.9,3.9,5.1)]+[obj('c',lathe('c',[(.2,0),(.17,3.3),(.24,3.5)],W,18),(x_,-2.6,0)) for x_ in(-1.8,-.9,0,.9,1.8)]+[box(4.6,.9,.4,W,(0,-2.5,3.7))]+[box(.5,.1,.9,K,(1.92*math.cos(a),1.92*math.sin(a),5.3),(0,0,a+rad(90)),bev=.02) for a in np.linspace(3.3,6.1,7)];return grp((x,y,z),0,s,os)
def nhatang(x,y,w,d,h,c,rot=0,la='#4a5a5a'):
    W=mat('tuongb'+c,c,.9);K=mat('cuab','#2f3a40',.5);L=mat('labcua'+la,la,.6);os=[box(w,d,h,W,(0,0,h/2)),box(w+.3,d+.3,.25,W,(0,0,h+.1))];n=max(2,int(w/1.1))
    for j in range(int(h/1.5)):
        for i in range(n): xx=-w/2+w*(i+.5)/n;os+=[box(.46,.08,.85,K,(xx,-d/2-.02,.95+1.5*j),bev=0),box(.13,.1,.85,L,(xx-.33,-d/2-.05,.95+1.5*j),bev=0),box(.13,.1,.85,L,(xx+.33,-d/2-.05,.95+1.5*j),bev=0)]
    return grp((x,y,0),rot,1,os)

# ---------- Mở đầu ----------
def harbor():
    """Bến cảng châu Á khoảng 1910: tàu hơi nước cập bến bên thuyền buồm cũ, người du học xuống bờ, đứa bé bán báo chạy."""
    box(90,15,.6,stone('ben','#b5a486','#8f7f66',.5,.9,.35,.04),(0,6.5,-.3),bev=0);[box(.03,15,.01,mat('mach','#5a564e',1),(x,6.5,.006),bev=0) for x in np.arange(-20,22,2.2)];[box(90,.03,.01,mat('mach','#5a564e',1),(0,y,.006),bev=0) for y in np.arange(2,14,1.6)];song(-160,160,14,190,-1.2,'#4f7f88')
    tauthuy((11.5,24,-1.3),rad(8),1.25);[smoke((x_,24.2+i,8.6),6.5,1,(-1.3,0),dens=.55,col='#8a807a',seed=i+2) for i,x_ in enumerate((8.9,11.6))]
    for x,y,s,c in((-13,31,1.5,'#c9683a'),(-5.5,44,1.5,'#e0b878'),(-22,50,1.7,'#b5523a')):
        thuyen(x,y,-1.3,1.7*s,.2);G=mat('cotbuom','#6a4a2c',.8);tube([(x,y,-1),(x,y,5.2*s)],.08*s,G);B=mat('buom'+c,c,.85);V=[(x-1.5*s+.2*s*math.sin(j),y-.1,(.5+j*.78)*s) for j in range(6)]+[(x+(1.5-.16*j)*s,y-.1+.1*j,(.5+j*.86)*s) for j in range(6)];obj('b',mesh('b',V,[(j,j+6,j+7,j+1) for j in range(5)],B));[tube([V[j],V[j+6]],.04*s,G) for j in range(6)]
    D=mat('datxa','#8f8a70',1);box(200,18,3,D,(0,118,-1.2),bev=0);vomvang(-20,108,0,1.7);[nhatang(x,108,w,5,h,c) for x,w,h,c in((-2,8,9,'#d9b88a'),(7,7,11,'#c98a6a'),(15.5,8,8,'#e0d0a8'),(25,8,13,'#b9a48c'),(35,9,10,'#d0a07a'),(-36,9,9,'#c9a880'),(-46,8,11,'#dcc49a'))];thap(46,104,0,1.5,'#c98a5a',6)
    K=mat('goruong','#6a3a22',.5);[box(w,d,h,K,(x,y,h/2+z),(0,0,a),.03) for x,y,w,d,h,z,a in((5.4,12.3,1.5,1,.9,0,.1),(5.5,12.3,1.2,.8,.7,.9,-.2),(8.6,11.9,1.7,1.1,1.0,0,-.1))];[sachhan((8.5,11.8,1.0),.3,1.1,5),sachhan((6.9,12.2,0),.1,1.2,7)]
    au((3.3,11.4,0),rad(80),1.6,'#e6dcc4',skin=NAU,mu='phot',arm=(.3,.1,.8),arm2=(-.1,.42,1.25),cv='#35506e');sam((4.4,9.6,0),rad(70),1.6,'#4f6f8a',skin='#dcae88',arm=(.2,.4,1.2));nguoi((1.0,11.0,0),rad(-70),1.5,'#f0e6cf','#b5452a',top='khan',arm=(.16,.32,1.2),arm2=(-.1,.34,1.15))
    nu((6.9,9.9,0),rad(55),1.5,'#7a3a4a','#2f2a30',arm=(.16,.4,1.15));bao((.55+5.7,9.6,1.75),(rad(70),0,rad(35)),.9)
    b=au((1.2,7.5,0),rad(-35),1.12,'#8a5a3a','#5a4a3a',som=True,mu='luoi',arm=(.34,.2,1.95),arm2=(-.2,.25,1.1),skin='#d0a078');bao((1.72,7.75,2.35),(rad(80),0,rad(-25)),.95);[bao((.95-.02*i,7.85,1.15+.02*i),(rad(10),rad(15),rad(-30)),.8) for i in range(6)]
    for x,y,a,c in((-2.2,10.3,-80,'#8a5a44'),(-3.4,11.6,-95,'#5f6f5a')): nguoi((x,y,0),rad(a),1.45,'#d9c8a0',c,skin='#8a5436',top='khan',arm=(.25,.1,1.95),arm2=(-.25,.1,1.95));box(1.0,.75,.55,K,(x,y,3.05),(0,0,rad(a)),.03)
    dientin([(-9,13,),(13.5,13),(34,13)],8.5);day(13,-52,'#ffc48a',5.0,.45,.28,'#ecd0aa',318,'#ffe0b8');haze('#e9cfae',330);light('AREA',(-4,0,7),(3,10,1.5),420,'#ffe2bc',5);cam((-.3,-4.2,3.3),(1.9,13,3.3),27)
# ---------- Trang từng người ----------
def tagore():
    """Santiniketan: lớp học dưới gốc cây, con vẹt đậu trên chiếc lồng vàng mở cửa."""
    hf=ground('#b5764a','#8f8a4a',.2,120,9,near=12);da(7.6,16.6,0,8.2,6.0,'#5f8a3f',5,12,4200)
    nguoi((4.9,12.6,.30),rad(178),1.65,'#8a7355',ao='#8a7355',hair='#e9e3d8',beard=True,top='xoa',sit=True,skin='#c08a5c',arm=(.36,.5,1.1));obj('be',lathe('be',[(.01,.3),(1.5,.3),(1.55,.22),(1.5,0)],stone('be','#c49a6a','#96704a',.8,.95,.3,.03),40),(4.9,12.8,0));sachhan((4.4,11.9,.32),.2,.8,1,True)
    for i,(a,q,c,g) in enumerate(((200,3.5,'#e9a83a',0),(224,3.7,'#c94f3a',1),(248,3.5,'#f0e6cf',0),(272,3.9,'#4f8a7a',1),(296,3.6,'#e0803a',0),(318,3.5,'#8a5a7a',1),(338,3.8,'#f0e6cf',0))): x,y=4.9+q*1.1*math.cos(rad(a)),12.6+q*.95*math.sin(rad(a));nguoi((x,y,0),math.atan2(-(4.9-x),12.6-y),1.08,c,ao=c if g else None,c2=None if g else '#d9822c',top='nu' if g else 'bupha',sit=True,skin=('#a8714a','#8a5436','#c08a5c')[i%3])
    nguoi((9.3,13.4,0),rad(40),1.1,'#f0e6cf',top='bupha',arm=(.15,.38,1.6),arm2=(-.15,.38,1.4));nguoi((10.3,12.5,0),rad(30),1.05,'#c94f3a',ao='#c94f3a',top='nu',arm=(.3,.2,1.6),arm2=(-.3,.2,1.6))
    G=mat('vangn','#e0a63a',.25,1);x,y=-1.6,11.0;box(1.1,1.1,.9,mat('goban','#7a4a2c',.5),(x,y,.45),bev=.03);os=[obj('d',lathe('d',[(.01,.0),(.56,0),(.58,.1),(.01,.1)],G,40),(x,y,.92))]+[tube([(x+.52*math.cos(a),y+.52*math.sin(a),1.0),(x+.52*math.cos(a),y+.52*math.sin(a),1.9),(x+.30*math.cos(a),y+.30*math.sin(a),2.25),(x,y,2.4)],.018,G) for i,a in enumerate(np.linspace(0,6.283,17)[:-1]) if i not in(11,12,13)]+[ring(x,y,z,.52,.022,G) for z in(1.35,1.9)]+[ring(x,y,2.48,.09,.02,G,rad(90))]
    X=mat('vet','#4fa83a',.5);grp((x+.12,y-.05,2.55),rad(-60),1.5,[_s(.11,(0,0,.12),X,(.85,1.1,1.35)),_s(.08,(0,.06,.29),X),_s(.035,(0,.14,.27),mat('mo2','#d8402a',.4),(1,1.3,1)),tube([(0,-.06,.06),(0,-.3,-.16)],.03,X),_s(.011,(.05,.11,.31),MUC()),_s(.011,(-.05,.11,.31),MUC()),ring(0,0,.235,.082,.012,mat('dot','#d8402a',.5))]);[bao((x+.5*dx,y-.9+dy,.02),(0,0,a),.55) for dx,dy,a in((-1,0,.3),(.9,.1,-.5),(.1,-.25,1.2))]
    hall_=box;W=stone('vachd','#c98f62','#a87048',1,1,.3,.03);T=mat('coranh','#a8844a',1);[grp((x,y,0),a,s,[box(5,3.2,2,W,(0,0,1)),obj('m',roof(6.4,4.6,1.7,T,.12,.1),(0,0,2)),box(.9,.1,1.5,mat('cual','#2a1a12',1),(0,-1.62,.75)),box(.6,.1,.6,mat('cual','#2a1a12',1),(1.5,-1.62,1.2)),box(.6,.1,.6,mat('cual','#2a1a12',1),(-1.5,-1.62,1.2))]) for x,y,a,s in((-9,25,.2,1.1),(1.5,31,-.1,1),(18,27,-.3,1.1))]
    [co_(x,y,0,h,int(h*3)) for x,y,h in((-12.5,20,7.5),(-5,33,8),(13.5,32,8.5),(22,30,7))];bo((-5.8,15.5,0),rad(70),1.15);r=R(3);obj('l',leaves('l',[(r.uniform(-3,13),r.uniform(6,16),.03) for _ in range(500)],.11,mat('larung','#c9803a',.8),.1));coday(hf,-16,18,16,26,8000,.24);day(34,-50,'#ffe6bc',4.2,.55,.34,'#e8dcc0',214,'#fff2dc');light('AREA',(0,1,7),(5,11,1),460,'#ffe9c8',5);cam((-.2,-3.9,3.4),(1.9,13,3.1),27)
def gandhi():
    """Đêm ở ga Pietermaritzburg, 1893: đoàn tàu chạy đi, luật sư trẻ ngồi lại trên chiếc rương."""
    F=stone('ke','#7f7a74','#5a5650',.5,.8,.3,.03);box(70,9,1.0,F,(6,8.2,-.5),bev=.03);box(70,.35,.02,mat('vachke','#d9b64a',.8),(6,12.2,.01),bev=0);box(90,60,.2,stone('dad','#4a4640','#33302c',.6,1,.5,.05),(0,42,-1.1),bev=0);S=mat('ray','#8a8f96',.25,1);[box(90,.12,.14,S,(0,y,-.9),bev=0) for y in(15.0,16.5)];[box(.24,2.4,.1,mat('tavet','#3a2a20',.95),(x,15.7,-1),bev=0) for x in np.arange(-30,34,.9)]
    tauhoa((-9.5,15.7,-.95),math.pi,1.15,6);smoke((-15.5,15.7,2.6),7,1,(1.4,0),dens=.75,col='#a8a4a0',seed=3)
    K=mat('ruong2','#5a3320',.5);B=mat('dongtau','#c08a3a',.25,1);box(1.5,.8,.66,K,(4.9,9.6,.33),(0,0,.1),.04);[box(.08,.83,.69,B,(4.9+d,9.6+.1*d,.33),(0,0,.1),.01) for d in(-.5,.5)];box(.75,.3,.55,K,(6.4,9.9,.28),(0,0,-.2),.04)
    e=au((4.9,9.42,.13),rad(166),1.7,'#56658a',skin=NAU,sit=True,arm=(.10,.34,.82),arm2=(-.12,.34,.80),cv='#8a2f2a');grp((5.9,8.9,0),.3,1.2,[obj('m',lathe('m',smoothprof([(.24,.0),(.2,.012),(.135,.02),(.13,.13),(.09,.155),(.01,.145)],5),mat('vet#2f3644','#2f3644',.8),36),(0,0,.01))])
    # nhà ga
    G=mat('gachga','#9a5038',.85);V=mat('trangga','#e0d4ba',.8);X=emis('cuaga','#ffbf70',1.5);box(14,1,5,G,(14.5,10.5,2.5),bev=0);[(box(1.5,.1,2.5,X,(x,9.97,1.7),bev=0),box(1.9,.12,.2,V,(x,9.95,3.05)),box(.07,.14,2.5,V,(x,9.93,1.7))) for x in(9.3,12.2)];C=mat('cotga','#2f4a44',.5);[tube([(x,7.4,0),(x,7.4,4.2)],.09,C) for x in(8.4,13)];box(13,4.6,.14,mat('maiga','#4a5a58',.6),(14.2,8.6,4.35),(rad(5),0,0))
    box(4.6,.12,.75,mat('bienga','#f0e6d0',.7),(1.1,12.9,2.9),bev=.02);text('PIETERMARITZBURG',(1.1,12.82,2.9),.42,MUC());[tube([(1.1+q*1.9,12.95,0),(1.1+q*1.9,12.95,3.2)],.07,C) for q in(-1,1)]
    for x,y in((6.9,12.0),(-3.8,11.8)): tube([(x,y,0),(x,y,3.9)],.06,C);_s(.2,(x,y,4.1),emis('denga','#ffe0a0',14),(1,1,1.25));light('POINT',(x,y-.35,3.9),(0,0,0),330,'#ffc880',.3)
    au((-2.1,11.3,0),rad(100),1.55,'#2a3040',skin='#e0b898',mu='luoi',arm=(.3,.1,.8));den_(-1.8,11.0,1.25,1.2,40)
    hf=lambda x,y:4.5*fbm(x/30,y/30,4)+np.clip((y-40)/40,0,1)*9*fbm(x/22+5,y/30,4)-3;grid('doi',-90,90,30,120,180,120,hf,stone('doi','#3a4448','#2a3236',.3,1,.4,.05));starry('#121c34','#3a4560',.5,520,lo=12);light('AREA',(-5,-1,10),(4,10,.5),1900,'#93a9e0',8);light('AREA',(1,0,5),(4.9,9.4,1.2),420,'#ffd9a4',2);light('AREA',(0,8,12),(0,16,1),900,'#93a9e0',8);cam((-.3,-3.6,3.0),(1.9,13,2.6),27)
def ambedkar():
    """Mahad, 1927: hàng nghìn người đi xuống bậc đá, cúi vốc nước từ hồ công cộng."""
    hf=lambda x,y:np.where((np.abs(x-2.5)<10.8)&(np.abs(y-18.6)<8.6),-3.,.25*(fbm(x/7,y/7,4)-.5));grid('dat',-90,90,-7,130,320,300,hf,stone('dat','#b58f5c','#8f8a4a',.3,1,.4,.08));S=stone('bacho','#b9a78c','#8a7a64',.8,.95,.35,.04);X,Y=2.5,18.6
    for k in range(5): q=k*.62;z=-.02-.34*k;[box(22.4-2*q,.66,.36,S,(X,Y+u*(8.9-q),z-.16),bev=.02) for u in(-1,1)];[box(.66,18.4-2*q,.36,S,(X+u*(10.9-q),Y,z-.16),bev=.02) for u in(-1,1)]
    box(20,16,.05,water('ho','#3f7f8a',.04,.4,.08),(X,Y,-1.62),bev=0)
    e=au((4.3,11.9,-1.34),rad(205),1.75,'#3d6fa8',skin=NAU,kinh_=True,arm=(.10,.46,1.36),arm2=(-.30,.16,1.0),cv='#b5322a');grp((4.95,11.95,.32),.2,1,[box(.34,.1,.46,mat('biasach','#7a1f1a',.5),bev=.01)])
    r=R(5);C=('#f2ead6','#e9dcc0','#d9c49a','#f6f0e2')
    for i,(x,y,k,s) in enumerate(((1.4,11.9,4,1),(2.7,11.8,4,0),(6.0,11.9,4,1),(7.5,11.8,4,0),(.0,11.2,2.6,1),(8.9,11.3,3,1),(-1.4,11.9,4,0))): z=-.36*k+.1;nguoi((x,y,z),rad(r.uniform(-25,25)),1.45,C[i%4],('#b5452a','#3f6f7a','#d9922c')[i%3],top='khan',skin=('#8a5436','#7a4a30',NAU)[i%3],sit=bool(s),arm=(.08,.5,.5 if s else 1.3),arm2=(-.08,.5,.5 if s else 1.3))
    for i in range(46):
        sd=i%3
        if sd==0: x,y,z,a=X+r.uniform(-9.5,10),Y+8.9+r.uniform(.6,3.5),0,180
        elif sd==1: x,y,z,a=X+10.9+r.uniform(.3,3),Y+r.uniform(-5,8),0,90
        else: x,y,z,a=X-10.9-r.uniform(.3,3.4),Y+r.uniform(-4,8),0,-90
        w=i%5==2;nguoi((x,y,z),rad(a+r.uniform(-25,25)),1.3,C[i%4],None if w else('#b5452a','#3f6f7a','#d9922c','#7a5a7a')[i%4],top='nu' if w else 'khan',ao=('#a8323a','#3f7f6a','#c97a2c')[i%3] if w else None,skin=('#8a5436','#7a4a30',NAU)[i%3])
    for i,(x,c,w,h) in enumerate(((-14,'#d9b88a',8,3),(-5,'#c98a6a',7,3.2),(3.5,'#e6d4ac',8,3),(12.5,'#b9cbb5',7,3.2),(21,'#d9a07a',8,3))): nhatang(x,36+i%2,w,5,h,c);obj('m',roof(w+1.4,6.4,1.6,mat('ngoido','#a8502f',.85),.12,.1),(x,36+i%2,h+.2))
    [co_(x,y,0,h,int(h*3)) for x,y,h in((-16,26,8),(18,27,9),(23,33,8),(-22,32,9))];da(-11.8,14.5,0,6.2,4.2,'#5f8a3f',7,8,2600);mesh_=[mesh_co(x,y,z,c) for x,y,z,c in()]
    day(30,-56,'#ffe2b4',4.8,.4,.3,'#ecdcb8',216,'#fff0d4');light('AREA',(0,2,7),(4,12,-.5),480,'#ffe8c8',5);cam((-.2,2.0,4.9),(2.3,14,.9),24)
def heyinzhen():
    """Tokyo, 1907: căn phòng nhà in, tờ báo Thiên nghĩa vừa ra khỏi máy."""
    COT_=(-12,-6.6,-1.2,4.2,9.6,15);F=stone('chieu','#b5a470','#9a8a58',.8,.9,.2,.02);box(60,34,.3,F,(2,12,-.15),bev=0);[box(.09,30,.01,mat('vienchieu','#3a4a3a',.9),(x,10,.006),bev=0) for x in np.arange(-16,20,3.2)];[box(60,.09,.01,mat('vienchieu','#3a4a3a',.9),(2,y,.006),bev=0) for y in(6.4,11.4,16.2)];W=mat('vachn','#cdb98c',.95);P=mat('cotn2','#4a2f20',.6);box(60,.3,8,W,(2,18,4),bev=0);[box(.28,.5,8,P,(x,17.85,4)) for x in COT_];box(60,.5,.35,P,(2,17.85,5.4));box(60,26,.2,mat('tran','#4a3022',.8),(2,8,7.2),bev=0);cuaso(-3.9,17.8,3.0,4.6,3.6,'#3a4a78',.6);cuaso(12.3,17.8,3.0,4.6,3.6,'#3a4a78',.6)
    # máy in bàn đạp
    I=mat('satin','#23272c',.35,.8);B=mat('dongtau','#c08a3a',.25,1);os=[box(1.5,1.5,.25,I,(0,0,.14)),box(.25,1.2,2.0,I,(-.65,0,1.1)),box(.25,1.2,2.0,I,(.65,0,1.1)),box(1.25,.16,1.25,I,(0,-.25,1.85),(rad(24),0,0)),box(1.15,.05,1.1,mat('giays','#f2ead6',.9),(0,-.37,1.86),(rad(24),0,0),0),obj('d',lathe('d',[(.01,0),(.55,0),(.57,.06),(.01,.08)],B,40),(0,.25,2.75),(rad(-30),0,0)),tube([(-.55,.1,2.2),(.55,.1,2.2)],.13,mat('luumuc','#1a1210',.3)),tube([(1.1,0,1.3),(1.1,-.6,1.3),(1.35,-.6,1.3)],.05,I)];grp((1.9,13.0,0),rad(8),1.2,os+[banhrang((-1.05,0,1.3),.85,I,18,.14,(0,rad(90),0))])
    e=nu((4.5,11.5,0),rad(150),1.75,'#3f5a8a','#a8321f',arm=(.16,.48,1.12));g=bao((4.10,10.60,1.95),(rad(70),0,rad(-30)),1.1);chu('天義',(4.5,10.4,2.5),.01,MUC())
    sam((7.9,13.6,0),rad(165),1.55,'#4a5248',sit=True,arm=(.16,.5,1.0),kinh_=True);table(7.9,12.7,0,2.6,1.1,.75,'#5a3422');[sachhan((8.8,12.7,.75),.1*i,.9,5) for i in(1,)];sachhan((7.7,12.5,.75),rad(180),.9,1,True);den_(6.95,12.6,.75,1.4,170)
    D=mat('day','#c9b48c',.9);tube([(-7,15.2,4.9),(-1,15.2,4.55),(6,15.2,4.55),(13,15.2,4.9)],.02,D);I2=MUC()
    for i,x in enumerate(np.arange(-5.6,12.2,1.55)):
        if i%5==4: continue
        box(1.05,.015,1.45,mat('giaybao','#efe6cc',.95),(x,15.15,3.85),(0,0,.06*((i*7)%3-1)),0);chu('天義',(x+.27,15.12,4.15),.34,mat('sonbao','#a8321f',.8));[box(.03,.006,.95,I2,(x-.38+.11*k,15.13,3.8),bev=0) for k in range(4)]
    r=R(3);[bao((r.uniform(-2.2,7.4),r.uniform(8.2,11.2),.02+.004*i),(0,0,r.uniform(0,6)),.95) for i in range(9)];[[bao((-1.5+.02*(i%3),11.6,.03+.025*i),(0,0,.03*(i%4)),1.15) for i in range(26)]]
    L=emis('denlong','#ffb060',2.4);obj('dl',lathe('dl',smoothprof([(.2,0),(.42,.25),(.42,.65),(.2,.9)],6),L,30),(5.4,11.9,4.6));light('POINT',(5.4,11.2,4.4),(0,0,0),520,'#ffb870',.5);light('AREA',(-5,1,6.6),(3,13,1.5),1500,'#ffe6c8',5);light('AREA',(11,3,6.6),(5,13,1),700,'#aebcec',5);flat('#5a5450',.35);cam((-.2,-2.2,3.2),(2.0,13,2.6),28)
def hushi():
    """Sân Hồng Lâu, Đại học Bắc Kinh, 1919: thầy trẻ đeo kính nói chuyện, sinh viên chuyền tay tạp chí."""
    hf=ground('#a89a7c','#8a8466',.12,120,9,near=12);G=mat('gachdo','#a84a35',.85);V=mat('trangga','#e0d4ba',.8);K=mat('cuab','#2f3a40',.5);os=[box(34,5,11,G,(0,0,5.5)),box(34.6,5.6,.4,V,(0,0,11.1)),box(34.2,5.2,.25,V,(0,0,3.6)),box(7,6.2,12.4,G,(0,0,6.2)),box(7.5,6.6,.4,V,(0,0,12.5)),box(3.2,1.5,.3,V,(0,-3.7,3.2)),box(2.2,.2,2.9,mat('cual','#2a1a12',1),(0,-3.15,1.45))]+[tube([(q*1.4,-4.2,0),(q*1.4,-4.2,3.1)],.15,V) for q in(-1,1)]
    for j in range(3): os+=[u for i in range(13) for x in(-15.6+2.6*i,) if abs(x)>3.7 for u in(box(1.1,.12,1.9,K,(x,-2.53,2+3.5*j),bev=0),box(1.35,.16,.16,V,(x,-2.56,3.02+3.5*j),bev=0),box(.07,.16,1.9,V,(x,-2.56,2+3.5*j),bev=0))]+[box(1.1,.12,1.9,K,(x,-3.13,5.5+3.2*j if j<2 else 0),bev=0) for x in(-2,0,2)]
    grp((4,32,0),0,1,os);S=stone('nen','#b9b2a0','#8a8474',.8,.9,.3,.03);box(2.8,1.8,.5,S,(4.7,13.6,.25),bev=.04)
    sam((4.7,13.5,.5),rad(176),1.65,'#4f6f9a',arm=(.46,.44,1.22),kinh_=True)
    M=mat('tapchi','#c8402a',.7);tc=lambda loc,rot,s=1:grp(loc,rot,s,[box(.36,.03,.5,M,(0,0,0),(rad(-18),0,0),.005),box(.3,.034,.1,mat('giays','#f2ead6',.9),(0,-.055,.14),(rad(-18),0,0),0)])
    for i,(x,y,k,c) in enumerate(((1.4,11.9,'s','#5f6f5a'),(2.6,10.2,'a','#2f3644'),(4.6,9.2,'n','#3f5f7a'),(6.6,9.8,'s','#8a7a5c'),(8.0,11.3,'a','#4a4a3a'),(8.5,13.3,'n','#5a7a6a'),(.9,13.9,'s','#6a5a70'),(6.0,8.2,'s','#4a5a6a'))):
        a=math.atan2(-(4.7-x),13.5-y)
        if k=='s': sam((x,y,0),a,1.5,c,arm=(.16,.42,1.2));i%2==0 and tc((x-.5*math.sin(a),y+.5*math.cos(a)-.1,1.95),a+math.pi)
        elif k=='a': au((x,y,0),a,1.5,c,skin='#dcae88',arm=(.14,.4,1.2),mu='luoi' if i%2 else None);tc((x-.55*math.sin(a),y+.55*math.cos(a)-.1,1.95),a+math.pi)
        else: nu((x,y,0),a,1.45,c,'#2a2a30',arm=(.16,.42,1.2));tc((x-.52*math.sin(a),y+.52*math.cos(a)-.1,1.85),a+math.pi)
    for x,y in((-3.2,12.2),(-4.4,11.0)): sam((x,y,0),rad(-85),1.5,('#8f8a80','#7a6a5a')[x<-4],hair='#a89e90',beard=True,hat='toc',arm=(.24,.3,1.0))
    st=stone('biada','#7f857c','#5c625c',.8,.95,.5,.05);grp((-6.6,15.5,0),.3,1.15,[box(1.3,.35,3.0,st,(0,0,1.9),bev=.06),obj('r',lathe('r',sphere(.95,20,.42),st,40),(0,.1,.35),(0,0,0),(1,1.35,1))]);tree(-9,20,0,8,3.6,'#7f9a4a',6,.16,5,dens=2600);tree(13.8,18,0,8,3.4,'#8aa04f',6,.16,9,dens=2400)
    D=mat('goxe','#4a2c1e',.6);grp((11.6,10.6,0),rad(-65),1.25,[ring(q*.5,0,.6,.6,.035,D,rad(90)) for q in()]+[ring(0,q*.45,.6,.58,.04,D,rad(90)) for q in(-1,1)]+[tube([(.58*math.cos(a),q*.45,.6+.58*math.sin(a)),(-.58*math.cos(a),q*.45,.6-.58*math.sin(a))],.012,D) for q in(-1,1) for a in np.linspace(0,2.8,6)]+[box(.8,.75,.12,mat('nemxe','#a83a2a',.7),(-.05,0,.95)),box(.1,.75,.7,mat('nemxe','#a83a2a',.7),(-.45,0,1.3),(0,rad(-15),0)),tube([(-.3,-.4,.85),(.9,-.4,.85),(2.0,-.35,.35)],.035,D),tube([(-.3,.4,.85),(.9,.4,.85),(2.0,.35,.35)],.035,D)])
    day(30,-56,'#ffe6c0',4.2,.45,.34,'#e6e0cc',214,'#fff2dc');light('AREA',(0,1,7),(4.5,12,1),420,'#ffeacc',5);cam((-.2,-3.9,3.4),(1.9,13,3.4),27)
def liangshuming():
    """Trâu Bình, Sơn Đông, khoảng 1933: bảng đen treo dưới gốc cây, nông dân họp và học chữ."""
    hf=ground('#b59a64','#93864e',.18,120,9,near=12);tree(7.9,16.4,0,8.4,4.4,'#7f9a45',8,.16,4,dens=4600);B=mat('bangden','#26332f',.8);P=mat('goban','#7a4a2c',.5);grp((5.0,15.0,0),rad(-6),1,[box(3.0,.1,1.7,B,(0,0,2.3)),box(3.2,.08,1.9,P,(0,.03,2.3))]+[tube([(q*1.3,.1,0),(q*1.2,.1,3.4)],.06,P) for q in(-1,1)]);T=mat('phan','#f2ecd8',1);[chu(t,(4.1+.85*i,14.86-.09*i,2.4),.72,T,(rad(90),0,rad(-6))) for i,t in enumerate('人人心')]
    sam((2.2,13.5,0),rad(172),1.7,'#6a7078',arm=(.34,.5,1.3),kinh_=True)
    for i,(x,y,k,c) in enumerate(((.6,10.9,'m','#4f6a8a'),(2.1,10.0,'n','#3f5f7a'),(3.7,10.7,'m','#8a7a5c'),(5.2,9.9,'m','#5f6f5a'),(6.8,10.7,'n','#8a4a44'),(8.3,10.0,'m','#4a5a6a'),(9.6,11.4,'m','#7a6a50'),(4.5,8.6,'t','#c9703a'),(7.6,8.9,'t','#5f8a6a'))):
        a=math.atan2(-(4.2-x),14.2-y);s=.95 if k=='t' else 1.4;box(1.0,.35,.32,P,(x,y,.16),(0,0,a),.03)
        if k=='n': nu((x,y,.1),a,s,c,'#2a2a30',sit=True)
        else:
            sam((x,y,.1),a,s,c,sit=True,hair='#1c1512' if i%3 else '#9a9086',skin='#c9946a')
            if k=='m' and i%2==0: obj('nl',lathe('nl',smoothprof([(.40,0),(.25,.12),(.1,.22),(.01,.25)],5),mat('non','#d9b870',.9),30),(x,y,.1+1.32*s),(0,0,0),s)
    sam((10.8,13.2,0),rad(60),1.5,'#4f6a8a',skin='#c9946a',arm=(.2,.35,1.3));tube([(10.4,13.5,0),(10.5,13.6,3.3)],.035,P);ox((-3.6,12.6,0),rad(-70),1.15);grp((-5.9,13.4,0),rad(20),1.2,[wheel(0,q*.7,.6,.6,P,14,rad(90)) for q in(-1,1)]+[box(2.0,1.2,.1,P,(0,0,.8)),box(2,.08,.4,P,(0,.6,1)),box(2,.08,.4,P,(0,-.6,1))]+[_s(.5,(x_,0,1.15),mat('rom','#d9b85a',1),(1,1,.7)) for x_ in(-.5,.1,.6)])
    W=stone('vachd','#c9a474','#a88558',1,1,.3,.03);N=mat('ngoixam','#5f6a6a',.85);[grp((x,y,0),a,s,[box(6,3.4,2.4,W,(0,0,1.2)),obj('m',roof(7.2,4.8,1.5,N,.14,.15),(0,0,2.4)),box(.9,.1,1.7,mat('cual','#2a1a12',1),(0,-1.72,.85)),box(.9,.1,.7,mat('giaycua2','#e6d8b4',.9),(1.8,-1.72,1.4)),box(.9,.1,.7,mat('giaycua2','#e6d8b4',.9),(-1.8,-1.72,1.4))]) for x,y,a,s in((-9,25,.25,1.1),(1.5,29,0,1.1),(17,26,-.3,1.1),(-19,34,.1,1),(11,38,-.1,1))]
    L=mat('luami','#dcb84f',.8);r=R(6);blades([(r.uniform(-24,26),r.uniform(18,24),0) for _ in range(5000)],.8,L,.3,.03,4);coday(hf,-15,17,2,18,4200,.15);xa_nui('#a8ae98');day(26,-54,'#ffdca8',4.6,.45,.32,'#e9dcba',214,'#ffeed0');light('AREA',(0,1,7),(4.5,12,1),460,'#ffe8c4',5);cam((-.2,-3.9,3.4),(1.9,13,3.0),27)
def nhadem(x,y,w,d,h,sd,c='#6a6058'): uvbox(w,d,h,winmat('ht%d'%(sd%3),c,.5,sd%3,2.2),(x,y,-3),9,16)
def mouzongsan():
    """Hồng Kông, khoảng 1960: căn phòng thuê trên cao, ba cuốn Kant, ánh đèn cảng ngoài cửa sổ."""
    F=stone('gachbong','#8a7a68','#6a5c4e',.5,.5,.2,.02);box(40,26,.3,F,(2,10,-.15),bev=0);W=mat('vachhk','#8fa89a',.9);box(13,.3,8,W,(-7.5,16,4),bev=0);box(7,.3,8,W,(13.6,16,4),bev=0);box(11.2,.3,1.3,W,(4.5,16,.65),bev=0);box(11.2,.3,2.6,W,(4.5,16,6.7),bev=0);box(40,20,.2,mat('tranhk','#b9b8a4',.9),(2,8,7.4),bev=0);S=mat('khungsat','#2f4a44',.5);[box(.1,.2,4.1,S,(x,15.95,3.35)) for x in(-1.1,1.7,4.5,7.3,10.1)];[box(11.2,.2,.1,S,(4.5,15.95,z)) for z in(1.3,2.9,5.4)];box(11.6,.9,.12,mat('goban','#7a4a2c',.5),(4.5,15.6,1.3))
    song(-120,120,40,130,-3.4,'#1c3448');r=R(8);[nhadem(x,26+r.uniform(0,6),r.uniform(3,5),4,r.uniform(4.5,8.5),i,('#6a6058','#7a6a5a','#5a6460')[i%3]) for i,x in enumerate(np.arange(-16,30,4.6))];[nhadem(x,135+r.uniform(0,8),r.uniform(5,9),6,r.uniform(8,20),i+1,'#4a5058') for i,x in enumerate(np.arange(-60,90,8))];hf=lambda x,y:-4+24*np.exp(-((x-18)/38)**2)*np.clip((y-145)/25,0,1)*(.7+.5*fbm(x/14,y/14,4));grid('nuihk',-90,120,140,190,180,60,hf,stone('nuihk','#26343c','#1c282f',.3,1,.4,.05))
    thuyen(-3,62,-3.3,2,.3);B=mat('buom#b5523a','#b5523a',.85);obj('b',mesh('b',[(-4.6,62,-1),(-1.2,62,-1),(-1.6,62,3.5),(-3.6,62,4.2)],[(0,1,2,3)],B));[_s(.35,(x,70+i,-2.6),emis('dentau','#ffd890',5)) for i,x in enumerate((-20,-9,6,22,31))]
    table(4.5,12.3,0,4.2,1.7,1.25,'#5a3422');sam((4.6,13.9,.35),rad(178),1.65,'#5f6a72',sit=True,hair='#3a3430',kinh_=True,arm=(.24,.60,1.06));chair_=mat('goghe','#4a2c1e',.5);box(.9,.9,.1,chair_,(4.6,14.0,.75));box(.9,.08,1.3,chair_,(4.6,14.45,1.5))
    for i,c in enumerate(('#7a2f2a','#2f4f6e','#3f5f48')): box(1.0,.72,.24,mat('kant'+c,c,.5),(6.0,12.5,1.38+.25*i),(0,0,.08*(i-1)),.02);box(.94,.66,.17,mat('giays','#f2ead6',.9),(6.03,12.47,1.38+.25*i),(0,0,.08*(i-1)),0);text('KANT '+'III'[:i+1],(6.0+.03*(i-1),12.125+.0*i,1.38+.25*i),.15,mat('chuvang','#e6c060',.4),(rad(90),0,.08*(i-1)))
    bao((4.3,11.9,1.27),(0,0,rad(180)),.95);[box(.55,.75,.012,mat('giays','#f2ead6',.9),(3.4+.05*i,12.3+.03*i,1.265+.014*i),(0,0,.1*i),0) for i in range(6)];but((4.3,12.35,1.85),.4,1.0);G=mat('dendan','#3f6a50',.35);grp((2.9,12.7,1.25),0,1.25,[obj('d',lathe('d',[(.01,0),(.2,0),(.18,.05),(.03,.07),(.03,.55),(.01,.55)],mat('dongtau','#c08a3a',.25,1),24)),obj('c',lathe('c',smoothprof([(.33,.5),(.26,.62),(.1,.70),(.01,.71)],5),G,30)),_s(.07,(0,0,.52),emis('bongden','#ffe0a0',20))]);light('POINT',(3.0,12.4,1.85),(0,0,0),210,'#ffcf90',.2);light('SPOT',(2.9,12.6,3.2),(4.6,13.2,1.3),420,'#ffd8a0',.5)
    P=mat('phich','#c8402a',.35);obj('ph',lathe('ph',smoothprof([(.2,0),(.22,.7),(.12,.95),(.1,1.08),(.01,1.1)],6),P,28),(8.3,15.4,1.36));cup((7.5,15.4,1.37),1.1);[sachhan((1.0+.72*(i%2),13.2+.8*(i//2),0),.1*i,1.25,6+3*(i%3)) for i in range(4)];K=mat('gokesach','#5a2f1c',.6);B2=[mat('bs%d'%i,c,.85) for i,c in enumerate(('#2f4f6e','#3f6a72','#b5a070','#5a4a6a','#8a3a2a'))]
    for k in range(5):
        box(4.2,.9,.09,K,(-4.0,15.4,.3+1.05*k));u=-1.95
        while u<1.8 and k<4: w=r.uniform(.16,.34);box(w*.94,.6,r.uniform(.55,.8),r.choice(B2),(-4+u+w/2,15.3,.72+1.05*k),bev=.01);u+=w
    for q in(-1,1): box(.1,.9,4.6,K,(-4+q*2.1,15.4,2.5))
    box(3.6,1.6,.5,mat('giuong','#4a5a5a',.6),(10.9,13.4,.6));box(3.5,1.5,.25,mat('chan','#b5452a',.9),(10.9,13.4,.95),bev=.08);box(.9,1.1,.22,mat('goi','#ece2ca',.9),(12.1,13.4,1.15),bev=.09);l=box(1.0,.03,2.2,mat('giays','#f2ead6',.9),(-.2+12.6,15.8,4.1),bev=0);chu('一心',(12.4,15.76,4.1),.75,MUC())
    sky_=starry('#141e38','#4a4a6a',.5,120,lo=30);light('AREA',(-5,0,6.8),(4,13,1),1900,'#b4c2e4',5);light('AREA',(9,2,6.8),(5,13,1),1200,'#ffdcb0',5);cam((-.2,-1.0,3.3),(2.0,13,2.9),27)

# ---------- Tư tưởng ----------
def idea_tagore():
    """Trái: người ta hát múa quanh gốc cây. Phải: cái máy quốc gia nuốt người nhiều màu, nhả ra người cùng một màu."""
    hf=lambda x,y:.25*(fbm(x/7,y/7,4)-.5);M=stone('dat','#b08a50','#7f8a46',.25,1,.4,.08);grid('dat',-90,90,-7,130,300,260,hf,M)
    da(-7.3,15.2,0,7.0,4.6,'#5f8f3f',5,10,3600)
    for i in range(8): a=i*.785+.2;x,y=-6.9+2.5*math.cos(a),12.4+2.0*math.sin(a);g=i%2;c=('#d8402a','#e9a83a','#3f8f7a','#f0e6cf','#c9567a','#e0803a','#4f7fa8','#f0e6cf')[i];nguoi((x,y,0),math.atan2(-(-6.9-x),12.4-y),1.3,c,ao=c if g else None,c2=None if g else '#d9822c',top='nu' if g else 'bui',arm=(.52,.05,1.35),arm2=(-.52,.05,1.35),skin=('#a8714a','#8a5436','#c08a5c')[i%3])
    nguoi((-6.9,12.4,0),rad(180),1.25,'#f0e6cf',SAF,top='khan',sit=True,arm=(.3,.42,.55),arm2=(-.3,.42,.55));obj('tr',lathe('tr',smoothprof([(.14,-.4),(.2,0),(.14,.4)],5),mat('trong','#a8502e',.5),24),(-6.9,11.9,.35),(0,rad(90),0));e=nguoi((-10.6,9.9,0),rad(-50),1.3,'#a8323a',ao='#a8323a',top='nu',arm=(.18,.42,1.2));table(-9.3,10.6,0,1.5,.9,.6,'#8a5a34');[_s(.13,(-9.7+.28*i,10.5+.1*(i%2),.68),mat('xoai','#f0b03a',.4),(1,.8,.9)) for i in range(4)]
    # cái máy
    I=mat('may','#3f4a54',.4,.75);D=mat('dongtau','#c08a3a',.25,1);R_=mat('sonmay','#a8321f',.45);X,Y=6.6,14.6;box(6.4,3.2,4.4,I,(X,Y,2.9),bev=.06);box(6.7,3.5,.25,R_,(X,Y,5.15));box(6.7,3.5,.25,R_,(X,Y,.75));[_s(.07,(X-3.0+.5*i,Y-1.66,z),D) for i in range(13) for z in(4.85,1.1)]
    [banhrang((X+dx,Y-1.85,z),q,m,n,.28) for dx,z,q,m,n in((-1.15,3.35,1.1,D,16),(.85,2.45,.9,R_,13),(1.75,4.05,.72,D,11),(-2.45,2.0,.55,R_,9))];[(obj('ok',lathe('ok',[(.34,0),(.3,2.2),(.44,2.35),(.38,2.4),(.01,2.4)],I,26),(X+dx,Y+.4,5.2)),smoke((X+dx,Y+.4,7.5),6.5,1,(1.2,0),dens=.75,col='#4a4440',seed=i)) for i,dx in enumerate((-2.1,-.6,.9))]
    G=mat('bangtai','#23262a',.8);box(4.0,1.5,.16,G,(X-5.0,Y-.2,.72));box(4.2,1.5,.16,G,(X+5.2,Y-.2,.72));[tube([(X+u,Y-.95,.6),(X+u,Y+.55,.6)],.14,D) for u in(-6.7,-5.6,-4.5,-3.6,3.6,4.7,5.8,6.9)];box(.3,1.7,2.6,mat('toi','#14100e',1),(X-3.15,Y-.2,2.1));box(.3,1.7,2.6,mat('toi','#14100e',1),(X+3.15,Y-.2,2.1))
    for i,(u,c) in enumerate(((-6.3,'#3f8f7a'),(-5.2,'#d8402a'),(-4.1,'#e9a83a'))): nguoi((X+u,Y-.3,.8),rad(-90),1.15,c,ao=c if i%2 else None,c2=None if i%2 else '#f0e6cf',top='nu' if i%2 else 'khan',skin=NAU)
    for u in(4.0,5.0,6.0,7.0): au((X+u,Y-.3,.8),rad(-90),1.15,'#6f757a',skin='#9a9a98',hair='#5a5e62',cv='#4a4e52',mu='linh')
    for i in range(10): au((8.3+.95*(i%5),10.0+1.15*(i//5),0),rad(180),1.1,'#6f757a',skin='#9a9a98',hair='#5a5e62',cv='#4a4e52',mu='linh')
    tube([(X+2.7,Y,5.2),(X+2.7,Y,9.2)],.06,D);mesh_co(X+2.7,Y,9.1,'#6f757a',2.2,1.2)
    # cái máy thứ hai đang dựng
    gx,gy=-.3,30;W=mat('giangiao','#a8804a',.9);box(5,3,3.2,I,(gx,gy,2),bev=.05);banhrang((gx-.8,gy-1.7,2.4),1.0,D,15,.25);[tube([(gx+u,gy-2.1,0),(gx+u,gy-2.1,6.2)],.07,W) for u in(-3.2,-1.1,1.1,3.2)];[tube([(gx-3.4,gy-2.1,z),(gx+3.4,gy-2.1,z)],.06,W) for z in(1.8,3.8,5.6)];[nguoi((gx+u,gy-2.3,z),rad(a),1.3,'#f0e6cf',SAF,top='khan',arm=(.2,.3,1.9)) for u,z,a in((-2,3.85,0),(1.8,1.85,20),(.4,3.85,-10))]
    nguoi((0,8.4,0),rad(-30),1.5,'#8a7355',ao='#8a7355',hair='#e9e3d8',beard=True,top='xoa',skin='#c08a5c',arm=(.12,.3,1.1));coday(hf,-15,3,2,16,4200,.2,lambda p:p[0]>-2+3*random.random());co_(-13.5,20,0,7.5,4);day(23,-60,'#ffdcae',4.4,.5,.3,'#e8d4b0',213,'#ffecce');light('AREA',(5,2,9),(7,14,2),620,'#dce4f0',6);light('AREA',(-6,1,8),(-7,12,1),420,'#ffe2b0',5);cam((0,-4.7,4.0),(0,13,3.4),26)
def idea_gandhi():
    """Bờ biển Dandi: hàng người áo trắng tay không đi tới, Gandhi nhặt nắm muối, cảnh sát giơ gậy, một người đã buông gậy xuống."""
    hf=lambda x,y:np.clip((18.5-y+1.2*np.sin(x/6))*.10,-1.2,.5)+.16*(fbm(x/4,y/4,4)-.5);grid('catb',-70,70,-7,60,280,240,hf,stone('catb','#d9bd8a','#b9965f',.4,1,.4,.06));song(-200,200,19.2,300,-.05,'#4f93a0');H=lambda x,y:max(-.05,float(Hh(hf,x,y)));S=mat('muoi','#fbf8f0',.6,Emission_Color=hexc('#ffffff'),Emission_Strength=.12)
    r=R(3);[_s(r.uniform(.14,.42),(r.uniform(-3.5,3.2),r.uniform(11,15.5),.28),S,(1.7,1.2,.28)) for _ in range(46)];T=mat('trang','#f6f0e2',.85)
    X,Y=0,11.6;e=nguoi((X,Y,H(X,Y)),rad(176),1.75,'#f6f0e2','#f6f0e2',top='troc',hair='#cfc8ba',skin='#9a6440',arm=(.34,.34,1.95),arm2=(-.34,.16,1.1));kinh(e);[_s(.05+.02*(i%2),(X-.60+.06*(i%3-1),Y-.60+.04*i%3*.1,H(X,Y)+3.52+.05*(i%2)),S) for i in range(5)];light('SPOT',(-1,5,8),(X,Y,2),900,'#ffe6bc',.35);tube([(X+.62,Y-.28,H(X,Y)),(X+.66,Y-.3,H(X,Y)+2.7)],.032,mat('gay','#5a3a20',.8))
    for i in range(20): x=-2.9-.92*(i//2)-.25*(i%2);y=12.2+1.35*(i%2)+.24*(i//2);w=i in(3,8,13);nguoi((x,y,H(x,y)),rad(-90+r.uniform(-8,8)),1.45,'#f6f0e2',None if w else '#f6f0e2',ao='#f6f0e2' if w else None,top='nu' if w else 'khan',skin=('#8a5436','#a8714a','#7a4a30')[i%3],arm=(.18,.22,.9),arm2=(-.18,.1,.9))
    for i,(x,y,a) in enumerate(((5.4,12.0,88),(6.6,13.4,90),(7.6,12.0,92),(8.8,13.5,90),(9.9,12.1,90),(11.1,13.6,90))): au((x,y,H(x,y)),rad(a),1.5,'#a8925c',skin=('#a8714a','#e0b898')[i%3==1],mu='linh',arm=(.28,.22,2.0),cv='#6a5a38');z=H(x,y)+3.0;tube([(x-.32,y+.42,z-.1),(x-.95,y+.42,z+.9)],.045,mat('gaygo','#6a3f22',.6))
    x,y=3.7,10.2;au((x,y,H(x,y)),rad(75),1.5,'#a8925c',skin=NAU,hair='#1c1512',arm=(.2,.16,.85),arm2=(-.12,.30,1.36),cv='#6a5a38');tube([(x-1.3,y-.9,H(x,y)+.06),(x-.1,y-1.2,H(x,y)+.06)],.045,mat('gaygo','#6a3f22',.6));obj('m',lathe('m',smoothprof([(.3,-.02),(.22,.03),(.2,.15),(.1,.24),(.01,.25)],5),mat('mulinh','#c9b27c',.7),32),(x+.9,y-.6,H(x,y)+.03))
    x,y=2.1,10.5;nguoi((x,y,H(x,y)),rad(-80),1.45,'#f6f0e2','#f6f0e2',sit=True,top='xoa',skin='#8a5436',arm=(.06,.36,1.0),arm2=(-.06,.36,1.0));box(.5,.02,.16,mat('bang','#c8402a',.9),(x,y,0),bev=0).hide_render=True
    for x,y,s in((-12,42,1.2),(9,56,1.3),(20,48,1.1)): thuyen(x,y,-.05,s*1.4,.2);obj('b',mesh('b',[(x-.2,y,1),(x+2.6*s,y,1),(x-.2,y,5.4*s)],[(0,1,2)],mat('buom#f0e2c0','#f0e2c0',.85)))
    [co_(x,y,H(x,y),h,int(h*3)) for x,y,h in((-14,17,8),(15.5,17,8.5),(-17.5,19,9))];day(14,-50,'#ffcb90',5.0,.45,.3,'#f0d8b0',322,'#ffe4c0');cam((0,-4.6,3.8),(0,13,2.9),26)
def idea_ambedkar():
    """Toà tháp nhiều tầng không có cầu thang; bên phải, mọi người đứng chung một mặt đất."""
    hf=ground('#a58c5c','#7f7a46',.15,120,9);X,Y=-4.6,14.6;S=stone('thapda','#c9b08a','#9a8260',.7,.95,.35,.04);K=mat('toi','#1c130e',1);z=0;r=R(4)
    T=((4.6,2.0,'#8a7a5c','#6a5a48'),(3.75,1.95,'#5f7f6a','#4a6a58'),(2.95,1.9,'#b5713a','#9a5a2c'),(2.15,1.9,'#a8321f','#8a2818'),(1.35,2.0,'#f0e0b0','#e0a63a'))
    for k,(q,h,c,c2) in enumerate(T):
        obj('t',lathe('t',[(q,0),(q,h-.18),(q+.18,h-.16),(q+.18,h),(.01,h)],stone('tang%d'%k,c,c2,.8,.9,.3,.03),60),(X,Y,z),(0,0,0),(1,.75,1))
        for a in np.linspace(3.5,5.92,6-k if k<4 else 2): box(.5,.16,.9,emis('cuat%d'%k,'#ffc878',.25+.35*k),(X+(q+.0)*math.cos(a),Y+(q)*.75*math.sin(a),z+h*.48),(0,0,a+rad(90)),.02)
        z+=h;q2=T[k+1][0] if k<4 else .2;m=(q+q2)/2+.05;n=(7,6,5,4,1)[k]
        for i in range(n):
            a=4.71 if n==1 else 3.5+2.42*i/(n-1);x,y=X+m*math.cos(a),Y+m*.75*math.sin(a)
            if k==4: x,y=X,Y-.2
            w=(i+k)%3==1;cc=(('#8f8068','#7a6e5c'),('#7f9f84','#5f7f6a'),('#d98a4a','#b5713a'),('#c94a34','#a8321f'),('#f6ecd0','#f6ecd0'))[k][i%2];nguoi((x,y,z),a-rad(90),(1.0,.98,.96,.94,1.15)[k],cc,None if w else('#e0a63a' if k>2 else '#d8cbb0'),ao=cc if w else None,top='nu' if w else('bui' if k==4 else 'khan'),skin=('#7a4a30','#8a5436','#9a6440','#a8714a','#c08a5c')[k],arm=(.1,.36,.95) if i%2 else(.24,.42,1.1),arm2=None if i%2 else(-.24,.14,.86))
    # người dưới cùng khiêng cả tháp
    for a in(3.35,3.85,4.35,5.05,5.55,6.05): x,y=X+5.2*math.cos(a),Y+5.2*.75*math.sin(a);nguoi((x,y,0),a+rad(90),1.2,'#6a5f50','#5a5044',top='xoa',skin='#6a4028',arm=(.2,.36,1.95),arm2=(-.2,.36,1.95))
    # phải: cùng một mặt đất, mỗi người một việc
    C=(6.9,13.0);obj('th',lathe('th',[(.01,.03),(3.3,.03),(3.35,0)],mat('thamxanh','#3a66a0',.95),60),(*C,0),(0,0,0),(1,.8,1));[obj('v',lathe('v',[(2.9,.04),(3.05,.045)],mat('thamv','#f0e0b0',.95),60),(*C,0),(0,0,0),(1,.8,1))]
    for i in range(9): a=i*.698;x,y=C[0]+2.35*math.cos(a),C[1]+1.9*math.sin(a);k=i%3;c=('#e9a83a','#3f8f7a','#d8402a','#f0e6cf','#c9567a','#4f7fa8')[i%6];t=math.atan2(-(C[0]-x),C[1]-y);(au((x,y,.03),t,1.3,'#4a6a8a',skin=NAU,arm=(.5,.05,1.1),arm2=(-.5,.05,1.1)) if k==2 else nguoi((x,y,.03),t,1.3,c,ao=c if k==1 else None,c2='#f0e6cf' if k==0 else None,top='nu' if k==1 else 'khan',skin=('#7a4a30','#a8714a','#8a5436')[i%3],arm=(.5,.05,1.1),arm2=(-.5,.05,1.1)))
    jar(6.3,13.1,.03,1.1);jar(7.2,13.4,.03,.9,'#8a5a3a');grp((7.6,12.7,.03),.3,1,[box(.5,.5,.5,mat('goban','#7a4a2c',.5),(0,0,.25)),tube([(-.1,0,.5),(.35,0,.75)],.04,mat('gaygo','#6a3f22',.6))])
    au((1.0,9.0,0),rad(38),1.65,'#3d6fa8',skin=NAU,kinh_=True,arm=(.30,.52,1.5),arm2=(-.1,.34,1.15),cv='#b5322a');grp((.62,9.1,2.0),rad(38),1.1,[box(.3,.1,.4,mat('biasach','#7a1f1a',.5),bev=.01)])
    G=mat('thang','#a8804a',.8);[tube([(-.5+u,11.2,0.03),(3.0+u,11.9,.05)],.06,G) for u in(0,)];da(13.0,18.5,0,6,3.6,'#5f8a3f',7,8,2400);[co_(x,y,0,h,int(h*3)) for x,y,h in((-14,21,8),(11,30,8),(18,28,9))];coday(hf,-15,17,2,18,5200,.18,lambda p:math.hypot(p[0]-6.9,p[1]-13)<3.4 or math.hypot(p[0]+4.6,p[1]-14.6)<5)
    day(27,-50,'#ffe0b0',4.5,.45,.3,'#e8dabc',214,'#fff0d4');light('AREA',(-5,0,10),(-4,14,5),760,'#ffe6c8',6);cam((0,-4.9,4.9),(0,13,4.3),26)
def idea_heyinzhen():
    """Hai đứa bé giống hệt nhau, một con dấu khổng lồ đóng chữ nam, chữ nữ, và hai con đường một lên một xuống."""
    F=stone('san2','#a89a80','#8a7c64',.5,.8,.3,.03);box(90,50,.3,F,(0,20,-.15),bev=0);XA='#3f6a9a';DO='#b5402f';r=R(5)
    obj('th',lathe('th',[(.01,.03),(1.9,.03),(1.95,0)],mat('thamk2','#e9dcc0',.95),60),(0,9.9,0),(0,0,0),(1,.7,1))
    for q in(-1,1): nho((q*.72,9.9,.03),rad(180),1.05,'#f0e4c8','#c9a86a',beard=False,hat='toc',sit=True);_s(.13,(q*.30,9.1,.15),mat('bongdo','#e0a63a',.4))
    # con dấu kép
    J=mat('ngocdau','#d9cba4',.35);V=mat('vangn','#e0a63a',.25,1)
    for q,t,c in((-1,'女',DO),(1,'男',XA)): box(1.7,1.7,1.5,mat('dau'+c,c,.5),(q*1.5,13.2,4.6),bev=.08);box(1.5,.05,1.25,mat('giays','#f2ead6',.9),(q*1.5,12.33,4.6),bev=.02);chu(t,(q*1.5,12.28,4.6),1.05,mat('muc'+c,c,.7));tube([(q*1.5,13.2,5.35),(q*1.5,13.2,6.9)],.16,V)
    tube([(-3.3,13.2,6.9),(3.3,13.2,6.9)],.2,V);[tube([(q*3.3,13.2,0),(q*3.3,13.2,6.9)],.24,mat('cotson','#8f2f22',.5)) for q in(-1,1)];obj('bn',lathe('bn',sphere(.45,20),V,30),(0,13.2,7.3))
    # nền: sách vở, nghi lễ, luật
    [sachhan((-2.3+.75*(i%7),14.6+.8*(i//7),0),.05*(i%3-1),1.4,5+2*(i%3)) for i in range(14)]
    # phải: đường lên, bục cao
    B=mat('ducxanh',XA,.85);W=stone('nen','#b9b2a0','#8a8474',.8,.9,.3,.03)
    for k in range(7): box(.9,2.4,.34*(k+1),W,(3.7+.9*k,11.9+.15*k,.17*(k+1)),bev=.03);box(.9,1.3,.02,B,(3.7+.9*k,11.9+.15*k,.34*(k+1)+.01),bev=0)
    box(4.2,4.2,2.5,W,(11.2,14,1.25),bev=.05);nho((11.0,13.2,2.5),rad(150),1.5,XA,'#e0a63a',beard=True,hat='cao',arm=(.3,.45,1.35));sachhan((12.2,13.2,2.5),.1,1.2,6);ngua((12.3,15.2,2.5),rad(70),1.1,'#8a5a38');[sam((3.9+1.8*i,11.8+.25*i,.36+.68*i),rad(-90),.95+.15*i,XA,arm=(.2,.4,1.2)) for i in range(3)]
    # trái: đường xuống, sân kín
    obj('ho',lathe('ho',[(.01,0)],F,8)) if 0 else None;R2=mat('ducdo',DO,.85);box(5.4,1.4,.02,R2,(-5.2,11.6,.02),(0,0,rad(-8)),0);X,Y=-9.9,13.6;G=mat('tuongsan','#6a5a50',.9);[box(6.2,.3,2.6,G,(X,Y+2.3,1.3)),box(.3,4.6,2.6,G,(X-3.1,Y,1.3)),box(.3,2.2,2.6,G,(X+3.1,Y+1.2,1.3))];[box(.09,.09,2.5,mat('satso','#2f2a28',.4,.7),(X-3.0+.5*i,Y-2.3,1.25),bev=0) for i in range(9)];box(4.4,.12,.12,mat('satso','#2f2a28',.4,.7),(X-1,Y-2.3,2.5),bev=0)
    nu((X+1.6,Y+.2,0),rad(165),1.4,DO,'#3a2a2a',arm=(.18,.42,1.0));tube([(X+1.25,Y-.45,0),(X+1.45,Y-.35,2.1)],.035,mat('gay','#5a3a20',.8));obj('ch',lathe('ch',[(.3,0),(.1,.45),(.01,.5)],mat('rom','#d9b85a',1),20),(X+1.24,Y-.47,0));nu((X-1.1,Y+.6,0),rad(170),1.35,'#a8605a','#3a2a2a',sit=True);P=mat('goban','#7a4a2c',.5);grp((X-1.2,Y-.6,0),0,1,[box(1.5,.1,.1,P,(0,0,1.25)),box(1.5,.1,.1,P,(0,0,.35))]+[box(.1,.1,1.6,P,(q*.75,0,.8)) for q in(-1,1)]+[tube([(-.65+.1*i,0,.35),(-.65+.1*i,0,1.25)],.008,mat('soi','#f0e0c0',.9)) for i in range(14)]);jar(X+2.5,Y+1.4,0,1);[nu((-3.9-1.7*i,11.0+.35*i,0),rad(90),.95+.17*i,DO,'#3a2a2a',arm=(.1,.36,1.0)) for i in range(2)]
    nu((2.9,8.6,0),rad(48),1.55,'#4a5f96','#e0a63a',arm=(.16,.48,1.35))
    starry('#4a3a4a','#a07a66',.8,30,lo=40);light('AREA',(-7,0,11),(-3,13,1),2600,'#ffe6cc',7);light('AREA',(8,1,11),(5,13,2),1900,'#dce6f8',7);light('SPOT',(0,4,10),(0,10,0),1400,'#fff0d0',.5);cam((0,-4.4,4.7),(0,13,3.0),27)
def bongnoi(loc,s,chu_,c='#f6efdc',ty=1):
    """Ô lời nói."""
    M=mat('bongnoi'+c,c,.8);os=[box(1.5,.12,.85,M,(0,0,0),bev=.05),obj('d',mesh('d',[(ty*.25,0,-.4),(ty*.6,0,-.4),(ty*.62,0,-.8)],[(0,1,2)],M))]+chu_;return grp(loc,0,s,os)
def idea_hushi():
    """Trái: tấm bia cổ và người học trò còng lưng chép. Phải: cả chợ cầm báo, ai cũng nói, ai cũng cãi được."""
    hf=ground('#a8987a','#8a8060',.12,120,9);S=stone('biada','#7f857c','#5c625c',.8,.95,.5,.05);X,Y=-7.0,15.0;box(7,4.4,.5,S,(X,Y+.2,.25),bev=.05);obj('r',lathe('r',sphere(1.7,24,.45),S,50,lambda t,z:1+.03*math.sin(9*t)),(X,Y+.1,1.0),(0,0,0),(1.15,1.2,1));_s(.5,(X,Y-2.1,1.2),S,(.9,1.2,.9));[_s(.35,(X+q*1.6,Y-1.0,.7),S,(1,1.4,.7)) for q in(-1,1)];box(2.6,.55,5.0,S,(X,Y+.2,4.0),bev=.08);obj('dm',lathe('dm',smoothprof([(1.5,0),(1.6,.3),(1.1,.9),(.01,1.1)],6),S,40),(X,Y+.2,6.4),(0,0,0),(1,.34,1));I=mat('khac','#2f342f',1);[chu(t,(X+.95-.63*i,Y-.09,4.15),.56,I) for i,t in enumerate(('乾稱父坤稱','母民吾同胞','物吾與也人','心道理天一'))]
    for i,(x,y) in enumerate(((-9.6,11.1),(-7.7,10.6),(-5.8,11.0))): nho((x,y,0),rad(-4+4*i),1.35,('#7a7468','#8a8272','#6a6a66')[i],'#3a3a38','#b5ab9b' if i!=1 else '#1f1712',i!=1,'tu',sit=True,arm=(.16,.5,.95));table(x,y+.95,0,1.2,.6,.5,'#4a3426');sachhan((x,y+.95,.5),0,.75,1,True);[sachhan((x-.9,y+.2,0),.1,.9,6+2*i)]
    thong(-12.6,16,7,4,'#5a6a58');suong([(-8,18.5,5,3.2),(-11,18,3,3)],'#dcd8c8',.3)
    # chợ
    for x,y,c,c2 in((3.6,17.6,'#c8402a','#f0e6cf'),(8.0,18.0,'#3f7f8a','#f0e6cf'),(12.4,17.4,'#e0a63a','#f0e6cf')): P=mat('goban','#7a4a2c',.5);[tube([(x+u,y+v,0),(x+u,y+v,2.9)],.06,P) for u in(-1.7,1.7) for v in(-.9,.9)];[box(.5,2.7,.05,mat('mai'+(c if i%2 else c2),c if i%2 else c2,.8),(x-1.75+.5*i,y,3.05),(rad(14),0,0),0) for i in range(8)];table(x,y-.5,0,3.0,1.0,.9,'#8a5a34');[_s(.17,(x-1.2+.34*i,y-.6+.2*(i%2),1.0),mat('qua%d'%(i%3),('#d8402a','#7fa83f','#f0b03a')[i%3],.45)) for i in range(8)]
    N=(('a',2.5,12.9,-50,'#4a5a6a'),('n',4.2,13.9,160,'#a8524a'),('s',5.7,12.5,60,'#4f6f9a'),('m',7.4,13.7,-140,'#8a7a5c'),('n',9.0,12.4,70,'#3f7f6a'),('a',10.6,13.6,130,'#7a4a3a'),('t',3.9,11.4,-60,'#e0803a'),('m',8.0,10.9,20,'#5f6f5a'),('t',10.0,10.9,40,'#c9567a'))
    for i,(k,x,y,a,c) in enumerate(N):
        s=.95 if k=='t' else 1.4;t=rad(a);ar=(.18,.44,1.25)
        if k=='a': au((x,y,0),t,s,c,skin='#dcae88',mu='luoi' if i else 'phot',arm=ar,arm2=(-.18,.44,1.25))
        elif k=='n': nu((x,y,0),t,s,c,'#2a2a30',arm=ar)
        else: sam((x,y,0),t,s,c,skin='#c9946a',arm=ar)
        bao((x-.56*s*math.sin(t),y+.56*s*math.cos(t),1.30*s),(rad(62),0,t+math.pi),.62*s)
    W=mat('goxe','#4a2c1e',.6);V=[tube([(-.45+.45*j,-.08,.05),(-.35+.45*j,-.08,.05)],.05,MUC()) for j in range(3)];M_=MUC()
    bongnoi((3.1,13.3,4.1),1.15,[box(.9-.3*j,.02,.07,M_,(-.1,-.07,.18-.2*j),bev=0) for j in range(3)]);bongnoi((6.1,13.0,4.7),1.25,[text('?',(0,-.07,0),.7,mat('hoid','#c8402a',.7))],'#ffe09a');bongnoi((9.0,13.0,4.2),1.2,[text('!',(0,-.07,0),.7,mat('hoix','#3f7f8a',.7))]);bongnoi((11.3,13.8,4.8),1.1,[box(.9-.25*(j%2),.02,.07,M_,(0,-.07,.18-.2*j),bev=0) for j in range(3)],'#ffe09a',-1)
    sam((0,8.5,0),rad(-12),1.6,'#4f6f9a',arm=(.34,.5,1.3),kinh_=True);[bao((-1.9+.55*i+.1*math.sin(i*3),10.4+.35*i,2.4+.4*math.sin(i*1.4)+.18*i),(rad(40+30*math.sin(i*2)),rad(20*math.cos(i)),i*1.1),.6) for i in range(8)]
    [nhatang(x,30,w,5,h,c) for x,w,h,c in((1,7,6,'#c98a6a'),(8.5,6.5,7.5,'#d9b88a'),(16,7,6,'#b9a48c'))];dientin([(-1.2,24),(13.5,24),(28,24)],8);coday(hf,-15,2,2,18,3600,.2,lambda p:p[0]>-3+4*random.random());day(28,-52,'#ffe4b8',4.4,.45,.32,'#e8dfc8',214,'#fff0d6');light('AREA',(6,1,8),(7,13,1),460,'#ffe8c4',5);cam((0,-4.7,4.0),(0,13,3.3),26)
def idea_liangshuming():
    """Một con sông chắn ngang, ba cách đáp: bắc cầu, ở lại sửa vườn bên sông, hoặc quay lại hỏi vì sao mình muốn sang."""
    hf=lambda x,y:np.clip((np.abs(y-20.5-.9*np.sin(x/5))-3.0)*.35,-1.0,.0)+.3*(fbm(x/7,y/7,4)-.5)+np.clip((y-34)/30,0,1)*5*fbm(x/16,y/16,4);grid('dat',-90,90,-7,130,320,300,hf,stone('dat','#9a9a58','#74803f',.25,1,.4,.08));song(-140,140,14,30,-.55,'#4f8f9a');H=lambda x,y:float(Hh(hf,x,y));L=mat('duongd','#d9c08a',1)
    for pts in([(0,6.5),(0,9),(-4.5,11.5),(-8.2,15.5)],[(0,9),(.2,12),(.6,14.2)],[(0,9),(3.6,10.6),(8.2,11.8),(12,16)]):
        P=[Vector((a,b,0)) for a,b in pts];Q=[]
        for i in range(len(P)-1): Q+=[P[i].lerp(P[i+1],t) for t in np.linspace(0,1,14)[:-1]]
        Q+=[P[-1]];V=[];[V.extend([(p.x-.5*d.y,p.y+.5*d.x,H(p.x-.5*d.y,p.y+.5*d.x)+.05),(p.x+.5*d.y,p.y-.5*d.x,H(p.x+.5*d.y,p.y-.5*d.x)+.05)]) for p,d in((Q[i],((Q[min(i+1,len(Q)-1)]-Q[max(i-1,0)]).normalized())) for i in range(len(Q)))];obj('d',mesh('d',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(Q)-1)],L))
    # trái: cây cầu sắt đang bắc
    I=mat('thepcau','#a8402a',.45,.4);G=mat('mat','#6a5a48',.9);x0=-8.4
    for u in(-1,1):
        [tube([(x0+u*.95,15.6+1.3*i,.5),(x0+u*.95,15.6+1.3*i,2.3)],.07,I) for i in range(7)];tube([(x0+u*.95,15.6,2.3),(x0+u*.95,23.4,2.3)],.08,I);tube([(x0+u*.95,15.0,.5),(x0+u*.95,23.6,.5)],.1,I);[tube([(x0+u*.95,15.6+1.3*i,.5 if i%2 else 2.3),(x0+u*.95,16.9+1.3*i,2.3 if i%2 else .5)],.05,I) for i in range(6)]
    box(1.9,8.4,.12,G,(x0,19.4,.5));tube([(x0-2.4,16.0,-.3),(x0-2.4,16.0,6.0)],.11,I);tube([(x0-3.2,16,5.7),(x0+1.8,19.8,6.9)],.1,I);tube([(x0+1.0,19.2,6.7),(x0+1.0,19.2,3.6)],.02,MUC());box(.9,.9,.3,I,(x0+1.0,19.2,3.5));[au((x0+u,y,z),rad(a),1.35,c,skin=s,mu='luoi' if c!='#3a4658' else 'phot',arm=ar) for u,y,z,a,c,s,ar in((.3,18.4,.56,0,'#8a5a3a','#e0b898',(.25,.3,1.95)),(-.4,16.6,.56,-10,'#4a6a8a','#e0b898',(.2,.4,1.2)),(1.9,13.9,.0,20,'#3a4658','#e0b898',(.3,.45,1.4)))];[grp((x0+2.3+.3*i,12.7,H(-6,12.7)),.2,1,[box(.25,1.6,.12,G,(0,0,.06+.13*(i%3)))]) for i in range(5)];banhrang((x0-1.5,12.9,.75),.7,mat('dongtau','#c08a3a',.25,1),12,.2)
    # giữa: ở lại bên sông
    sam((.6,14.9,H(.6,14.9)),rad(200),1.5,'#5f7f7a',sit=True,hat='tu',beard=True,arm=(.2,.5,1.1));table(.4,13.9,H(.4,13.9),1.3,.8,.5,'#5a3422');cup((.1,13.9,H(.4,13.9)+.5),.9);nu((1.9,15.2,H(1.9,15.2)),rad(150),1.35,'#a8524a',arm=(.16,.4,1.15));nho((-.8,14.3,H(-.8,14.3)),rad(-100),.9,'#e0a63a','#3a2a20',beard=False,hat='toc',arm=(.2,.4,1.1));mai_(2.9,14.6,3.6,4);r=R(4);[_s(.14,(r.uniform(-1.8,3),15.9+r.uniform(-.2,.3),H(1,15.9)+.25),mat('cuc%d'%(i%3),('#f0b03a','#e8805a','#f6ecd0')[i%3],.6)) for i in range(26)];blades([(r.uniform(-2,3.2),15.9+r.uniform(-.3,.4),H(1,15.9)) for _ in range(500)],.4,mat('lavuon','#4f8a44',.7),.4,.03,3)
    # phải: quay lại
    nguoi((9.4,12.6,H(9.4,12.6)),rad(-62),1.45,SAF,ao=SAF,top='troc',arm=(.05,.34,1.05));nguoi((7.6,11.6,H(7.6,11.6)),rad(-68),1.45,'#c9702a',ao='#c9702a',top='troc',arm=(.1,.34,1.05));nguoi((11.6,15.6,H(11.6,15.6)+.3),rad(178),1.6,'#d98a2b',ao='#d98a2b',top='troc',sit=True);obj('bt',lathe('bt',[(.01,.3),(1.0,.3),(1.05,0)],stone('be','#c49a6a','#96704a',.8,.95,.3,.03),30),(11.6,15.7,H(11.6,15.6)));da(12.6,17.2,0,6.0,3.6,'#5f8f4a',7,8,2400);stupa(20,40,2.4,1.1)
    nhatang(-13,36,5,4,8,'#c98a6a');nhatang(-19,38,6,4,6,'#d9b88a');obj('ok',lathe('ok',[(.6,0),(.45,10),(.01,10)],mat('gachdo','#a84a35',.85),24),(-8.5,40,2));smoke((-8.5,40,12),7,1,(1.2,0),dens=.5,col='#8a8480',seed=2);hall(3.5,37,2.4,8,4,3,0,1,RED,'#4a5a3a',wall='#e0c49a')
    sam((0,8.2,H(0,8.2)),0,1.6,'#6a7078',arm=(.1,.4,1.15));coday(hf,-15,17,2,17,8500,.22,lambda p:min(abs(p[0]),9)<.6 and p[1]<14 or (p[0]>0 and abs(p[1]-9-.33*p[0])<.9) or (p[0]<0 and abs(p[1]-9+.62*p[0])<1.1));xa_nui('#9ab0a8');day(29,-52,'#ffe4b8',4.4,.45,.33,'#e6e0c8',214,'#fff0d6');cam((0,-4.8,4.7),(0,13,2.7),26)
def idea_mouzongsan():
    """Một tâm mở hai cửa: qua cửa này khóm tre là vật để đo, qua cửa kia tre, trăng và người ngồi là một."""
    F=stone('san','#6a6460','#4e4a48',.5,.5,.3,.03);box(90,26,.3,F,(0,5,-.15),bev=0);V=mat('vachtam','#e6dcc4',.95);P=mat('cotson','#8f2f22',.5)
    Y=12.6;[box(w,.5,8.6,V,(x,Y,4.3),bev=0) for x,w in((-19.4,20),(0,4.2),(19.4,20))];[box(7.4,.5,3.0,V,(q*5.75,Y,7.1),bev=0) for q in(-1,1)];[(box(.35,.7,5.7,P,(q*5.75+u*3.65,Y,2.85)),) for q in(-1,1) for u in(-1,1)];[box(8.2,.8,.4,P,(q*5.75,Y,5.65)) for q in(-1,1)];chu('一心',(0,Y-.3,5.9),1.05,mat('sonchu','#8f2f22',.6))
    # ngọn đèn lòng ở giữa
    obj('be',lathe('be',smoothprof([(.01,1.5),(.5,1.5),(.3,1.2),(.25,.5),(.7,0)],6),mat('dongco','#b98a3a',.28,1),36),(0,11.3,0));den_(0,11.3,1.5,2.4,420)
    for q in(-1,1): obj('c',lathe('c',[(.01,0)],P,8)) if 0 else None;[box(.14,2.6,5.4,mat('canhcua','#7a3a26',.5),(q*5.75+u*4.55,Y-1.3,2.7),(0,0,rad(-u*14)),.03) for u in(-1,1)]
    # cửa trái: đo đạc
    box(17,16,.1,mat('santrang','#dfe6ea',.6),(-8.4,21,-.02),bev=0);box(19,.3,12,emis('trangxanh','#cfe0ea',.85),(-9.2,28,5),bev=0);K=mat('kedo','#3a5a78',.8);[box(.03,16,.01,K,(x,21,.04),bev=0) for x in np.arange(-16.5,.2,1)];[box(17,.03,.01,K,(-8.4,y,.04),bev=0) for y in np.arange(13.5,29,1)];[tube([(-16+1.5*i,27.8,0),(-16+1.5*i,27.8,11)],.015,K) for i in range(11)];[tube([(-17,27.8,z),(0,27.8,z)],.015,K) for z in np.arange(1.5,11,1.5)]
    truc([(-6.6,17.6,0),(-6.1,18.0,0),(-5.6,17.5,0),(-7.0,18.2,0)],3,7.2);G=mat('thuocdo','#e0a63a',.5);box(.16,.06,5.0,G,(-4.3,17,2.5),bev=0);[box(.3 if i%5==0 else .18,.07,.03,MUC(),(-4.3,16.97,.25*i+.1),bev=0) for i in range(20)];[tube([(-4.45,17.1,z),(-5.5,17.3,z)],.02,emis('tiado','#d8402a',2)) for z in(1.2,4.6)]
    au((-7.9,15.6,0),rad(-30),1.45,'#f2eee2','#4a5560',skin='#dcae88',arm=(.14,.44,1.3),arm2=(-.14,.42,1.15),kinh_=True,cv='#35506e');bao((-7.55,16.15,1.8),(rad(55),0,rad(150)),.6);I=mat('satin','#23272c',.35,.8);grp((-9.0,16.4,0),.4,1.25,[tube([(.5*math.cos(a),.5*math.sin(a),0),(0,0,1.25)],.03,mat('goban','#7a4a2c',.5)) for a in(.5,2.6,4.7)]+[tube([(-.35,-.1,1.2),(.45,.15,1.5)],.085,mat('dongtau','#c08a3a',.25,1))])
    # cửa phải: trăng, tre, người là một
    D=stone('datdem','#3a5a50','#2a4440',.3,1,.3,.04);box(18,17,.1,D,(9.4,21.3,-.03),bev=0);box(20,.3,13,emis('demtrang','#1f3a50',.9),(9.6,29,5.5),bev=0);obj('tr',lathe('tr',[(.01,0),(2.0,0)],emis('trangt','#fff2cf',2.4),60),(6.3,28.6,5.0),(rad(90),0,0));suong([(7.4,27.9,5.0,2.9),(4.5,24.5,.9,2.4),(8.5,23,.8,2.4)],'#bcd4d8',.3);truc([(7.6,18.2,0),(8.1,18.7,0),(8.5,18.0,0),(7.9,19.4,0),(4.0,21,0),(3.6,20.4,0)],5,7.4);box(6,2.6,.04,water('aotam','#24485a',.03,.3,.04),(5.2,21.5,.05),bev=0);sam((5.6,17.5,.25),rad(-16),1.5,'#7f9a94',sit=True,hat='tu');obj('bt',lathe('bt',[(.01,.25),(1.1,.25),(1.15,0)],stone('be2','#6a8078','#4a5f58',.8,.95,.3,.03),36),(5.6,17.6,0));light('AREA',(6,20,9),(6,19,0),700,'#b8d8e8',5);light('AREA',(-8,18,9),(-7,18,0),520,'#ffffff',5)
    sam((0,7.9,0),0,1.65,'#5f6a72',arm=(.12,.4,1.15));flat('#4a4844',.4);light('AREA',(-6,-1,9),(-3,12,2),700,'#ffe8cc',6);light('AREA',(6,-1,9),(3,12,2),560,'#dfe6f4',6);cam((0,-4.6,3.9),(0,13,3.3),26)
EX={'gandhi':1.0,'mouzongsan':.9,'heyinzhen':.7,'idea-heyinzhen':.75,'idea-mouzongsan':.75}
if __name__=='__main__':
    for a in sys.argv[4:]:
        reset();random.seed(7);np.random.seed(7);t=time.time();globals()[a.replace('-','_')]();render(f'{HERE}/out/{a}.png',int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),EX.get(a,.62),look='AgX - Punchy',bounces=8);print('DONE',a,round(time.time()-t),flush=True)
