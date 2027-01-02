"""Cảnh Ấn Độ cổ đại. python india.py RỘNG CAO SỐ_MẪU tên ... (cảnh tư tưởng mang tên idea_…)"""
from hundred import *
from hundred import day as _ngay
def day(elev,az,warm,p,*a): _ngay(elev,az,warm,p*1.35,*a)
TER='#b5562f';SAF='#d98a2b';DA='#9a6240'
def nguoi(loc,rot=0,s=1,c='#efe4cc',c2=None,hair='#211713',beard=False,sit=False,arm=None,arm2=None,skin=DA,top='bui',ao=None,quang=False,gio=None):
    """Người Ấn: thân trần quấn dhoti (c), khăn vắt vai (c2). ao: màu áo choàng kín (sari, y tu). top: bui, troc, xoa, khan. gio: một chất liệu phủ cả người."""
    e=obj('ng',None,loc,(0,0,rot),s);m=gio or mat('vai'+c,c,.88);m2=gio or mat('khan'+(c2 or c),c2 or c,.85);sk=gio or mat('da'+skin,skin,.5);h=gio or mat('toc'+hair,hair,.9);z=-.62 if sit else 0;os=[];A=os.append;G=gio or mat('vangn','#dba33c',.3,1)
    fold=lambda t,zz:1+(.05*math.sin(11*t)+.03*math.sin(5*t+1))*max(0,1-zz/1.1)
    if sit:
        A(obj('dui',lathe('dui',smoothprof([(.01,.01),(.25,.02),(.29,.12),(.24,.26),(.2,.36),(.01,.38)],7),m,44),(0,.05,0),(0,0,0),(1.05,.95,1)))
        for q in(-1,1): A(tube([(q*.12,-.02,.17),(q*.34,.10,.17),(q*.50,.27,.12)],.118,m));A(tube([(q*.50,.27,.12),(q*.28,.40,.09),(-q*.06,.43,.09+.05*(q>0))],.088,m));A(obj('g',lathe('g',sphere(.122,14),m,20),(q*.5,.27,.12)));A(obj('bc',lathe('bc',sphere(.062,12),sk,16),(-q*.17,.43,.10+.06*(q>0)),(0,0,0),(1.9,1,.7)))
        for k in range(4): A(tube([(-.16+.105*k,.29,.20),(-.14+.09*k,.40,.17),(-.13+.085*k,.5,.03)],.018,m))
    else:
        A(obj('dh',lathe('dh',smoothprof([(.01,.1),(.25,.1),(.27,.16),(.25,.55),(.215,.98),(.19,1.02)],8),m,64,fold),(0,0,0),(0,0,0),(1,.74,1)))
        for q in(-1,1): A(obj('bc',lathe('bc',sphere(.07,12),sk,16),(q*.1,.06,.06),(0,0,0),(.9,1.9,.75)));A(tube([(q*.1,0,.3),(q*.1,0,.06)],.05,sk))
        for k in range(5): A(tube([(-.05+k*.025,.17,.98),(-.06+k*.035,.215,.55),(-.07+k*.04,.2,.16)],.016,m))
    A(obj('th',lathe('th',smoothprof([(.19,.93),(.185,1.05),(.215,1.25),(.235,1.38),(.17,1.50),(.065,1.555),(.055,1.62)],8),sk,40),(0,0,z),(0,0,0),(1,.68,1)));A(tube([(.19*math.cos(t),.14*math.sin(t),1.0+z) for t in np.linspace(0,6.2832,25)],.03,m2))
    if ao:
        k=gio or mat('ao'+ao,ao,.88);A(obj('ao',lathe('ao',smoothprof([(.23,.92),(.235,1.1),(.25,1.3),(.235,1.42),(.16,1.525),(.085,1.55)],8),k,48,lambda t,zz:1+.025*math.sin(8*t+zz*9)),(0,0,z),(0,0,0),(1,.76,1)))
        for j in range(4): A(tube([(-.16+.02*j,.10,1.48+z-.03*j),(-.06+.02*j,.20,1.28+z-.05*j),(.14,.17,1.06+z-.05*j),(.23,.06,1.0+z-.04*j)],.017,k))
    elif c2: A(tube([(.05,-.1,1.53+z),(-.13,0,1.545+z),(-.15,.13,1.40+z),(-.02,.19,1.2+z),(.17,.15,1.02+z)],.062,m2));A(tube([(.05,-.1,1.53+z),(-.1,-.18,1.3+z),(-.12,-.19,1.0+z)],.07,m2))
    a1=arm or((.10,.33,1.0+z) if sit else(.27,.14,.86));a2=arm2 or((-.10,.33,.99+z) if sit else(-.27,.14,.86))
    if sit: a1=arm or(.07,.30,.40);a2=arm2 or(-.07,.30,.38)
    for q,hh in((1,a1),(-1,a2)):
        sh=(q*.215,0,1.415+z);el=Vector(((sh[0]+hh[0])/2+q*.10,(sh[1]+hh[1])/2-.05,(sh[2]+hh[2])/2-.05));cv=(ao and q<0);A(obj('v',lathe('v',sphere(.078,12),m2 if cv and not ao else(gio or mat('ao'+ao,ao,.88)) if cv else sk,18),sh));A(tube([sh,el],.055,(gio or mat('ao'+ao,ao,.88)) if cv else sk));A(tube([el,hh],.041,sk));A(obj('t',lathe('t',sphere(.05,10,1.2),sk,14),hh))
        if not ao and not gio: A(tube([(el[0]+.05*math.cos(t),el[1]+.05*math.sin(t),el[2]+.05) for t in np.linspace(0,6.28,13)],.012,G)) if top=='khan' else None
    Z=1.735+z;os+=[obj('h',lathe('h',sphere(.116,18,1.2),sk,28),(0,.02,Z)),obj('m',lathe('m',sphere(.021,8,1.4),sk,10),(0,.14,Z-.012))]
    if not gio: os+=[obj('e',lathe('e',sphere(.013,8),mat('mat','#1b1512',.4),10),(q*.042,.131,Z+.022)) for q in(-1,1)]+[tube([(q*.022,.137,Z+.055),(q*.045,.136,Z+.062),(q*.068,.118,Z+.052)],.006,h) for q in(-1,1)]+[tube([(-.028,.131,Z-.055),(0,.137,Z-.06),(.028,.131,Z-.055)],.006,mat('moi','#7a3a2c',.6))]
    os+=[obj('tai',lathe('tai',sphere(.026,8,1.5),sk,10),(q*.117,.01,Z-.01)) for q in(-1,1)]
    if top!='troc': A(obj('tc',lathe('tc',sphere(.126,16,1.1),h,24),(0,-.028,Z+.032)))
    if top=='bui': A(obj('b',lathe('b',sphere(.07,12,1.05),h,18),(0,-.03,Z+.175)))
    if top=='bupha': A(obj('b',lathe('b',sphere(.062,12,.9),h,18),(0,-.02,Z+.155)))
    if top=='xoa': A(obj('b',lathe('b',sphere(.135,14,1.5),h,22),(0,-.07,Z-.07)))
    if top=='nu': A(obj('b',lathe('b',sphere(.085,14),h,20),(0,-.14,Z-.02)));A(tube([(0,.06,Z+.145),(0,-.03,Z+.17),(0,-.12,Z+.13)],.008,G))
    if top=='khan': os+=[obj('k',lathe('k',smoothprof([(.12,.0),(.17,.05),(.16,.12),(.08,.19),(.01,.2)],6),m2,32,lambda t,zz:1+.05*math.sin(8*t+zz*40)),(0,-.01,Z+.06)),obj('k',lathe('k',sphere(.05,12),G,16),(.02,.13,Z+.15))]
    if beard: A(obj('r',lathe('r',sphere(.078,12,1.55),h,18),(0,.075,Z-.13)))
    if quang: A(obj('q',lathe('q',[(.01,0),(.34,0),(.34,.02),(.01,.02)],emis('quang','#ffdf9a',1.1),56),(0,-.16,Z+.02),(rad(90),0,0)))
    for o in os: o.parent=e
    return e
def da(x,y,z,h,R_,c='#4f7a3a',seed=1,roots=26,dens=3200):
    """Cây đa: thân bành, tán rộng, rễ phụ thả xuống."""
    r=R(seed);t=stone('thanda','#7d6a58','#54443a',2.2,1,.6,.05);L=[]
    for i in range(9): a=i*.7+r.random()*.4;q=.11*h;tube([(x+q*1.9*math.cos(a),y+q*1.5*math.sin(a),z-.15),(x+q*.7*math.cos(a),y+q*.7*math.sin(a),z+.12*h),(x+q*.45*math.cos(a+.5),y+q*.45*math.sin(a+.5),z+.34*h),(x+q*.9*math.cos(a+.8),y+q*.9*math.sin(a+.8),z+.52*h)],.045*h,t)
    for i in range(14):
        a=i*2.4+r.random()*.5;d=R_*(.25+.72*((i%7)/6));cx,cy,cz=x+d*math.cos(a),y+d*.75*math.sin(a),z+h*(.92-.26*(d/R_)**2)+r.uniform(-.03,.03)*h;tube([(x+.05*h*math.cos(a),y+.05*h*math.sin(a),z+h*.45),((x+cx)/2,(y+cy)/2,z+h*.64),(cx,cy,cz-.04*h)],.02*h,t)
        q=np.random.normal(size=(dens//3,3));q/=np.linalg.norm(q,axis=1)[:,None];L.append(np.array([cx,cy,cz])+q*R_*r.uniform(.26,.36)*np.random.uniform(.55,1,(len(q),1))*np.array([1.1,1,.46]))
    P=np.concatenate(L);np.random.shuffle(P);f=lambda g:'#%02x%02x%02x'%tuple(min(255,int(int(c[i:i+2],16)*g)) for i in(1,3,5))
    for i,g in enumerate((1,.7,1.25)): obj('la',leaves('la',P[i::3],.15,mat('lad'+f(g),f(g),.55)))
    for i in range(roots):
        a=r.random()*6.28;d=R_*r.uniform(.3,.85);X,Y=x+d*math.cos(a),y+d*.75*math.sin(a);tz=z+h*(.72-.16*(d/R_)**2);low=z-.1 if r.random()<.45 else z+h*r.uniform(.15,.4);tube([(X,Y,tz),(X+r.uniform(-.06,.06),Y,(tz+low)/2),(X+r.uniform(-.04,.04),Y,low)],r.uniform(.006,.016)*h*(.6 if low>z else 1),t)
def co_(x,y,z,h,seed=1):
    """Cây cọ lá quạt."""
    r=R(seed);b=r.uniform(-.1,.1)*h;t=mat('thanco','#7a6650',1);G=mat('laco','#5f7f3c',.6,0);tube([(x,y,z-.2),(x+b*.3,y,z+h*.5),(x+b,y,z+h)],.035*h**.5,t)
    for i in range(20):
        a=i*2.4;el=r.uniform(-.7,1.1);d=Vector((math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el)));c=Vector((x+b,y,z+h))+d*.55;u=d.cross(Vector((0,0,1))).normalized();v=u.cross(d)
        V=[];F=[]
        for k in range(13): q=(k/12-.5)*2.9;dd=d*math.cos(q)+u*math.sin(q);tip=c+dd*.85-Vector((0,0,.18*(1+abs(q))));V+=[tuple(c),tuple(c+dd*.45+u*.03+v*.03*(-1)**k),tuple(tip),tuple(c+dd*.45-u*.05)];F.append((4*k,4*k+1,4*k+2,4*k+3))
        obj('q',mesh('q',V,F,G));tube([(x+b,y,z+h),tuple(c)],.012,t)
def bo(loc,rot=0,s=1,c='#eadfca',vang=True):
    """Bò u, đầu về +y, sừng đeo vàng."""
    M=mat('bo'+c,c,.7);H=mat('sungb','#3a302a',.5);G=mat('vangn','#e0a63a',.25,1);D=mat('mui','#4a3830',.6);S=lambda q,l,sc,r=(0,0,0),m=M:obj('o',lathe('o',sphere(q,18),m,26),l,r,sc);os=[S(.42,(0,0,1.05),(.88,1.95,1)),S(.36,(0,.5,1.1),(.9,1,1.1)),S(.2,(0,.42,1.5),(.8,1.25,1)),S(.19,(0,.9,1.32),(.75,1.7,1),(rad(25),0,0)),S(.17,(0,1.2,1.42),(.85,1.5,.95),(rad(-35),0,0)),S(.085,(0,1.38,1.28),(1.1,1,.9),m=D),S(.13,(0,.78,.95),(.28,1.7,1.6))]
    for a in(-1,1):
        os+=[tube([(a*.24,b,.95),(a*.25,b+.05,.5),(a*.24,b,.05)],.072,M) for b in(-.6,.55)]+[tube([(a*.09,1.1,1.58),(a*.24,1.06,1.78),(a*.2,1.0,2.05)],.035,G if vang else H),S(.1,(a*.24,1.06,1.48),(1.3,.5,.55)),S(.014,(a*.13,1.28,1.48),(1,1,1),m=mat('mat','#1b1512',.4))]
    os.append(tube([(0,-.8,1.25),(.04,-.95,.9),(0,-.92,.4)],.025,M))
    if vang: os.append(tube([(.2*math.cos(t),.78+.08*math.sin(t),1.25+.2*math.sin(t)) for t in np.linspace(0,6.28,25)],.03,mat('hoa','#d8682a',.8)))
    return grp(loc,rot,s,os)
def nai(loc,rot=0,s=1,c='#b9793f',gac=True,nam=False):
    M=mat('nai'+c,c,.7);W=mat('bun','#ecdcc0',.8);H=mat('gac','#5a4030',.7);S=lambda q,l,sc,r=(0,0,0),m=M:obj('o',lathe('o',sphere(q,16),m,22),l,r,sc);z=-.42 if nam else 0
    os=[S(.24,(0,0,.85+z),(.8,1.8,.95)),S(.1,(0,.5,1.1+z),(.75,1,2.1),(rad(-28),0,0)),S(.1,(0,.68,1.36+z),(.8,1.45,.85),(rad(-18),0,0)),S(.035,(0,.83,1.32+z),(1,1,1),m=mat('mui','#4a3830',.6)),S(.07,(0,-.44,.92+z),(.8,1,1.3),m=W)]+[S(.06,(q*.13,.6,1.43+z),(1.5,.4,.7),(0,rad(-25*q),0)) for q in(-1,1)]
    if nam: os+=[tube([(q*.17,.3,.35),(q*.22,.62,.12),(q*.18,.3,.06)],.045,M) for q in(-1,1)]+[tube([(q*.2,-.3,.3),(q*.28,0,.1),(q*.2,-.25,.06)],.055,M) for q in(-1,1)]
    else: os+=[tube([(a*.13,b,.8),(a*.13,b+.05,.4),(a*.13,b,.02)],.034,M) for a in(-1,1) for b in(-.32,.32)]
    if gac: os+=[tube([(q*.05,.6,1.46+z),(q*.18,.5,1.72+z),(q*.15,.52,2.0+z)],.018,H) for q in(-1,1)]+[tube([(q*.17,.5,1.7+z),(q*.26,.62,1.84+z)],.014,H) for q in(-1,1)]
    r=R(3);os+=[S(.02,((-1)**i*.19*r.uniform(.8,1),r.uniform(-.3,.3),.92+z+r.uniform(-.04,.12)),(.5,1,1),m=W) for i in range(18)]
    return grp(loc,rot,s,os)
def leu(x,y,z,s=1,rot=0,c='#b99a5e'):
    """Lều tròn vách đất, mái cỏ."""
    W=stone('vachd','#b98a5c','#9a6e46',1,1,.3,.03);T=mat('co'+c,c,1);r=R(int(x*9)+5);os=[obj('v',lathe('v',[(1.3,0),(1.25,1.5)],W,40),(0,0,0)),obj('m',lathe('m',smoothprof([(1.95,1.15),(1.5,1.75),(.9,2.4),(.25,2.95),(.01,3.1)],6),T,60,lambda t,zz:1+.025*math.sin(24*t)+.02*math.sin(11*t))),box(.7,.3,1.15,mat('cual','#2a1a12',1),(0,-1.2,.58),bev=.02),obj('n',lathe('n',[(.01,.3),(.08,.2),(.14,0)],T,16),(0,0,3.02))]
    for k in range(4): q=1.9-.42*k;os.append(tube([(q*math.cos(t),q*math.sin(t),1.25+.52*k+.02) for t in np.linspace(0,6.283,49)],.03,mat('dayl','#7a5a34',1)))
    return grp((x,y,z),rot,s,os)
def vom(x,y,z,w,d,h,rot=0,s=1,c=TER,mai='#8a5a3a',cot=4):
    """Nhà gỗ mái vòm kiểu phù điêu Sanchi: cửa sổ vòm hình lá ở đầu hồi."""
    P=mat('cotv'+c,c,.6);T=mat('maiv'+mai,mai,.85);B=stone('nenv','#c29a6c','#9a744c',.8,.95,.3,.03);K=mat('toi','#2a1710',1);os=[box(w+.5,d+.5,.4,B,(0,0,.2))]
    for i in range(cot+1):
        for yy in(-d/2,d/2): os.append(obj('c',lathe('c',[(.13,0),(.11,.2),(.09,h*.8),(.16,h*.88),(.1,h)],P,16),(-w/2+i*w/cot,yy,.4)))
    os+=[box(w+.5,d+.4,.16,P,(0,0,h+.48)),box(w*.94,.1,h*.9,mat('vachv','#d9b98c',.95),(0,d/2-.2,.4+h/2),bev=0)]
    n=18;a=[math.pi*i/n for i in range(n+1)];ar=lambda t,q=1:(-(d/2+.35)*q*math.cos(t),h*.62*q*math.sin(t)**.85 if 0<t<math.pi else 0);V=[(X,*ar(t)) for X in(-w/2-.4,w/2+.4) for t in a];os.append(obj('m',mesh('m',V,[(i,i+1,n+2+i,n+1+i) for i in range(n)]+[tuple(range(n,-1,-1)),tuple(range(n+1,2*n+2))],T,False),(0,0,h+.56)))
    for X in np.linspace(-w/2-.4,w/2+.4,7): os.append(tube([(X,ar(t,1.01)[0],ar(t,1.01)[1]+h+.56) for t in a],.045,P))
    for i in range(5): os.append(obj('ch',lathe('ch',smoothprof([(.07,0),(.11,.12),(.03,.26),(.01,.4)],5),P,14),(-w/2+w*i/4,0,h*1.18+.56)))
    for X in np.linspace(-w*.3,w*.3,3): os+=[obj('cs',mesh('cs',[(.42*math.cos(t)*(1 if t not in(0,math.pi) else .8),0,.55*math.sin(t)) for t in np.linspace(0,math.pi,15)],[tuple(range(15))],K),(X,-d/2-.33,h+.72),(rad(-12),0,0)),tube([(X+.46*math.cos(t),-d/2-.36,h+.70+.62*math.sin(t)) for t in np.linspace(0,math.pi,15)],.05,P)]
    return grp((x,y,z),rot,s,os)
def rao(x0,y0,x1,y1,z,h=1.3,c='#c98a5a'):
    """Lan can gỗ vedikā: trụ và ba thanh ngang hình thấu kính."""
    M=mat('rao'+c,c,.75);L=math.hypot(x1-x0,y1-y0);n=max(2,int(L/.95));a=math.atan2(y1-y0,x1-x0);os=[box(.22,.2,h,M,(i*L/n,0,h/2)) for i in range(n+1)]+[box(L,.13,h*.17,M,(L/2,0,h*k),bev=.05) for k in(.25,.5,.75)]+[box(L+.4,.3,h*.2,M,(L/2,0,h*1.08),bev=.06)];return grp((x0,y0,z),a,1,os)
def cong(x,y,z,s=1,rot=0,c='#b5653a'):
    """Cổng torana: hai trụ, ba xà cong, đầu xà cuộn."""
    M=stone('torana','#c07a4a',c,1.2,.8,.4,.03);os=[box(.5,.5,5,M,(q*1.9,0,2.5)) for q in(-1,1)]
    for k in range(3):
        zz=4.1+k*1.15;os.append(tube([(-3.3,0,zz-.12),(-1.9,0,zz+.08),(0,0,zz+.25),(1.9,0,zz+.08),(3.3,0,zz-.12)],.2,M));os+=[obj('cu',lathe('cu',[(.01,-.28),(.34,-.28),(.34,.28),(.01,.28)],M,26),(q*3.35,0,zz-.05),(rad(90),0,0)) for q in(-1,1)]
        if k: os+=[box(.34,.34,.9,M,(q*1.9,0,zz-.5)) for q in(-1,1)]+[box(.14,.2,.8,M,(t,0,zz-.45)) for t in(-.9,0,.9)]
    os+=[wheel(0,0,7.35,.55,M,12,math.pi/2)];return grp((x,y,z),rot,s,os)
def song(x0,x1,y0,y1,z=-.05,col='#4f7d78'):
    m=water('songhang',col,.07,.35,.10);return box(x1-x0,y1-y0,.06,m,((x0+x1)/2,(y0+y1)/2,z),bev=0)
def thuyen(x,y,z,s=1,rot=0):
    W=mat('thuyen','#5a3a26',.8);V=[];F=[];n=17
    for i in range(n):
        t=2*i/(n-1)-1;w=.55*(1-t*t)**.6;zz=.15+.75*abs(t)**3;V+=[(t*2.6,-w,zz+.35),(t*2.6,-w*.5,zz),(t*2.6,w*.5,zz),(t*2.6,w,zz+.35)]
    for i in range(n-1):
        for j in range(3): k=i*4+j;F.append((k,k+4,k+5,k+1))
    return grp((x,y,z),rot,s,[obj('t',mesh('t',V,F,W,True)),nguoi((1.5,0,.3),rad(90),.95,'#efe4cc',arm=(.1,.5,1.1),top='khan',c2=TER),tube([(1.9,.3,1.7),(2.6,.6,-.4)],.03,W)])
def lua_(x,y,z,s=1,p=260):
    F=emis('luac','#ff8a1e',2.4);r=R(int(x*7+y));W=mat('cui','#3d2618',1)
    for _ in range(14): obj('l',lathe('l',smoothprof([(.01,0),(.11,.14),(.07,.34),(.01,.62)],5),F,10),(x+r.gauss(0,.16)*s,y+r.gauss(0,.13)*s,z+.1*s),(r.uniform(-.15,.15),r.uniform(-.15,.15),0),s*r.uniform(.6,1.35))
    for i in range(6): a=i*1.05;tube([(x+.55*s*math.cos(a),y+.55*s*math.sin(a),z+.06),(x-.2*s*math.cos(a),y-.2*s*math.sin(a),z+.2*s)],.055*s,W)
    light('POINT',(x,y-.1,z+.9*s),(0,0,0),p,'#ff9a48',.3)
def chum(x,y,z,s=1,c='#a8522e',ruou=None):
    """Chum đất bụng tròn; ruou: màu chất lỏng."""
    obj('ch',lathe('ch',smoothprof([(.01,0),(.18,.02),(.42,.3),(.44,.52),(.24,.78),(.20,.86),(.29,.93),(.27,.95),(.18,.86),(.2,.78),(.01,.76)],6),stone('dat'+c,c,'#7f3a20',2,.75,.25,.02),44),(x,y,z),(0,0,0),s);ring(x,y,z+.56*s,.438*s,.012*s,mat('soc','#2a1710',.8),0,40)
    if ruou: obj('r',lathe('r',[(.01,.9),(.235,.9)],mat('ruou'+ruou,ruou,.1),30),(x,y,z),(0,0,0),s)
def gach(x,y,z,L,h,rot=0):
    M=stone('gach','#b5683f','#8f4a2c',1.4,.95,.5,.05);os=[box(L,1.6,h,M,(0,0,h/2)),box(L+.2,1.9,.3,M,(0,0,h+.1))]+[box(1.1,2.1,h*1.25,M,(q*L/2,0,h*.62)) for q in(-1,1)]+[box(.5,.4,.45,M,(-L/2+.6+i*.95,-.6,h+.45)) for i in range(int(L/.95))];return grp((x,y,z),rot,1,os)
def rung(y=62,n=34,c='#4f7a3a',seed=3):
    r=R(seed)
    for i in range(n): x=-62+i*124/n+r.uniform(-2,2);tree(x,y+r.uniform(-4,10),0,r.uniform(5,9),3.6,c,5,.3,i,dens=420)
def xa_nui(c='#8fa39a'):
    for x,y,r_,h,s in((-60,170,60,20,2),(10,190,80,26,5),(80,170,60,22,7)): mountain(x,y,-4,r_,h,mat('nuixa',c,1),s)
def sang(name,c,c2,st=.55): return mat(name,c,.45,Emission_Color=hexc(c2),Emission_Strength=st)
CO=('#7f9a34','#a8a840','#5f8a2e')
def coday(hf,x0,x1,y0,y1,n,h=.28,skip=lambda p:False):
    for i,g in enumerate(CO): blades([p for p in field(hf,x0,x1,y0,y1,n//3,i+3) if not skip(p)],h,mat('co%d'%i,g,.9),.5,.015,i+1)

# ---------- Mở đầu thời kỳ ----------
def forest():
    """Rừng bên sông Hằng: các thầy bàn luận dưới gốc đa, thành phố gỗ và gạch bên kia sông."""
    hf=lambda x,y:np.where(y<24+.25*x,.5*(fbm(x/7,y/7,5)-.5),0)-np.clip((y-19-.18*x)/4,0,1)*1.3+np.clip((y-40-.1*x)/6,0,1)*2.0;grid('dat',-90,90,-7,150,320,320,hf,stone('dat','#8f9146','#6f7a34',.25,1,.5,.12));song(-120,120,10,60,-.62)
    da(7.6,15.2,0,8.6,6.6,'#557f3a',4,34,4200);B=stone('be','#c49a6a','#96704a',.8,.95,.3,.03);obj('be',lathe('be',[(.01,.5),(2.1,.5),(2.15,.42),(2.1,0)],B,48),(7.0,12.9,0))
    nguoi((6.9,12.1,.5),rad(176),1.35,'#efe4cc',SAF,'#e6e0d4',True,True,arm=(.34,.5,1.0))
    for i,(x,y,c,ao,tp) in enumerate(((3.3,10.9,'#efe4cc',None,'bui'),(4.1,9.0,SAF,SAF,'troc'),(5.9,8.2,'#efe4cc',None,'xoa'),(8.0,8.3,TER,None,'bui'),(9.5,9.6,'#efe4cc','#e9dcc0','nu'),(2.0,12.8,TER,TER,'troc'))): nguoi((x,y,0),math.atan2(-(6.9-x),12.4-y),1.15,c,(TER,SAF,'#3f6b5c')[i%3],beard=i in(0,2),sit=True,top=tp,ao=ao,hair='#211713' if i%4 else '#8a8078')
    nguoi((-.6,14.5,Hh(hf,-.6,14.5)),rad(-120),1.2,SAF,ao=SAF,top='troc',arm=(.05,.34,1.05));nguoi((-1.9,15.3,Hh(hf,-1.9,15.3)),rad(-115),1.2,'#c9702a',ao='#c9702a',top='troc')
    thuyen(-6.5,27,-.62,1.3,rad(8));thuyen(4,33,-.62,1.1,rad(-12))
    for x,y,L in((-22,54,20),(-2,56,18),(17,58,20)): gach(x,y,1.0,L,3.2)
    cong(-12,52.5,1.1,1.25);r=R(5)
    for i,x in enumerate((-29,-24,-18.5,-7,-2,3,9,15,21)): vom(x,61+3*(i%3),1.2+1.5*(i%2),5,3.4,2.5,rad(r.uniform(-8,8)),1.25,(TER,'#c98a4a','#a8502c')[i%3],('#8a5a3a','#a0703f','#6f4a34')[i%3])
    for i in range(16): co_(-34+i*4.4+r.uniform(-1,1),50+r.uniform(-3,20),1,r.uniform(6,9),i)
    for x,y,h in((-9.5,14,6),(-12.5,19,7)): co_(x,y,0,h,int(h*3))
    tree(-15,22,-.3,6.5,2.9,'#5f7f3c',6,.16,3,dens=1700);xa_nui('#8fa8a8')
    coday(hf,-16,17,2,22,17000,.3,lambda p:math.hypot(p[0]-6.5,p[1]-11.4)<4.3)
    nai((-4.9,11.3,Hh(hf,-4.9,11.3)),rad(-70),1.2);nai((-6.6,12.4,Hh(hf,-6.6,12.4)),rad(40),1.05,gac=False)
    day(17,-58,'#ffcf96',5.2,.5,.25,'#ecd2a8',323,'#ffe0b8');cam((-.3,-4.6,4.3),(1.0,14,2.7),26)
# ---------- Trang từng người ----------
def uddalaka():
    """Sân nhà dưới gốc đa: người cha, cậu con trai và bát nước muối."""
    hf=ground('#b5854a','#8f8038',.5,120,9);da(8.2,16.5,0,8.2,6.2,'#5a823c',7,30,4000);leu(-3.6,17.5,0,1.35,rad(12));leu(1.6,22,0,1.2,rad(-10))
    B=stone('be','#c49a6a','#96704a',.8,.95,.3,.03);box(3.0,2.0,.5,B,(5.3,11.4,.25),bev=.06);box(2.5,1.5,.05,mat('chieu','#c9a35c',.95),(5.3,11.4,.53),bev=0)
    nguoi((5.6,11.5,.55),rad(150),1.5,'#efe4cc',TER,'#e9e3d6',True,True,arm=(.36,.55,.98));nguoi((3.0,9.7,0),rad(-62),1.35,'#efe4cc',SAF,arm=(.12,.42,1.14),arm2=(-.12,.42,1.14))
    G=mat('bat','#c9793f',.5);p=Vector((3.0,9.7,0));q=p+Vector((math.sin(rad(62)),math.cos(rad(62)),0))*.62;obj('b',lathe('b',smoothprof([(.01,0),(.12,.01),(.2,.1),(.22,.17),(.19,.16),(.01,.12)],6),G,30),(q.x,q.y,1.50),(0,0,0),1.25);obj('n',lathe('n',[(.01,.145),(.195,.145)],mat('nuocb','#bfe0e0',.03),30),(q.x,q.y,1.51),(0,0,0),1.25)
    for x,y,s in((7.4,9.6,1.0),(8.3,9.0,1.25),(7.5,8.5,.75),(6.6,8.9,.6),(-.9,12.6,1.1),(-1.8,11.9,.8)): chum(x,y,0,s,'#b5592f' if s>.8 else '#8a4528')
    M=stone('datset','#8a5a3a','#6b432a',1.5,.8,.6,.06);[obj('ds',lathe('ds',sphere(q_,16,.72),M,24,lambda t,z:1+.08*math.sin(3*t+z*9)),(x,y,.1)) for x,y,q_ in((.7,8.2,.5),(1.4,7.7,.3),(.1,7.5,.24))];wheel(1.9,8.7,.08,.01,M,2)
    r=R(5);[obj('q',lathe('q',sphere(.07,10),mat('quada','#b5452a',.5),12),(r.uniform(2.5,9),r.uniform(6.3,9),.06)) for _ in range(34)]
    for x,y,a in((-7.5,15,110),(-9,18.5,70),(12.5,20,-80)): bo((x,y,0),rad(a),1.15,vang=False)
    for x,y,h in((-8,24,8),(-12,26,9),(-4.5,28,8.5),(13,27,9)): co_(x,y,0,h,int(h*2+x))
    for x,y,h in((-16,32,7),(4,36,7.5),(18,34,7)): tree(x,y,0,h,3.2,'#6b8a3f',6,.17,int(x+30),dens=1300)
    coday(hf,-16,17,2,26,9000,.2,lambda p:-1<p[0]<9.5 and p[1]>6.5);xa_nui('#8fa8a8');day(24,-60,'#ffd6a0',5,.5,.26,'#ecd6ae',255,'#ffe6c4');rung(70);cam((-.2,-3.7,3.9),(1.6,11.5,2.2),27)
def yajnavalkya():
    """Triều đình Janaka: Gārgī đứng lên hỏi, ngoài sân là đàn bò sừng đeo vàng."""
    F=stone('san','#c9976a','#a87448',.5,.6,.3,.03);box(20,13,.4,F,(3.5,13,.0),bev=.05);box(21.4,14.4,.2,F,(3.5,13,-.15),bev=.03);hf=ground('#9a9a4c','#7a8238',.5,120,16,near=22);P=mat('cotd','#9a3320',.45);G=mat('vangn','#e0a63a',.25,1)
    def cot(x,y):
        obj('c',lathe('c',smoothprof([(.5,0),(.5,.25),(.26,.5),(.25,5.2),(.3,5.4)],5),P,30),(x,y,.2));obj('c',lathe('c',smoothprof([(.3,0),(.52,.25),(.3,.55),(.5,.75)],6),G,30),(x,y,5.5));box(1.1,1.1,.25,P,(x,y,6.35))
    for x in(-5,.6,6.2,11.8):
        for y in(18.6,): cot(x,y)
    cot(-5,11);cot(12.4,11);box(22,.5,.7,P,(3.5,18.6,6.8));box(.5,9,.7,P,(-5,14.5,6.8));box(.5,9,.7,P,(12.4,14.5,6.8));box(22,.52,.14,G,(3.5,18.3,6.6),bev=0)
    for i in range(3): box(3.8-.7*i,2.6-.5*i,.35,stone('be','#d8b07c','#b58a58',.8,.9,.3,.03),(8.6,15.4+.15*i,.36+i*.33))
    box(1.9,1.1,.5,G,(8.6,15.8,1.45));box(1.9,.2,1.7,mat('lung','#a8321f',.6),(8.6,16.3,2.2));nguoi((8.6,15.7,1.72),rad(168),1.45,'#f0dfb5','#a8321f','#211713',True,True,top='khan',arm=(.5,.3,.66))
    obj('o',lathe('o',smoothprof([(.01,.7),(.8,.55),(1.5,.05)],6),mat('long2','#f4ead4',.8),40),(8.6,16,5.0));tube([(8.6,16.2,1.5),(8.6,16.2,5.6)],.05,G);ring(8.6,16,5.06,1.5,.05,G,0)
    nguoi((6.0,11.8,.2),rad(128),1.5,'#efe4cc',SAF,'#8a8078',True,True,arm=(.34,.5,.98));box(1.9,1.5,.06,mat('chieu','#c9a35c',.95),(6.0,11.9,.23),bev=0)
    g=nguoi((2.9,10.6,.2),rad(-72),1.5,'#b3261e','#e0a63a',top='nu',ao='#b3261e',arm=(.22,.52,1.32),skin='#a86f49')
    for i,(x,y,k) in enumerate(((.5,12.4,1),(-1.0,14,0),(.9,15.2,1),(3.0,15.9,0),(4.8,14.9,1),(-2.6,11.6,0),(8.3,10.4,0),(9.9,11.8,1))): nguoi((x,y,.2),math.atan2(-(5-x),11.5-y),1.3,('#efe4cc','#e6cf9a','#d9c9a4')[i%3],(TER,'#3f6b5c','#5a4a7a',SAF)[i%4],('#211713','#d9d2c4')[k],k==1 or i%3==0,True,top=('bui','xoa')[i%2])
    for i in range(22): x=-13+i*1.35+.5*math.sin(i*3);y=25+3.2*(i%3);bo((x,y,Hh(hf,x,y)),rad(90 if i%2 else 70+i),1.15,('#efe5d2','#d9b58a','#a8714a')[i%3])
    for x in(-5,.6,6.2,12): [obj('hoa',leaves('hoa',[(x+2.8*t/20,18.2,6.4-.9*math.sin(math.pi*t/20)+random.gauss(0,.04)) for t in range(21) for _ in range(5)],.11,mat('hoa%d'%k,c,.8))) for k,c in enumerate(('#e8892a','#f0c040'))]
    vom(-16,42,0,9,5,3.6);vom(20,44,0,9,5,3.6);[co_(x,y,0,h,i) for i,(x,y,h) in enumerate(((-9,38,9),(0,44,10),(8,40,9),(14,36,9)))];xa_nui('#8fa8a8')
    light('AREA',(-2,2,8),(4,12,1),900,'#ffe4bc',6);rung(70);day(27,-40,'#ffd8a4',4.6,.5,.3,'#ecd6ae',289,'#ffe6c4');cam((-.1,-3.6,4.5),(2.3,12,2.35),27)
def mahavira():
    """Ngồi yên giữa rừng, muông thú tới gần."""
    hf=ground('#5f7a34','#4a6228',.8,90,8,near=10);song(-60,60,30,40,.35,'#4f8a86')
    nguoi((4.6,10.6,.42),rad(178),1.7,'#f4ecdc',None,'#2a1c16',False,True,top='bui',skin='#a86f49');obj('da',lathe('da',sphere(1.5,20,.36),stone('dat','#9a8c76','#6e6352',1,.95,.5,.05),40,lambda t,z:1+.06*math.sin(3*t+1)+.03*math.sin(7*t)),(4.6,10.7,0))
    r=R(8)
    for i,(x,y,h) in enumerate(((7.9,13.6,10),(-5.4,13,11),(1.3,18,11),(10.9,18,11),(-9.5,19,12),(5.6,22,11),(-2.6,24,12),(15,23,12),(-14,25,12),(9.5,28,12),(-6.5,31,12),(2,33,12))):
        t=stone('thansal','#8a7660','#5f4e3e',2.5,1,.6,.04);z=Hh(hf,x,y);b=r.uniform(-.4,.4);tube([(x,y,z-.3),(x+b*.3,y,z+h*.5),(x+b,y,z+h)],.24+.01*h,t);L=[]
        for k in range(9): a=k*2.4;q=r.uniform(.8,2.4);c=np.array([x+b+q*math.cos(a),y+q*math.sin(a),z+h*r.uniform(.66,1.05)]);tube([(x+b*.8,y,z+h*.62),tuple(c)],.06,t);u=np.random.normal(size=(620,3));u/=np.linalg.norm(u,axis=1)[:,None];L.append(c+u*1.35*np.random.uniform(.5,1,(620,1))*np.array([1,1,.5]))
        L=np.concatenate(L);[obj('l',leaves('l',L[j::2],.17,mat('sal%d'%j,cc,.55))) for j,cc in enumerate(('#5f8a3a','#87a548'))]
    nai((1.5,10.6,Hh(hf,1.5,10.6)),rad(-78),1.25);nai((.2,12.7,Hh(hf,.2,12.7)),rad(-110),1.1,gac=False);nai((7.5,9.4,.05),rad(75),1.15,gac=False,nam=True)
    # rắn, công, chim, kiến
    S=mat('ran','#5a5a34',.4);tube([(2.3+.11*k,8.3+.17*math.sin(k*.9),.08) for k in range(18)]+[(4.35,8.4,.3),(4.4,8.35,.5)],.055,S)
    B=mat('cong','#1f5f8a',.35);e=[obj('b',lathe('b',sphere(.2,14),B,20),(0,0,.55),(0,0,0),(.8,1.5,1)),tube([(0,.22,.65),(0,.34,.95),(0,.38,1.15)],.05,B),obj('d',lathe('d',sphere(.065,10),B,14),(0,.41,1.18)),*[tube([(0,-.2,.55),(q*.06,-.9,.35),(q*.13,-1.7,.06)],.035,mat('duoi%d'%(q%2),('#2f7a5a','#3f8f5a')[q%2],.5)) for q in(-3,-2,-1,0,1,2,3)],*[tube([(q*.06,0,.4),(q*.06,0,0)],.015,S) for q in(-1,1)]];grp((8.9,11.4,0),rad(110),1.25,e)
    W=mat('chim','#f4ecdc',.7)
    for x,y,z in((5.55,10.5,1.65),(3.7,9.7,.42),(6.3,10.2,.25),(2.9,9.3,.05)): grp((x,y,z),r.uniform(0,6),1.1,[obj('c',lathe('c',sphere(.09,10),W,14),(0,0,.1),(rad(20),0,0),(.8,1.5,.9)),obj('c',lathe('c',sphere(.05,10),W,12),(0,.12,.2)),tube([(0,.15,.2),(0,.21,.19)],.01,mat('mo','#d8682a',.5))])
    A=mat('kien','#1b1210',.4);[obj('k',lathe('k',sphere(.022,6),A,8),(-.5+.085*k,7.3+.28*math.sin(k*.22),Hh(hf,-.5+.085*k,7.3)+.03),(0,0,0),(1.6,.8,.8)) for k in range(70)]
    coday(hf,-15,17,2,26,15000,.3,lambda p:math.hypot(p[0]-4.6,p[1]-10.3)<1.9);f=mat('hoar','#f0d9e0',.6);obj('h',leaves('h',[(x,y,z+.28) for x,y,z in field(hf,-12,14,4,18,420,9)],.07,f))
    for a in((3,10,9),(-4,16,12)): light('SPOT',(a[0]-5,a[1]-2,15),(a[0]+1.4,a[1]+.6,0),2600,'#ffe6ae',.5,spot_size=rad(26),spot_blend=.9)
    light('AREA',(0,0,9),(4,10,1),420,'#fff0cc',5);day(36,-48,'#ffe6b4',5.4,.5,.3,'#c9d0a0',102,'#fff0d4');rung(46);cam((-.2,-3.6,3.3),(1.5,11,2.35),27)
def buddha():
    """Vườn Nai: bài giảng đầu tiên cho năm người bạn tu cũ."""
    hf=ground('#869a3c','#647a2c',.8,120,9,near=11);da(5.0,16.2,0,9.2,6.8,'#6b8f3c',12,10,4600);B=stone('be','#cfa878','#a07c50',.8,.95,.3,.03);obj('be',lathe('be',[(.01,.55),(1.55,.55),(1.62,.45),(1.5,.3),(1.6,0)],B,48),(4.7,11.7,0));obj('co',lathe('co',[(.01,.07),(1.1,.07),(1.2,0)],mat('cokusa','#a8b05a',.95),40),(4.7,11.6,.55))
    nguoi((4.7,11.6,.62),rad(180),1.72,SAF,None,'#211713',False,True,top='bupha',ao=SAF,quang=True,arm=(.28,.42,.92),skin='#b57a4f')
    for i,(x,y) in enumerate(((.9,10.4),(2.0,8.6),(4.2,7.7),(6.6,8.1),(8.2,9.8))): nguoi((x,y,Hh(hf,x,y)),math.atan2(-(4.7-x),11.6-y),1.25,('#c9702a','#b85a24')[i%2],top='troc',ao=('#c9702a','#b85a24')[i%2],sit=True,arm=(.03,.36,.72),arm2=(-.03,.36,.72))
    for x,y,a,g,n in((-2.6,11.8,-80,1,0),(-4.3,10.3,-60,0,1),(-5.8,13.5,-100,0,0),(10.4,12.8,85,0,1),(11.8,14.8,100,1,0),(-1.4,15.8,-120,0,0)): nai((x,y,Hh(hf,x,y)),rad(a),1.2,gac=bool(g),nam=bool(n))
    for x,y,h in((-9,19,6.5),(-14,24,7),(14,22,7),(-3,29,7),(9,32,7.5),(20,30,8)): tree(x,y,Hh(hf,x,y),h,3.0,'#7a9444',6,.16,int(x+40),dens=1600)
    coday(hf,-16,17,2,26,17000,.3,lambda p:math.hypot(p[0]-4.7,p[1]-11.7)<1.8);r=R(2);f=mat('ladg','#d8a23a',.7);obj('l',leaves('l',[(r.uniform(-2,10),r.uniform(6,16),.1 if r.random()<.75 else r.uniform(.5,6)) for _ in range(340)],.1,f))
    vom(-17,46,0,8,5,3.4);vom(-6,50,0,8,5,3.4,c='#c98a4a');xa_nui('#8fa8a8');light('AREA',(1,3,8),(4.7,11.6,1.5),420,'#ffdca4',4);day(15,-66,'#ffc27c',5.6,.48,.27,'#f0cf9a',221,'#ffd8a4');rung(70);cam((-.2,-3.9,3.7),(1.6,11.5,2.55),27)
def carvaka():
    """Một bữa tối có men rượu và tiếng cười; sau lưng, lễ tế vẫn bốc khói."""
    hf=ground('#7a5a42','#5a4030',.4,90,8);leu(9.6,17,0,1.5,rad(20),'#9a7a4a');vom(-1,24,0,8,4.5,3.2);vom(-13,26,0,8,4.5,3.2,rad(14),c='#a8502c')
    lua_(4.4,10.4,0,1.15,520);S=mat('sat2','#2a2422',.5);chum(4.4,10.6,.75,.85,'#5a3a2a','#3a1f14');[tube([(4.4+q*.75,10.6,0),(4.4+q*.3,10.6,.95)],.05,S) for q in(-1,1)]
    for x,y,s,c in((8.1,11.6,1.55,'#a8522e'),(9.3,10.6,1.35,'#b5683a'),(8.2,10.0,1.0,'#8a4528'),(9.9,12.3,1.5,'#8f4a2c'),(.1,13.4,1.3,'#a8522e')): chum(x,y,0,s,c,'#5a1f1a')
    box(2.0,1.3,.06,mat('chieu','#c9a35c',.95),(4.0,8.1,.05),bev=0);L=mat('lachuoi','#5f8a3a',.5);[box(.75,.42,.02,L,(3.5+i*.95,8.1,.1),(0,0,.2*i),.01) for i in range(2)];F=mat('cab','#c98a4a',.4)
    for i in range(4): grp((3.3+i*.38,8.1+.06*(i%2),.16),.5+i*.2,1,[obj('c',lathe('c',sphere(.09,10),F,14),(0,0,0),(0,0,0),(.6,2.0,.45)),obj('d',mesh('d',[(0,-.14,0),(-.09,-.3,0),(.09,-.3,0)],[(0,1,2)],F))])
    data=((2.1,9.6,'#3f6b5c',None,'khan',1),(6.5,8.8,'#a8321f','#a8321f','nu',0),(1.7,11.9,'#c9a25a',None,'bui',1),(5.7,7.4,'#efe4cc',None,'xoa',1),(6.9,12.4,'#5a4a7a',None,'khan',0),(3.0,13.2,'#d9793f','#d9793f','nu',0))
    C=mat('chen','#c9793f',.5)
    for i,(x,y,c,ao,tp,b) in enumerate(data):
        a=math.atan2(-(4.4-x),10.4-y);nguoi((x,y,0),a,1.35,c,(SAF,TER,'#efe4cc')[i%3],beard=b==1,sit=True,top=tp,ao=ao,arm=(.3,.44,(1.12,.85,1.2,.8,1.0,.9)[i]));v=Matrix.Rotation(a,3,'Z')@Vector((.3,.5,(1.12,.85,1.2,.8,1.0,.9)[i]+.05));obj('ch',lathe('ch',smoothprof([(.01,0),(.08,.01),(.1,.11),(.085,.1),(.01,.03)],5),C,20),(x+v.x*1.35,y+v.y*1.35,v.z*1.35))
    # bàn thờ lửa, thầy cúng, con dê
    B=stone('gachb','#a85a36','#7a3c24',1.4,.95,.5,.05);box(2.4,2.0,.4,B,(-6.2,15.2,.2));box(1.7,1.4,.3,B,(-6.2,15.2,.5));lua_(-6.2,15.2,.62,.9,260);nguoi((-7.9,14.7,0),rad(-75),1.3,'#efe4cc',SAF,'#e6e0d4',True,arm=(.2,.6,1.2));nguoi((-4.4,15.9,0),rad(110),1.25,'#efe4cc',TER,arm=(.2,.5,1.1))
    nai((-3.9,13.6,0),rad(60),.8,'#d9cdb8',gac=True);r=R(6);K=mat('khoi','#b8a8a0',1,Alpha=.10)
    for i in range(26): t=i/25;obj('k',lathe('k',sphere(.35+1.2*t,12),K,16),(-6.2+1.9*t*t+r.gauss(0,.2),15.4,1.8+6.5*t))
    lm=emis('denl','#ffbe6a',7)
    for x,y in((8.0,15.1),(1.4,21.5),(-3.2,21.5),(-12,23.5)): obj('dl',lathe('dl',sphere(.1,10),lm,12),(x,y,1.9));light('POINT',(x,y-.4,1.9),(0,0,0),60,'#ffae5a',.2)
    for x,y,h in((-9,21,8),(6,23,9),(13.5,21,9),(-17,24,9)): co_(x,y,0,h,int(h*2+x))
    coday(hf,-16,17,2,24,6000,.18,lambda p:0<p[0]<10.8 and p[1]>6.5);starry('#26304f','#3a4a66',.55,420,lo=10);light('AREA',(-6,0,12),(3,12,1),900,'#8fa4dc',8);light('AREA',(4,2,6),(4.4,10,1),170,'#ffc48a',4);haze('#4a4a6a',140,('haze1','denl','sao','luac'));cam((-.2,-3.7,3.9),(1.5,11.5,1.95),27)

# ---------- Tư tưởng ----------
def idea_uddalaka():
    """Bát nước muối lớn, đống muối, quả đa bổ đôi và cây đa."""
    F=stone('san','#b98a5c','#94693f',.4,.95,.4,.05);hf=ground('#8f9a46','#6c7a34',.5,110,10,near=16);obj('sn',lathe('sn',[(.01,.12),(11,.12),(11.3,-.2)],F,90),(.5,13,0))
    G=mat('kinh','#dff2f0',.02,Transmission_Weight=1,IOR=1.12);N_=mat('nuocm','#9fd4d6',.02,Transmission_Weight=.86,IOR=1.2)
    obj('b',lathe('b',smoothprof([(.01,.35),(.9,.4),(2.1,1.15),(2.5,2.3),(2.55,2.75)],9),G,80),(0,12.8,.1));obj('n',lathe('n',smoothprof([(.01,.42),(.88,.47),(2.05,1.2),(2.42,2.25),(2.43,2.3)],9)+[(.01,2.3)],N_,80),(0,12.8,.1));ring(0,12.8,2.86,2.55,.05,mat('mieng','#eafcfa',.1),0);obj('d',lathe('d',[(1.2,0),(1.0,.25),(.5,.45),(.01,.45)],mat('dedong','#b8783a',.35,.8),50),(0,12.8,.1))
    E=emis('hatmuoi','#fff6e0',3.2);r=R(3)
    for _ in range(330):
        z=r.uniform(.6,2.35);q=(.9+1.45*min(1,(z-.45)/1.5))*math.sqrt(r.random())*.95;a=r.random()*6.28;obj('m',lathe('m',sphere(r.uniform(.012,.03),5),E,6),(q*math.cos(a),12.8+q*math.sin(a),z+.1))
    W=mat('muoi','#fbf6ec',.5);obj('mu',lathe('mu',smoothprof([(.01,.95),(.35,.65),(.9,.15),(1.15,0)],6),W,40,lambda t,z:1+.05*math.sin(5*t+z*6)),(-5.3,10.8,.12));[box(.1*r.uniform(.5,1.4),.09,.09,W,(-5.3+r.gauss(0,.75),10.5+r.gauss(0,.5),.2),(r.random()*3,r.random()*3,0),.01) for _ in range(60)]
    nguoi((-3.5,11.6,.12),rad(-70),1.5,'#efe4cc',SAF,arm=(.2,.58,1.35));nguoi((-6.6,12.6,.12),rad(-80),1.55,'#efe4cc',TER,'#e9e3d6',True,arm=(.25,.5,1.2))
    # quả đa bổ đôi, hạt li ti, cây đa mọc lên
    Q=mat('voqua','#b0402a',.45);I=mat('ruot','#e8a878',.7);H=mat('hat','#5a3a1a',.5)
    for x,y,a in((4.3,9.3,-22),(6.3,9.0,18)):
        os=[obj('v',lathe('v',smoothprof([(.01,-.85),(.55,-.7),(.85,-.2),(.86,0)],7),Q,44)),obj('i',lathe('i',[(.01,-.03),(.79,.01)],I,44))]+[obj('h',lathe('h',sphere(.035,6),H,8),(q*math.cos(t),q*math.sin(t),.03),(0,0,0),(1,1,.6)) for q,t in((.68*math.sqrt(k/90),k*2.4) for k in range(90))];e=grp((x,y,.95),0,1,os);e.rotation_euler=(rad(56),0,rad(a))
    obj('h1',lathe('h1',sphere(.06,10),emis('hat1','#ffd98a',5),14),(5.3,7.9,.2));light('POINT',(5.3,7.7,.5),(0,0,0),18,'#ffd98a',.1);da(7.4,18.5,0,9,5.8,'#5f8f42',9,24,4200)
    for x,y,h in((-9,24,8),(-13,28,9),(-4,30,9)): co_(x,y,0,h,int(h+x+20))
    coday(hf,-20,20,3,30,8000,.3,lambda p:math.hypot(p[0]-.5,p[1]-13)<11.3);xa_nui('#8fa8a8');light('AREA',(-3,16,7),(0,12.8,1.5),700,'#fff0d0',3);day(20,-50,'#ffd49c',4.6,.5,.27,'#ecd6ae',238,'#ffe6c4');rung(70);cam((.1,-2.2,3.9),(.4,12,2.5),26)
def idea_yajnavalkya():
    """Mặt trời lặn, trăng, lửa, tiếng gọi, rồi chỉ còn người ngồi tự sáng."""
    hf=lambda x,y:.7*(fbm(x/8,y/8,5)-.5)+.5*np.exp(-((x-6.4)/2.6)**2-((y-11.5)/2.4)**2);grid('dat',-90,90,-7,110,300,300,hf,stone('dat','#5a5a6a','#3a3c50',.3,1,.5,.1))
    obj('mt',lathe('mt',sphere(7,40),emis('mtroi','#ff5a14',1.5),60),(-44,88,3.2));light('AREA',(-26,46,6),(-4,12,0),9000,'#ff8a4a',14);obj('tr',lathe('tr',sphere(4.6,40),emis('trang','#f6efd8',1.7),60),(-15,100,36))
    lua_(-5.6,10.6,Hh(hf,-5.6,10.6),1.2,330);nguoi((-7.3,11.4,Hh(hf,-7.3,11.4)),rad(-70),1.35,'#efe4cc',TER,'#211713',True,True,arm=(.2,.5,1.0))
    nguoi((-1.2,12.4,Hh(hf,-1.2,12.4)),rad(-88),1.45,'#cfc4ac','#6a5a8a',arm=(.05,.26,1.66),arm2=(-.05,.26,1.66))
    for k in range(6): q=.35+k*.34;tube([(-.55+k*.42,12.4+q*math.cos(t)*.9,2.45+q*math.sin(t)) for t in np.linspace(0,6.2832,49)],.016,emis('am%d'%k,'#a8c8ff',2.6-.38*k))
    z=Hh(hf,6.4,11.3);L=sang('tusang','#ffc864','#ff9a2e',.8);nguoi((6.4,11.3,z),rad(180),1.9,gio=L,sit=True);light('POINT',(6.4,10.2,z+1.4),(0,0,0),620,'#ffd48a',.9);light('POINT',(6.4,12.9,z+1.4),(0,0,0),240,'#ffd48a',.9)
    for k in range(4): ring(6.4,11.6,z+1.25,1.75+.55*k,.012,emis('vt%d'%k,'#ffdf9c',1.7-.35*k),math.pi/2)
    r=R(5);S=emis('bui','#ffe8b8',3.5);[obj('b',lathe('b',sphere(r.uniform(.012,.035),6),S,8),(6.4+q*math.cos(a),11.3+r.uniform(-1,1),z+1.3+q*math.sin(a))) for q,a in((r.uniform(1,4.2),r.uniform(-.3,3.4)) for _ in range(150))]
    da(12.8,19,0,10,6,'#3a5a5a',5,24,3000);tree(-13.5,19,0,8,3.2,'#3f5a52',6,.16,4,dens=1700);blades([p for p in field(hf,-16,17,2,26,15000,4) if math.hypot(p[0]-6.4,p[1]-11.3)>1.3],.3,mat('cod','#5a6f6a',.9),.5,.015)
    starry('#141a38','#3a4a66',.6,700,7,6,150,118);light('AREA',(0,-2,13),(0,12,0),2600,'#8fa4e0',9);haze('#3a3a5c',150,('haze1','trang','mtroi','sao','luac','tusang','bui'));cam((0,-3.6,3.6),(.2,12,2.9),26)
def idea_mahavira():
    """Linh hồn như quả cầu sáng: bụi nghiệp bám vào thì nặng và tối, cạo sạch thì bay lên."""
    hf=lambda x,y:.9*(fbm(x/8,y/8,5)-.5)-.9*np.exp(-((x-1.9)/1.9)**2-((y-11)/1.6)**2);grid('dat',-90,90,-7,110,300,300,hf,stone('dat','#8a6a50','#63493a',.3,1,.6,.12));r=R(4);D=[mat('hat%d'%i,c,.9) for i,c in enumerate(('#4a3226','#6b4632','#2f211b'))]
    def cau(x,y,z,q,st,c='#ffe6a8'): obj('j',lathe('j',sphere(q,40),sang('jiva%.1f'%st+c,c,'#ffab3a',.3+.28*st),60),(x,y,z));light('POINT',(x,y-q-.6,z),(0,0,0),130*st*q,'#ffdf9a',.5)
    def bui(x,y,z,q,n,lo=.05,hi=.15,am=False):
        for i in range(n): a=r.random()*6.283;u=r.uniform(-1,1);w=math.sqrt(1-u*u);obj('h',lathe('h',sphere(r.uniform(lo,hi),7,.8),D[i%3],9),(x+q*w*math.cos(a),y+q*w*math.sin(a),z+q*u))
    cau(-6.4,12,4.0,1.15,2.6)
    cau(-2.3,11.5,2.9,1.15,1.7);bui(-2.3,11.5,2.9,1.18,150)
    for i in range(260): t=r.random()**.7;a=r.uniform(-.5,.5);obj('h',lathe('h',sphere(r.uniform(.025,.09),6),D[i%3],8),(-2.3-1.1*math.cos(a)*(1-t)-t*(2.6+a)+r.gauss(0,.12),11.2+r.gauss(0,.3),2.9-t*2.7+.9*math.sin(t*5)*.5+r.gauss(0,.2)))
    e=nguoi((-5.5,10.4,Hh(hf,-5.5,10.4)),rad(-70),1.25,'#a8321f','#5a4a3a','#1b1210',True,arm=(.2,.5,1.75),top='xoa');p=Vector((-5.5,10.4,0));tube([(-4.9,10.55,2.1),(-4.3,10.5,3.0)],.06,mat('gay','#4a2f1c',.8))
    cau(1.9,11,.55,1.15,.5,'#e0a060');bui(1.9,11,.55,1.2,900,.08,.2);bui(1.9,11,.55,1.33,240,.08,.24)
    cau(6.6,12,5.3,1.2,3.6,'#fff2cc');bui(6.6,12,5.3,1.22,10)
    for i in range(170): t=r.random();obj('h',lathe('h',sphere(r.uniform(.02,.08),6),D[i%3],8),(6.6+r.gauss(0,.5+.9*t),12+r.gauss(0,.4),3.9-3.7*t))
    obj('da',lathe('da',sphere(1.1,18,.3),stone('bd','#9a8c76','#6e6352',1,.95,.5,.05),36),(6.6,10.9,Hh(hf,6.6,10.9)));nguoi((6.6,10.7,Hh(hf,6.6,10.7)+.28),rad(180),1.45,'#f4ecdc',None,'#2a1c16',False,True,skin='#a86f49')
    B=mat('choi','#f4ecdc',.9);tube([(8.1,9.9,.15),(8.8,10.1,.25)],.045,mat('gay','#4a2f1c',.8));blades([(8.75+r.gauss(0,.05),10.1+r.gauss(0,.05),.2) for _ in range(60)],.5,B,1.1,.012,2,.3)
    blades(field(hf,-16,17,2,26,9000,4),.24,mat('cod','#8f8258',.9),.5,.014);[mountain(x,y,-2,a,h,mat('nuim',c,1),s) for x,y,a,h,c,s in((-36,80,40,20,'#6a5a6a',2),(24,92,50,26,'#7a6672',5))]
    obj('tr',lathe('tr',sphere(.01,4),D[0],6),(0,0,-9));light('AREA',(-8,0,12),(0,12,1),1100,'#ffc890',8);light('AREA',(9,4,12),(4,12,2),700,'#a8b8f0',7);starry('#3a3560','#3a4a66',.8,260,9,16,150,118);haze('#8a6a6a',120,('haze1',)+tuple(m.name for m in bpy.data.materials if m.name.startswith('jiva')));cam((0,-3.6,3.9),(.2,12,2.75),26)
def idea_buddha():
    """Cỗ xe tháo rời thành năm phần; ở giữa không còn vật gì gọi là xe."""
    hf=ground('#8f9e40','#6c8030',.6,120,9,near=15);W=mat('goxe','#7a3f22',.55);C=mat('son'+TER,TER,.5);G=mat('vangn','#e0a63a',.3,1);ox_,oy=.9,11.6
    def phan(loc,rot,os): e=grp(loc,0,1.55,os);e.rotation_euler=rot;return e
    phan((-4.9,11.2,3.3),(rad(8),rad(8),rad(68)),[wheel(0,0,0,.85,W,16)]);phan((5.7,11.0,2.2),(rad(-6),rad(-10),rad(112)),[wheel(0,0,0,.85,W,16)])
    phan((.3,11.2,1.15),(0,rad(8),rad(6)),[tube([(-1.25,0,0),(1.25,0,0)],.07,W)]+[obj('k',lathe('k',[(.01,-.1),(.1,-.1),(.1,.1),(.01,.1)],G,16),(q*1.25,0,0),(0,rad(90),0)) for q in(-1,1)])
    phan((1.0,12.0,4.0),(rad(6),rad(-6),rad(16)),[box(1.5,1.15,.1,W),box(1.5,.08,.62,C,(0,.55,.3)),box(.08,1.15,.5,C,(-.72,0,.25)),box(.08,1.15,.5,C,(.72,0,.25)),box(1.55,.1,.07,G,(0,.55,.63)),*[obj('hs',lathe('hs',[(.01,.02),(.13,.02),(.13,0)],G,18),(-.72+.48*i,-.01+.505,.32),(rad(90),0,0)) for i in range(4)]])
    phan((5.0,12.4,5.0),(rad(4),rad(14),rad(-10)),[obj('l',lathe('l',smoothprof([(.01,.45),(.5,.34),(1.0,.12),(1.2,-.08)],6),mat('longx','#e8b45a',.8),44,lambda t,z:1+.02*math.sin(12*t))),tube([(0,0,.3),(0,0,-1.1)],.03,W)]+[tube([(1.2*math.cos(t),1.2*math.sin(t),-.08),(1.2*math.cos(t),1.2*math.sin(t),-.25)],.012,G) for t in np.linspace(0,6.28,25)])
    phan((-3.0,11.8,5.5),(0,rad(-14),rad(-12)),[tube([(-1.7,0,-.1),(0,0,.12),(1.7,0,.1)],.06,W),tube([(1.7,-.75,.1),(1.7,.75,.1)],.05,W)])
    # đường nối mảnh, và khoảng trống ở giữa
    E=emis('noi','#fff0c0',2.2);c0=(.5,11.8,2.75)
    for p in((-4.9,11.2,3.3),(5.7,11.0,2.2),(.3,11.2,1.3),(1.0,12.0,3.9),(5.0,12.4,4.7),(-3.0,11.8,5.3)):
        for k in range(1,15): t=.16+.66*k/15;obj('c',lathe('c',sphere(.022,6),E,8),tuple(c0[i]+(p[i]-c0[i])*t for i in range(3)))
    ring(*c0,.5,.02,E,math.pi/2)
    nguoi((3.2,8.9,0),rad(35),1.4,'#c9702a',ao='#c9702a',top='troc',arm=(.25,.5,1.5),skin='#a86f49');nguoi((-.9,8.7,0),rad(-15),1.4,'#efe4cc','#3f6b5c','#211713',True,top='khan',arm=(.1,.35,1.72))
    ngua((8.6,13.4,0),rad(70),1.35,'#efe5d2');ngua((10.2,15.4,0),rad(84),1.3,'#b9793f')
    for x,y,h in((-10,18,6.5),(-15,25,7),(14,25,7),(-5,32,7),(5,36,7.5)): tree(x,y,0,h,3.0,'#7a9444',6,.16,int(x+44),dens=1600)
    for x,y,h in((-8,27,9),(18,24,9)): co_(x,y,0,h,int(h+x+20))
    coday(hf,-16,17,2,28,17000,.26);xa_nui('#8fa8a8');day(25,-52,'#ffd8a0',5,.52,.27,'#ecdab0',238,'#ffe8c8');rung(70);cam((0,-3.8,3.7),(.5,12,2.95),26)
def idea_carvaka():
    """Đất, nước, lửa, gió để riêng; ủ chung trong chum thì ý thức bay lên; chum vỡ thì hết."""
    F=stone('san','#7a5a44','#573c2c',.45,.9,.5,.05);box(70,60,.3,F,(0,22,-.15),bev=0);P=stone('bu','#a8744a','#7f5232',1,.9,.4,.03);r=R(3)
    def be(x,y,h=.8): obj('be',lathe('be',[(.01,h),(.72,h),(.78,h-.1),(.66,h-.25),(.7,.1),(.82,0)],P,44),(x,y,0))
    for x,y in((-8.2,11.4),(-6.5,10.1),(-4.9,11.9),(-3.5,10.3)): be(x,y)
    obj('dt',lathe('dt',smoothprof([(.01,.62),(.3,.4),(.62,0)],6),stone('datset','#8a5a3a','#5f3b24',2.5,1,.7,.05),40,lambda t,z:1+.08*math.sin(5*t+z*8)),(-8.2,11.4,.8))
    obj('bn',lathe('bn',smoothprof([(.01,0),(.3,.02),(.58,.3),(.55,.3),(.01,.08)],6),mat('dongb','#b8783a',.3,.8),44),(-6.5,10.1,.8));obj('nn',lathe('nn',[(.01,.26),(.54,.26)],mat('nuocx','#3f9fb0',.03),40),(-6.5,10.1,.8));obj('gi',lathe('gi',sphere(.13,14,1.3),mat('nuocg','#7fd0dc',.02,Transmission_Weight=.6),20),(-6.5,10.1,1.55))
    lua_(-4.9,11.9,.75,.75,150);V=emis('gio','#cfe6ff',1.5)
    for k in range(4): tube([(-3.5+(.16+.05*k+.028*t)*math.cos(t+k*1.57),10.3+(.16+.05*k+.028*t)*math.sin(t+k*1.57),.95+.15*t) for t in np.linspace(0,9,50)],.014,V)
    # chum ủ
    def big(x,y,s,c='#a8522e'): chum(x,y,0,s,c,'#5a1f1a')
    big(1.2,11.8,2.5);r2=R(5);O=mat('bot','#e8c49a',.5);[obj('b',lathe('b',sphere(r2.uniform(.03,.09),8),O,10),(1.2+q*math.cos(a),11.8+q*math.sin(a),2.27)) for q,a in((.5*math.sqrt(r2.random()),r2.random()*6.28) for _ in range(60))]
    J=emis('yt','#ffcf7a',2.3);nguoi((1.2,11.9,3.0),rad(180),1.75,gio=sang('ytn','#ffc864','#ff8f2a',.75),sit=True);light('POINT',(1.2,10.6,4.2),(0,0,0),430,'#ffcf7a',.8)
    for _ in range(170): t=r.random();obj('b',lathe('b',sphere(r.uniform(.012,.04),6),J,8),(1.2+r.gauss(0,.16+.5*t),11.8+r.gauss(0,.2),2.3+2.9*t*r.random()))
    for i in range(24): a=i/23;q=[(-3.1,10.5),(-4.4,11.6),(-6,10.3),(-7.6,11.3)][i%4];t=.15+.75*a;obj('b',lathe('b',sphere(.03,6),emis('dc','#ffdca0',2.5),8),(q[0]+(0.4-q[0])*t,q[1]+(11.6-q[1])*t,1.2+1.9*math.sin(math.pi*t)*.8+.9*t))
    # chum vỡ
    X,Y=6.8,11.2;S=stone('dat#8f4a2c','#8f4a2c','#6a3220',2,.8,.3,.02);obj('v',lathe('v',smoothprof([(.01,0),(.4,.04),(.95,.6),(1.02,.95)],6),S,44,lambda t,z:1),(X,Y,0))
    for i in range(20):
        a=r.random()*6.28;q=r.uniform(1.1,2.4);n=5;pts=[(.3*r.uniform(.6,1.2)*math.cos(k*1.257),.26*r.uniform(.6,1.2)*math.sin(k*1.257)) for k in range(n)];o=obj('m',mesh('m',[(u,v,0) for u,v in pts]+[(u*.96,v*.96,.06) for u,v in pts],[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(k,(k+1)%n,(k+1)%n+n,k+n) for k in range(n)],S),(X+q*math.cos(a),Y+.7*q*math.sin(a),.05),(r.uniform(-.5,.5),r.uniform(-.5,.5),a),r.uniform(.7,1.4))
    obj('vu',lathe('vu',smoothprof([(.01,.035),(1.4,.03),(1.9,.005)],6),mat('ruouv','#4a1a16',.08),50,lambda t,z:1+.14*math.sin(3*t)+.08*math.sin(7*t)),(X-.2,Y-.6,0),(0,0,0),(1.1,.7,1))
    nguoi((9.5,12.3,0),rad(100),1.5,'#efe4cc',SAF,'#e6e0d4',True,arm=(.2,.5,1.3));nguoi((4.1,13.4,0),rad(-140),1.5,'#3f6b5c',TER,'#211713',True,top='khan',arm=(.25,.5,1.3))
    M=mat('cotd','#7a2c1c',.5);[obj('c',lathe('c',smoothprof([(.5,0),(.5,.3),(.26,.55),(.24,6.4),(.5,6.9)],5),M,30),(x,18,0)) for x in(-10.5,-3.5,3.5,10.5)];box(40,.5,.7,M,(0,18,7.2));box(60,.3,14,stone('tuong','#b06a42','#9a5836',.25,1,.2,.03),(0,21,7),bev=0)
    for x in(-7,0,7): obj('cs',mesh('cs',[(1.3*math.cos(t),0,1.9*math.sin(t)) for t in np.linspace(0,math.pi,25)]+[(-1.3,0,-1.2),(1.3,0,-1.2)],[tuple(range(27))],emis('cuas','#7f9fd8',1.1)),(x,20.8,3.4));tube([(x+1.4*math.cos(t),20.75,3.4+2.0*math.sin(t)) for t in np.linspace(0,math.pi,25)],.1,M)
    light('AREA',(-7,2,9),(-6,11,1),620,'#ffd9a8',4);light('AREA',(7,3,9),(7,11,0),380,'#a8bcf0',4);light('AREA',(0,2,10),(0,13,1),1300,'#ffe0b8',7);flat('#3a3040',.5);cam((-.2,-2.9,4.0),(.1,12,2.75),26)
if __name__=='__main__':
    for a in sys.argv[4:]:
        reset();random.seed(7);np.random.seed(7);t=time.time();globals()[a.replace('-','_')]();render(f'{HERE}/out/{a}.png',int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),{'carvaka':1.1,'idea-yajnavalkya':.7,'idea-carvaka':.45,'idea-mahavira':.55}.get(a,.62),look='AgX - Punchy',bounces=8);print('DONE',a,round(time.time()-t),flush=True)
