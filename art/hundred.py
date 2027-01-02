"""Cảnh Bách gia Trung Hoa. python hundred.py RỘNG CAO SỐ_MẪU tên ... (cảnh tư tưởng mang tên idea_…)"""
from cast import *
from cast import robe,tree,water,day,house,rocks,ring,table,jar,lamp,cloudsea,mountain
from cast import robe as _robe,tree as _tree,day as _day
RED='#a8321f';INK='#1d1714'
def robe(loc,rot=0,s=1,c='#e8dcc4',c2=None,hair='#3a2a20',beard=True,hat=None,arm=None,sit=False,skin='#c98f68'):
    """Áo vạt chéo, đai lưng, ống tay rộng, tóc búi; hat 'cao' là mũ quan đen."""
    c2=c2 or '#2f2620';e=_robe(loc,rot,s,c,None,hair,beard,'toc' if hat=='toc' else None,arm,sit,skin);z=-.42 if sit else 0;t=mat('vien'+c2,c2,.85);h=mat('bui'+hair,hair,.95);m=mat('tay'+c,c,.9);Z=1.72+z
    os=[tube([(q*.09,-.03,1.575+z),(q*.115,.09,1.535+z),(q*.10,.175,1.46+z),(q*.035,.215,1.35+z),(-q*.09,.215,1.2+z),(-q*.16,.19,1.09+z)],.028,t) for q in(-1,1)]+[obj('dai',lathe('dai',[(.262,-.05),(.272,0),(.262,.05)],t,36),(0,0,1.08+z),(0,0,0),(1,.77,1)),box(.07,.03,.42,t,(.03,.215,.86+z),(rad(-7),0,0),.01)]
    if not sit: os.append(obj('gau',lathe('gau',[(.335,.02),(.34,.09),(.33,.1)],t,56,lambda a,b:1+.06*math.sin(9*a)+.03*math.sin(5*a+1)),(0,0,0),(0,0,0),(1,.76,1)))
    hd=(.30,.20,1.02+z) if arm is None else arm
    for sx,hh in((1,hd),(-1,(-.26,.2,1.0+z))):
        p=Vector((sx*.24,0,1.33+z));q=Vector(hh);d=q-p;L=d.length;o=obj('ong',lathe('ong',smoothprof([(.07,0),(.095,L*.5),(.125,L*.92),(.11,L*.93),(.01,L*.9)],5),m,22),p,d.to_track_quat('Z','Y').to_euler());os.append(o);o=obj('ong',lathe('ong',[(.127,L*.86),(.132,L*.93),(.115,L*.94)],t,22),p,d.to_track_quat('Z','Y').to_euler());os.append(o)
    if hat in('tu','cao'): os+=[obj('bui',lathe('bui',sphere(.062,12,1.1),h,18),(0,-.035,Z+.185)),obj('day',lathe('day',[(.05,-.02),(.058,0),(.05,.02)],t,18),(0,-.035,Z+.135)),tube([(-.1,-.035,Z+.18),(.1,-.035,Z+.18)],.008,mat('tram','#d8b46a',.4))]
    if hat=='cao': K=mat('mu','#1a1613',.6);os+=[box(.15,.15,.16,K,(0,-.03,Z+.21),(rad(-10),0,0),.02),box(.2,.34,.025,K,(0,-.03,Z+.30),(rad(-8),0,0),.008)]+[tube([(q*.1,.02,Z+.14),(q*.11,.04,Z-.03),(0,.1,Z-.15)],.006,K) for q in(-1,1)]
    for o in os: o.parent=e
    return e
def tree(x,y,z,h,R_,c='#6d8a3c',n=5,leaf=.16,seed=1,tr='#4a3222',dens=2400):
    """Cây dáng nghiêng, tán xếp tầng."""
    r=R(seed);t=mat('than'+tr,tr,.95);w=.042*h;lx=r.uniform(-.13,.13)*h;tp=(x+lx,y,z+h*.62);tube([(x,y,z-.2),(x-lx*.3,y,z+h*.22),(x+lx*.5,y,z+h*.45),tp],w,t);pts=[];k=n+4
    for i in range(k):
        a=i*2.4+r.random();u=i/(k-1);d=R_*(1.0-.72*u)*r.uniform(.75,1.05);cx,cy,cz=tp[0]+d*math.cos(a),tp[1]+d*math.sin(a)*.8,z+h*(.55+.42*u)+r.uniform(-.06,.06)*h;tube([(x+lx*(.5+.5*u),y,z+h*(.42+.2*u)),((tp[0]+cx)/2,(tp[1]+cy)/2,cz-.12*h*(1-u)),(cx,cy,cz-.05*h)],w*.34,t)
        q=np.random.normal(size=(int(dens*.55),3));q/=np.linalg.norm(q,axis=1)[:,None];pts.append(np.array([cx,cy,cz])+q*R_*r.uniform(.4,.56)*np.random.uniform(.55,1,(len(q),1))*np.array([1,1,.42]))
    P=np.concatenate(pts);np.random.shuffle(P);f=lambda g:'#%02x%02x%02x'%tuple(min(255,int(int(c[i:i+2],16)*g)) for i in(1,3,5))
    for i,g in enumerate((1,.74,1.16)): cc=f(g);obj('la',leaves('la',P[i::3],leaf,mat('la'+cc,cc,.75)))
def day(elev=30,az=-55,warm='#ffdcae',p=5,cover=.5,st=.25,hz='#e6d8c0',k=260,tint='#fff0dc',skip=(),low=-3.2):
    V=1500;q=stone('xa','#a39c6a','#8a8658',.02,1,.1,.1);obj('xa',mesh('xa',[(-V,20,low),(V,20,low),(V,V,low),(-V,V,low)],[(0,1,2,3)],q));_day(elev,az,warm,p*1.12,cover,st*.72,hz,k*2.3,tint,skip)
def grp(loc,rot,s,os):
    e=obj('nhom',None,loc,(0,0,rot),s)
    for o in os: o.parent=e
    return e
def roof(w,d,h,m,k=.55,lift=.35,n=33):
    """Mái cong bốn phía, góc hếch lên."""
    V=[];F=[]
    for j in range(n):
        for i in range(n):
            u=2*i/(n-1)-1;v=2*j/(n-1)-1;t=max(abs(v),max(0,(abs(u)-k)/(1-k)));V.append((u*w/2,v*d/2,h*(1-t)**1.45+lift*(abs(u)*abs(v))**5))
    for j in range(n-1):
        for i in range(n-1): a=j*n+i;F.append((a,a+1,a+n+1,a+n))
    return mesh('mai',V,F,m,True)
def hall(x,y,z,w,d,h,rot=0,s=1,c=RED,tile='#3a4448',wall=None,steps=True):
    P=mat('cot'+c,c,.55);T=mat('ngoi'+tile,tile,.7);B=stone('nen','#b9a98c','#8f8068',.8,.9,.3,.03);G=mat('vien','#c9973e',.5);os=[box(w+1.2,d+1.2,.5,B,(0,0,.25),bev=.03)]
    n=max(3,int(w/1.5))
    for i in range(n+1):
        for yy in(-d/2,d/2): os.append(obj('c',lathe('c',[(.14,0),(.12,h)],P,20),(-w/2+i*w/n,yy,.5)))
    os+=[box(w+.4,.22,.35,P,(0,-d/2,h+.45)),box(w+.5,.24,.08,G,(0,-d/2-.01,h+.28),bev=0)]
    if wall: os.append(box(w,.15,h,mat('vach'+wall,wall,.9),(0,d/2-.1,.5+h/2),bev=0))
    for i in range(n): os.append(box(.5,.3,.16,P,(-w/2+(i+.5)*w/n,-d/2,h+.72)))
    os+=[obj('mai',roof(w+2.4,d+2.4,h*.62,T),(0,0,h+.75)),box(w*.62,.22,.28,T,(0,0,h+.78+h*.6))]
    for i in range(-int((w+2)*2),int((w+2)*2)+1):
        u=i/((w+2.4)*2)*2
        if abs(u)<.97: os.append(obj('ng',lathe('ng',[(.05,0),(.05,.1),(.01,.1)],T,10),(u*(w+2.4)/2,-(d+2.4)/2,h+.75+.35*abs(u)**5),(rad(90),0,0)))
    if steps: os+=[box(1.8,.4,.14*(3-i),B,(0,-d/2-.8-i*.4,.07*(3-i)),bev=.01) for i in range(3)]
    return grp((x,y,z),rot,s,os)
def wall(x,y,z,L,h,c='#b99a6c',c2='#94774e',rot=0,gate=True,tower=True,th=2.2):
    """Tường thành đất nện, có cổng và lầu."""
    M=stone('thanh'+c,c,c2,.35,.95,.5,.08);D=mat('cong','#2a1a12',.9);os=[]
    if gate: os+=[box((L-2.2)/2,th,h,M,(q*(L/4+.55),0,h/2),bev=.05) for q in(-1,1)]+[box(2.4,th,h*.36,M,(0,0,h*.82),bev=0),box(2.2,.2,h*.66,D,(0,.5,h*.33),bev=0)]
    else: os.append(box(L,th,h,M,(0,0,h/2),bev=.05))
    for i in range(int(L/.9)): os.append(box(.5,.35,.5,M,(-L/2+.45+i*.9,-th/2+.17,h+.25),bev=.02))
    e=grp((x,y,z),rot,1,os)
    if tower: hall(0,0,h,3.6,1.5,1.5,steps=False).parent=e
    return e
def banner(x,y,z,h=4,c=RED,w=.9,wind=.5,ch=None):
    tube([(x,y,z),(x,y,z+h)],.035,mat('can','#4a2c1a',.8));V=[];F=[];n=14
    for j in range(2):
        for i in range(n): t=i/(n-1);V.append((x+wind*t*1.9*w,y+.14*math.sin(t*7+j),z+h-.1-j*w-.25*t*(1-wind)))
    F=[(i,i+1,n+i+1,n+i) for i in range(n-1)];obj('co',mesh('co',V,F,mat('vai'+c,c,.9),True))
def slips(loc,rot=0,s=1,n=26,h=1.5,curl=6,seed=1,ink=True):
    """Cuộn thẻ tre mở: n thẻ, hai đầu cuộn lại."""
    M=[mat('tre%d'%i,c,.6) for i,c in enumerate(('#d8b673','#cba55f','#e0c184'))];K=mat('muc',INK,.8);D=mat('day','#7a2a1c',.9);r=R(seed);os=[];pr=[];V=[];F=[]
    for i in range(-curl,n+curl):
        k=0 if 0<=i<n else (i-n+1 if i>=n else -i);side=1 if i>=n else -1;a=k*.62;q=.19-.012*k
        if k: x=(n*.1/2)*side+side*q*math.sin(a);z=q-q*math.cos(a)+.015;ry=-side*a
        else: x=(i-n/2+.5)*.1;z=.015;ry=0
        os.append(box(.088,h,.022,r.choice(M),(x,0,z),(0,ry,0),.006));pr.append((x,0,z))
        if ink and not k:
            for g in range(int(h/.15)-1):
                for _ in range(4):
                    cx=x+r.uniform(-.02,.02);cy=h/2-.12-g*.15+r.uniform(-.04,.04);lx,ly=(r.uniform(.02,.032),.005) if r.random()<.6 else(.005,r.uniform(.02,.045));b=len(V);V+=[(cx-lx,cy-ly,.028),(cx+lx,cy-ly,.028),(cx+lx,cy+ly,.028),(cx-lx,cy+ly,.028)];F.append((b,b+1,b+2,b+3))
    if F: os.append(obj('chu',mesh('chu',V,F,K)))
    for yy in(-h*.3,h*.3): os.append(tube([(x,yy,z+.016) for x,_,z in pr],.009,D))
    return grp(loc,rot,s,os)
def roll(loc,rot=0,s=1,h=.9): 
    M=mat('tre9','#cba55f',.6);D=mat('day','#7a2a1c',.9);os=[obj('cu',lathe('cu',[(.01,-h/2),(.1,-h/2),(.1,h/2),(.01,h/2)],M,18,lambda t,z:1+.08*abs(math.sin(9*t)),smooth=False),(0,0,0),(rad(90),0,0))]+[obj('d',lathe('d',[(.1,-.015),(.118,0),(.1,.015)],D,18),(0,q,0),(rad(90),0,0)) for q in(-h*.25,h*.25)]
    return grp(loc,rot,s,os)
def ding(x,y,z,s=1):
    """Đỉnh đồng ba chân."""
    M=stone('dong','#5f8f7a','#3a5a4a',3,.45,.5,.03);M.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.55
    os=[obj('d',lathe('d',smoothprof([(.01,.5),(.35,.55),(.6,.8),(.62,1.05),(.7,1.12),(.6,1.1),(.55,.85),(.01,.65)],6),M,60,lambda t,z:1+.02*math.sin(16*t)*(z<1)))]+[obj('ch',lathe('ch',[(.09,0),(.07,.35),(.13,.7),(.01,.72)],M,18),(.42*math.cos(a),.42*math.sin(a),0)) for a in(.5,2.6,4.7)]+[ring(q*.6,0,1.28,.17,.045,M,math.pi/2) for q in(-1,1)]
    return grp((x,y,z),0,s,os)
def wheel(x,y,z,q,m,n=20,rot=0):
    """Bánh xe dựng đứng, trục theo phương x."""
    os=[tube([(0,q*math.cos(t),q*math.sin(t)) for t in np.linspace(0,2*math.pi,61)],.055*q,m),obj('tr',lathe('tr',[(.01,-.2*q),(.09*q,-.2*q),(.15*q,0),(.09*q,.2*q),(.01,.2*q)],m,20),(0,0,0),(0,rad(90),0))]+[tube([(0,.12*q*math.cos(a),.12*q*math.sin(a)),(0,q*math.cos(a),q*math.sin(a))],.02*q,m) for a in np.linspace(0,2*math.pi,n+1)[:-1]]
    return grp((x,y,z),rot,1,os)
def ngua(loc,rot=0,s=1,c='#6a4028'):
    """Ngựa bước nước kiệu, đầu về +y."""
    M=mat('long'+c,c,.55);D=mat('bom','#1f1512',.9);S=lambda q,l,sc,rt=(0,0,0):obj('o',lathe('o',sphere(q,18),M,26),l,rt,sc);os=[S(.34,(0,0,1.12),(.82,1.85,.95)),S(.33,(0,-.42,1.16),(.86,1,1)),S(.31,(0,.42,1.14),(.84,1,1.08)),S(.15,(0,1.06,1.78),(.72,1.55,.85),(rad(-38),0,0)),S(.1,(0,1.25,1.62),(.8,1.15,.85),(rad(-38),0,0))]
    for k in range(7): t=k/6;os.append(S(.235-.085*t,(0,.52+.44*t,1.3+.5*t),(.62,1,1.05)))
    for x,y,a,b in((-.15,.5,.34,-.12),(.15,.46,-.05,-.02),(-.16,-.55,-.1,-.05),(.16,-.5,.3,-.1)): os+=[tube([(x,y,1.0),(x,y+a*.55,.62)],.085,M),tube([(x,y+a*.55,.62),(x,y+a*.55+b,.1)],.052,M),obj('mg',lathe('mg',[(.075,0),(.06,.12),(.01,.12)],D,12),(x,y+a*.55+b,0))]
    os+=[tube([(0,.42+.42*t,1.55+.47*t) for t in np.linspace(0,1,6)],.05,D),tube([(0,-.72,1.3),(0,-.98,1.1),(0,-1.02,.62)],.06,D)]+[obj('tai',lathe('tai',[(.035,0),(.01,.13)],M,8),(q*.07,.96,1.9)) for q in(-1,1)]
    return grp(loc,rot,s,os)
def chariot(loc,rot=0,s=1,c=RED,two=True):
    """Xe ngựa chạy về phía +y."""
    W=mat('goxe','#4a2414',.6);C=mat('son'+c,c,.5);os=[wheel(q*.85,0,.72,.72,W) for q in(-1,1)]+[tube([(-.9,0,.72),(.9,0,.72)],.05,W),box(1.3,1.1,.1,W,(0,0,.85)),box(1.3,.08,.5,C,(0,.52,1.1)),box(.08,1.1,.5,C,(-.62,0,1.1)),box(.08,1.1,.5,C,(.62,0,1.1)),tube([(0,.5,.85),(0,1.6,1.05),(0,2.7,1.25)],.05,W),tube([(0,-.1,.9),(0,-.1,3.0)],.03,W),obj('long',lathe('long',smoothprof([(.01,.35),(.5,.28),(1.0,.1),(1.25,-.08)],6),mat('longx','#d8a24a',.8),40),(0,-.1,2.85)),tube([(-.95,2.6,1.3),(.95,2.6,1.3)],.035,W)]
    for q,cc in((-.5,'#4a2e20'),(.5,'#8a5a38')):
        os.append(ngua((q,2.2,0),0,1.0,cc))
    os+=[robe((-.28,.15,.9),0,.95,'#3f6b66','#d8a24a','#1f1712',False,'tu',arm=(.25,.55,1.15))]+([robe((.3,-.1,.9),0,.98,'#efe2c4',c,'#8a8378',True,'tu')] if two else [])
    return grp(loc,rot,s,os)
def ox(loc,rot=0,s=1,c='#4f463f'):
    """Trâu, đầu về +y."""
    M=mat('trau'+c,c,.8);H=mat('sung','#2a2420',.5);S=lambda q,l,sc,r=(0,0,0):obj('o',lathe('o',sphere(q,18),M,26),l,r,sc);os=[S(.5,(0,0,1.0),(.95,1.9,1)),S(.42,(0,.55,1.1),(.95,1.0,1.05)),S(.24,(0,1.22,1.12),(.9,1.5,.95),(rad(-25),0,0)),S(.13,(0,1.52,.95),(1,1,.9))]+[tube([(a*.28,b,.9),(a*.3,b+.04,.45),(a*.28,b,0)],.1,M) for a in(-1,1) for b in(-.62,.55)]+[tube([(q*.12,1.08,1.32),(q*.5,1.0,1.42),(q*.72,.78,1.62)],.05,H) for q in(-1,1)]+[tube([(0,-.92,1.15),(.05,-1.08,.8),(0,-1.05,.45)],.025,M)]
    return grp(loc,rot,s,os)
def blades(pts,h,m,bend=.5,w=.03,seed=1,a=0):
    """Cỏ cong theo gió."""
    r=R(seed);V=[];F=[]
    for x,y,z in pts:
        q=h*r.uniform(.65,1.25);b=bend*q*r.uniform(.8,1.3);dx,dy=b*math.cos(a+r.uniform(-.3,.3)),b*math.sin(a+r.uniform(-.3,.3));k=len(V);V+=[(x-w,y,z),(x+w,y,z),(x+w*.8+dx*.3,y+dy*.3,z+q*.55),(x-w*.8+dx*.3,y+dy*.3,z+q*.55),(x+dx,y+dy,z+q*.9)];F+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4)]
    return obj('co',mesh('co',V,F,m))
def field(hf,x0,x1,y0,y1,n,seed=1):
    r=R(seed);P=[(r.uniform(x0,x1),r.uniform(y0,y1)) for _ in range(n)];return [(x,y,float(hf(np.array(x),np.array(y)))) for x,y in P]
def starry(top='#101a30',low='#3a4a66',st=.5,n=700,seed=3,lo=2,x=170,y=150):
    flat(top,st);r=R(seed);m=emis('sao','#fff3d4',5)
    for _ in range(n): q=r.uniform(.05,.22)**1;obj('s',lathe('s',sphere(q,6),m,6),(r.uniform(-x,x),y,r.uniform(lo,120)))
def blossom(x,y,z,h,R_,c,seed,dens=2200): return tree(x,y,z,h,R_,c,6,.1,seed,'#4a3026',dens)
def ground(a='#8f8a55',b='#6a6a3c',amp=1.2,y1=140,sc=9,name='dat',near=9):
    hf=lambda x,y:amp*(fbm(x/sc,y/sc,5)-.5)*np.clip((y-near)/10+.1,.1,2.4);grid(name,-90,90,-7,y1,300,300,hf,stone(name,a,b,.25,1,.5,.12));return hf
Hh=lambda hf,x,y:float(hf(np.array(x*1.),np.array(y*1.)))

# ---------- Mở đầu thời kỳ ----------
def warring():
    hf=ground('#a89a5c','#7d7a44',1.6,220,14);M=mat('nuix','#6f8f8a',1);M2=mat('nuiy','#8aa6a0',1)
    for x,y,r_,h,m,s in((-40,120,44,30,M,2),(36,135,50,36,M,5),(0,190,70,44,M2,8),(-85,170,60,38,M2,3),(90,180,70,46,M2,6)): mountain(x,y,-3,r_,h,m,s)
    rd=mat('duong','#cbb07c',1);P=smoothprof([(-16,.5),(-7,4.6),(2.4,9.3),(9.5,14.5),(10.5,22),(5,32),(2,44),(-1,56),(-3,70)],12);V=[]
    for i,(x,y) in enumerate(P): a,b=P[max(0,i-1)],P[min(len(P)-1,i+1)];dx,dy=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dy);nx,ny=dy/L*1.45,-dx/L*1.45;V+=[(x-nx,y-ny,Hh(hf,x-nx,y-ny)+.1),(x+nx,y+ny,Hh(hf,x+nx,y+ny)+.1)]
    near=lambda p,d=1.75:min((p[0]-a)**2+(p[1]-b)**2 for a,b in P[::2])<d*d
    obj('d',mesh('d',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(P)-1)],rd))
    chariot((2.4,9.3,Hh(hf,2.4,9.3)+.1),rad(-60),1.3)
    for x,y,q in((8.6,26,.95),(4.4,33.5,.9)): chariot((x,y,Hh(hf,x,y)+.1),rad(28),q,'#2f6b5c',False)
    for x,y,L in((-17,48,20),(22,66,24)):
        wall(x,y,0,L,4.2,rot=rad(8 if x<0 else -10));[hall(x+a,y+b,0,5,3,2.2,s=1.1) for a,b in((-5,9),(4,12),(0,18))]
        for k in(-7,7): banner(x+k,y-1.5,4.2,4,RED if x<0 else '#2f6b5c',1.5,.7)
    slips((-2.2,3.1,.16),rad(-14),1.4,24,1.3,7);roll((.9,2.2,.25),rad(50),1.4)
    G=[mat('co%d'%i,c,.9) for i,c in enumerate(('#b8a860','#8f9a50'))]
    for i,g in enumerate(G): blades([p for p in field(hf,-22,24,3,34,16000,i) if not near(p) and not(-6.8<p[0]<-.1 and p[1]<5.1)],.42,g,.6,.018,i)
    for x,y,h in((-8.5,15,4.2),(-10.5,20,5),(11,17,4.6),(13.5,24,5.2)): tree(x,y,Hh(hf,x,y),h,1.7,'#7f8f48',5,.13,int(x*7+99),dens=1100)
    day(17,-62,'#ffcf94',5,.46,.24,'#e6d2ae',230,'#ffe2bc');cam((-.4,-5.2,4.6),(.6,14,2.1),26)
# ---------- Trang từng người ----------
def confucius():
    hf=ground('#a39a62','#7f7c48',.9,110,9);blossom(4.9,13.2,0,5.6,2.5,'#eab7b0',5,3200);blossom(-6.5,17,0,5,2.1,'#f0c6bc',8,2200);blossom(10.5,18,0,5.2,2.3,'#e6aaa6',9,2200)
    B=stone('nen','#c9b894','#9a8a68',.8,.9,.3,.03);box(5.2,4.2,.45,B,(4.3,11.6,.2),bev=.05);box(4.2,3.2,.3,B,(4.3,11.8,.5),bev=.05);box(2.6,2,.06,mat('chieu','#b98a4a',.95),(4.3,11.9,.68),bev=0)
    robe((4.3,12,.72),rad(172),1.35,'#e9dcc0','#7a2a1c','#a39a8c',True,'tu',arm=(.35,.5,1.25),sit=True);table(4.3,10.8,.65,1.6,.6,.42,'#5a3020');slips((4.3,10.8,1.12),0,.5,16,.9,4)
    c=('#3f6b66','#8f5a34','#4a5a7a','#b8863a','#7a3a2c','#5f7a4a');r=R(3)
    for i,(x,y) in enumerate(((1.1,9.6),(2.1,8.3),(3.6,7.7),(5.3,7.8),(6.9,8.5),(7.7,10),(.6,11.4),(8.0,11.8))): robe((x,y,0),math.atan2(-(4.3-x),12-y),1.05,c[i%6],('#e9dcc0','#d8a24a')[i%2],'#2a1c14',i%3==0,'tu',sit=True);box(.9,.8,.05,mat('chieu','#b98a4a',.95),(x,y+.1,.03),bev=0)
    hall(-5.5,27,0,9,4,3,wall='#d9c39a');hall(13,32,0,8,4,3)
    P=mat('canh','#f4d0c8',.8);obj('ch',leaves('ch',[(r.uniform(-3,10),r.uniform(6,16),.05+r.random()*.02 if r.random()<.8 else r.uniform(.4,5)) for _ in range(1300)],.06,P))
    for x,y,r_,h,s in((-25,90,35,20,2),(20,100,42,26,4)): mountain(x,y,-2,r_,h,mat('nuix','#8aa39a',1),s)
    G=mat('co','#8f9a50',.9);blades([p for p in field(hf,-16,18,2,22,15000,2) if not(0<p[0]<8.6 and 7<p[1]<14)],.22,G,.4,.014)
    day(30,-55,'#ffe0b4',4.6,.5,.27,'#ecdcc0',170);cam((.6,-3.6,3.9),(2.3,11,1.9),27)
def laozi():
    S=stone('deo','#a87a4c','#7a5434',.3,1,.8,.3);hf=lambda x,y:np.clip(np.abs(x-1.5-.06*y)-3.4,0,30)**1.25*.9*(.5+fbm(x/5,y/5,6))+.25*fbm(x/3,y/3,5);grid('deo',-34,38,-6,70,320,320,hf,S)
    w=wall(5.0,26,Hh(hf,3,26),13,5.2,'#b08a5a','#86643e')
    hall(5,26.5,Hh(hf,3,26)+7.9,2.6,1.4,1.2,steps=False)
    x,y=3.2,10.2;z=Hh(hf,x,y);ox((x,y,z),rad(118),1.35);robe((x,y+.02,z+1.55),rad(118),1.1,'#e6dcc2','#8f9a8a','#e9e4da',True,'tu',sit=True,arm=(.3,.35,1.0));roll((x+.55,y-.35,z+1.75),rad(30),1,.7)
    x2,y2=6.1,10.6;robe((x2,y2,Hh(hf,x2,y2)),rad(98),1.15,'#3f5f5a','#d8a24a','#1f1712',True,'tu',arm=(.35,.55,1.3))
    for a,b,h in((-5.6,13,4.6),(9.6,15,4.2),(-8.5,20,5.5),(11,21,5)): tree(a,b,Hh(hf,a,b),h,1.5,'#5f7a48',5,.12,int(a*5+70),dens=1000)
    for q,d in((-30,60),(34,66),(0,95),(-60,90),(62,95)): mountain(q,d,0,30,26,mat('nuix','#a88a7a',1),q%7)
    blades([p for p in field(hf,-9,13,3,24,7000,4) if p[2]<2.4],.3,mat('co','#b89a50',.9),.5,.015)
    light('AREA',(-4,0,9),(3,11,1),900,'#ffd09a',6);day(24,-128,'#ffb878',5.6,.47,.34,'#f0c08a',110,'#ffcf9a');cam((.2,-4.4,3.9),(1.4,12,3.0),27)
def ladder(x,y,z,L,a,rot,m):
    os=[tube([(q*.45,0,0),(q*.45,L*math.cos(a),L*math.sin(a))],.07,m) for q in(-1,1)]+[tube([(-.45,t*L*math.cos(a),t*L*math.sin(a)),(.45,t*L*math.cos(a),t*L*math.sin(a))],.045,m) for t in np.linspace(.05,.97,int(L/.5))];return grp((x,y,z),rot,1,os)
def mozi():
    M=stone('th','#b08f60','#866a44',.35,.95,.5,.08);W=mat('go','#7a4f2c',.8);W2=mat('go2','#a8743f',.8)
    box(34,7,8,M,(0,9.4,-4),bev=.05)
    for i in range(26):
        box(.75,.5,.85,M,(-15+i*1.25,12.7,.42),bev=.04)
    hall(10.3,8.8,0,5,3.2,2.5,rot=rad(-4))
    table(3.9,8.2,0,3.6,1.7,.95,'#6a4226');B=(3.9,8.2,1.0)
    for i in range(7): box(.3,.2,.34,M,(2.5+i*.34,8.65,1.2),bev=.01)
    box(2.5,.2,.1,M,(3.5,8.65,1.05),bev=0)
    ladder(4.3,7.65,1.02,1.15,rad(52),rad(8),mat('thangn','#d8a24a',.6)).scale=(.35,1,1);tube([(5.0,8.0,1.0),(5.25,8.3,1.9)],.03,W2);tube([(5.0,8.35,1.75),(5.6,8.2,1.95)],.03,W2)
    robe((2.6,9.6,0),rad(195),1.3,'#3a3a34','#5f4a34','#2a2018',True,'tu',arm=(.35,.55,1.25));robe((5.6,9.7,0),rad(160),1.2,'#8f3424','#d8a24a','#1f1712',False,'tu',arm=(-.35,.5,1.25))
    for x,c in((.4,'#6f6a4a'),(7.2,'#5a6a5a')): robe((x,10.4,0),rad(180),1.1,c,None,'#2a2018',False,'tu')
    # nỏ lớn giữ thành
    os=[box(.3,2.6,.25,W,(0,0,.9)),box(1.2,.3,.9,W,(0,-.8,.45)),box(1.2,.3,.9,W,(0,.5,.45)),tube([(-1.5,.75,1.05),(-.8,1.15,1.05),(0,1.25,1.05),(.8,1.15,1.05),(1.5,.75,1.05)],.07,W2),tube([(-1.5,.75,1.05),(0,-.7,1.08),(1.5,.75,1.05)],.015,mat('day2','#e6d6b0',.9))];grp((-4.9,10.2,0),0,1.15,os)
    for x in(-9,0,8.4,13.5): banner(x,12.3,0,4.4,'#2f5f56',1.2,.75)
    hf=lambda x,y:-15+1.5*(fbm(x/20,y/20,5)-.5);grid('dong',-160,160,14,260,220,220,hf,stone('dong','#a89c5c','#7f7c44',.06,1,.4,.3))
    r=R(8);T=[mat('leu%d'%i,c,.95) for i,c in enumerate(('#e3d3ac','#b8442c'))]
    for _ in range(150): a,b=r.gauss(-4,34),r.gauss(78,15);obj('l',lathe('l',[(.01,2.2),(1.7,0)],T[r.random()<.2],4,smooth=False),(a,b,-15),(0,0,r.random()*3))
    for k in range(5): a=-34+k*15;b=52+r.uniform(-3,3);os=[box(3,3,9+k%2,W,(0,0,4.5),bev=.1)]+[box(3.2,.1,.15,W2,(0,-1.55,z),bev=0) for z in range(1,9)];grp((a,b,-15),rad(r.uniform(-10,10)),1,os)
    for k in range(26): tube([(-38+k*3,49,-15),(-38+k*3,49,-9+r.random()*2)],.08,W)
    for x,y,r_,h,s in((-70,210,70,34,2),(50,230,90,44,4)): mountain(x,y,-16,r_,h,mat('nuix','#8a9a94',1),s)
    day(20,-70,'#ffcc90',5,.5,.24,'#e3cfaa',200,low=-16);cam((.2,-1.6,5.2),(1.6,12.5,.35),25)
def mencius():
    """Ngưu Sơn: ngọn núi bị đốn trụi, chồi non vẫn mọc."""
    S=stone('nui','#a5804f','#7c5c36',.35,1,.7,.2);hf=lambda x,y:7.5*np.exp(-(((x-5.5)/11)**2+((y-27)/11)**2))*(.8+.45*fbm(x/4,y/4,5))+.3*fbm(x/3,y/3,5);grid('nui',-50,60,-6,90,320,320,hf,S)
    W=mat('goc','#8a6038',.9);W3=mat('mat','#d9b47c',.8);r=R(2);G=mat('choi','#7fae3e',.7)
    for _ in range(85):
        x,y=r.uniform(-8,18),r.uniform(7,32);z=Hh(hf,x,y);q=r.uniform(.14,.32);obj('g',lathe('g',[(q*1.5,-.2),(q*1.05,.1),(q,.45)],W,18),(x,y,z));obj('g',lathe('g',[(.01,.455),(q,.45)],W3,18),(x,y,z))
        if r.random()<.55: obj('c',leaves('c',[(x+q*1.2+r.gauss(0,.07),y-.15+r.gauss(0,.05),z+.15+r.random()*.35) for _ in range(16)],.09,G))
    for k in range(5): a=k*.9-1.8;tube([(1.2+k*.03,6.1,Hh(hf,1.2,6.1)),(1.2+.1*a,6.1,.8),(1.2+.35*a,6.05,1.0+.12*(2-abs(a)))],.022,G)
    obj('c',leaves('c',[(1.2+r.gauss(0,.33),6.05+r.gauss(0,.1),1.05+r.gauss(0,.17)) for _ in range(70)],.13,G));obj('g',lathe('g',[(.7,-.2),(.46,.1),(.42,.55),(.01,.57)],W,28),(1.9,6.5,0))
    robe((4.1,8.2,Hh(hf,4.1,8.2)),rad(140),1.35,'#4f6f8a','#efe2c4','#8d8378',True,'tu',arm=(.4,.5,1.15));robe((5.5,8.9,Hh(hf,5.5,8.9)),rad(165),1.15,'#b8863a','#7a2a1c','#1f1712',False,'tu')
    for x,y,a in((8.5,14,100),(10.2,16,60),(-3.5,16,-80),(6.3,19,120)): o=ox((x,y,Hh(hf,x,y)),rad(a),.72,'#b8a58a')
    for x,y in((-1.5,20),(9.5,24)):
        robe((x,y,Hh(hf,x,y)),rad(40),1,'#6f4a34',None,'#1f1712',False,'tu',arm=(.4,.3,1.7));z=Hh(hf,x,y)
    wall(-20,62,0,26,4.5);[hall(-20+a,70+b,0,6,3.5,2.6) for a,b in((-7,0),(2,4),(8,0))]
    for x,y,r_,h,s in((-45,120,45,24,2),(40,130,60,30,4)): mountain(x,y,-2,r_,h,mat('nuix','#9fb0a0',1),s)
    day(34,-50,'#ffe4b8',4.8,.52,.27,'#eadfc4',180);cam((-.2,-3.4,3.7),(1.5,12,2.3),27)
def huishi():
    """Năm xe sách trên đường."""
    hf=ground('#9f9560','#7a7646',1.1,160,12);rd=mat('duong','#cdb482',1);V=[];P=[(-5+.0*y+13*(y/40.),y) for y in np.linspace(2,60,60)]
    for x,y in P: V+=[(x-1.6,y,Hh(hf,x-1.6,y)+.1),(x+1.6,y,Hh(hf,x+1.6,y)+.1)]
    a=math.atan2(-13,40);W=mat('goxe','#5a3420',.8);r=R(6)
    obj('d',mesh('d',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(P)-1)],rd))
    for k in range(5):
        y=8.2+k*5.2;x=-5+13*y/40+2.6;x=3.1+k*1.9;z=Hh(hf,x,y)+.1;rot=rad(-62)
        os=[wheel(q*.8,0,.65,.65,W,16) for q in(-1,1)]+[box(1.5,2.5,.1,W,(0,0,.85)),box(.06,2.5,.4,W,(-.72,0,1.05)),box(.06,2.5,.4,W,(.72,0,1.05)),tube([(-.45,1.2,.85),(-.45,3.2,1.0)],.045,W),tube([(.45,1.2,.85),(.45,3.2,1.0)],.045,W)]
        for lv in range(4):
            for c in range(6-lv): os.append(roll(((c-(5-lv)/2)*.235,r.uniform(-.1,.1)-.55,1.02+lv*.2),0,1.12,1.0));os.append(roll(((c-(5-lv)/2)*.235,r.uniform(-.1,.1)+.58,1.02+lv*.2),0,1.12,1.0))
        os.append(ox((0,2.9,0),0,.9,'#6a5a4c'));grp((x,y,z),rot,1.18,os)
    robe((.7,7.1,0),rad(165),1.35,'#2f5f6a','#e6c27a','#3a2a20',True,'cao',arm=(.4,.45,1.35));robe((2.1,6.3,0),rad(200),1.15,'#a8502c',None,'#1f1712',False,'tu')
    for x,y,h in((-7,17,5),(-10,24,5.5),(14,14,4.6)): tree(x,y,Hh(hf,x,y),h,1.9,'#c99a3a',5,.13,int(x*3+60),dens=1400)
    wall(2,64,0,34,5);banner(-8,62,5,5,RED,1.8,.8);banner(12,62,5,5,RED,1.8,.8)
    for x,y,r_,h,s in((-50,120,50,26,2),(40,140,60,34,4)): mountain(x,y,-2,r_,h,mat('nuix','#93a59c',1),s)
    blades([p for p in field(hf,-14,16,2,26,13000,4) if abs(p[0]+5-13*p[1]/40)>1.9 and not(1<p[0]<5 and p[1]<12)],.28,mat('co','#b0a258',.9),.5,.015)
    day(26,-58,'#ffd8a2',4.8,.5,.26,'#ecdab6',190);cam((-.4,-4.2,4.5),(1.7,11,1.7),27)
def zhuangzi():
    """Trên cầu sông Hào, bàn chuyện cá."""
    w=water('song','#2a6a6a',.05,.7,.14);box(120,60,.1,w,(0,26,-.05),bev=0);S=stone('bo','#7f8a52','#5a6638',.3,1,.5,.1)
    hf=lambda x,y:-1.4+np.clip(np.abs(x-1-1.2*np.sin(y/8))-4.6,0,6)*.55+1.1*fbm(x/5,y/5,5)*np.clip(np.abs(x-1)-4,0,1);grid('bo',-50,55,-6,70,300,300,hf,S)
    G=mat('gocau','#8a5a34',.85);P=[(-5.2+i*.34,12.2,1.0+1.25*math.sin(math.pi*i/37)) for i in range(38)]
    for x,y,z in P: box(.3,2.2,.1,G,(x,y,z),(0,-math.atan(1.25*math.pi/12.6*math.cos(math.pi*(x+5.2)/12.6)),0),.01)
    for q in(-1,1):
        tube([(x,y+q*1.0,z+.95) for x,y,z in P],.055,mat('son',RED,.6))
        for x,y,z in P[::4]: tube([(x,y+q*1.0,z),(x,y+q*1.0,z+.95)],.045,mat('son',RED,.6))
    for x in(-2.4,1.1,4.6): [tube([(x,12.2+q*.9,-1),(x,12.2+q*.9,1.0+1.25*math.sin(math.pi*(x+5.2)/12.6))],.1,G) for q in(-1,1)]
    robe((2.1,12.0,2.28),rad(190),1.35,'#e4d8bc','#8a9a7a','#3a2a20',True,'toc',arm=(.45,.75,1.0));robe((3.9,12.0,2.1),rad(150),1.3,'#2f5f6a','#e6c27a','#3a2a20',True,'cao',arm=(.35,.5,1.45))
    F=mat('ca','#e8703a',.4);F2=mat('ca2','#f0e6d2',.4);r=R(4)
    for k in range(26):
        a=r.random()*6.3;x,y=r.gauss(2.1,1.7),r.gauss(7.1,1.3);m=F if k%4 else F2;s=r.uniform(.8,1.35);os=[obj('c',lathe('c',sphere(.13,12),m,16),(0,0,0),(0,0,0),(.75,2.1,.5)),obj('d',mesh('d',[(0,-.2,0),(-.14,-.5,.01),(0,-.4,0),(.14,-.5,.01)],[(0,1,2),(0,2,3)],m))];grp((x,y,.045),a,s,os)
    def willow(x,y,h,sd):
        r=R(sd);t=mat('th','#5a4028',.95);z=Hh(hf,x,y);tube([(x,y,z-.2),(x+.15,y,z+h*.4),(x,y,z+h*.7)],.16,t);L=[]
        for i in range(70):
            a=r.random()*6.3;q=r.uniform(.5,1)*h*.42;cx,cy=x+q*math.cos(a),y+q*math.sin(a);tp=z+h*(.95-.25*(q/h)**2*4);ln=r.uniform(.35,.62)*h
            tube([(x,y,z+h*.68),((x+cx)/2,(y+cy)/2,tp+.1),(cx,cy,tp-.25)],.02,t)
            for k in range(34): u=k/33;L.append((cx+.1*math.sin(u*4+i),cy+r.gauss(0,.03),tp-.2-u*ln))
        obj('l',leaves('l',L,.12,mat('li','#9ab04c',.7)))
    willow(-5.6,10,6,3);willow(8.8,13.5,6.5,5);willow(-8,19,6.5,9)
    blades([p for p in field(hf,-14,16,2,26,11000,4) if p[2]>.05],.4,mat('co','#8fa04c',.9),.35,.016)
    for x,y,r_,h,s in((-22,70,26,18,2),(16,80,30,24,4),(45,90,34,22,6),(-50,90,34,24,7)): mountain(x,y,-2,r_,h,mat('nuix','#7fa39a',1),s)
    day(28,-48,'#ffe0b0',4.4,.5,.27,'#d9e0cc',90,'#fff4e0');cam((-.2,-2.8,4.9),(1.7,11,1.55),27)
def xunzi():
    """Học giả dưới cổng thành nước Tề, chiều tối."""
    box(90,60,.2,stone('san','#a08a68','#7a6850',.5,.85,.3,.03),(0,24,-.1),bev=0);hall(4.3,15.5,0,11,5.4,3.5,wall='#8a5a3a');wall(-13,26,0,22,6,'#8f7350','#6a5238');wall(20,30,0,20,6,'#8f7350','#6a5238',gate=False,tower=False)
    lm=emis('denl','#ffbe6a',6)
    for x in(-.2,2.4,6.1,8.8): obj('dl',lathe('dl',smoothprof([(.01,-.3),(.24,-.15),(.26,.1),(.01,.3)],6),lm,18),(x,12.6,3.2));light('POINT',(x,12.2,3.1),(0,0,0),110,'#ffae5a',.3)
    robe((4.3,13.4,.5),rad(178),1.4,'#3a3a5a','#e0c184','#b8b0a2',True,'tu',arm=(.55,.45,1.35))
    c=('#3f6b66','#8f5a34','#d9c9a4','#b8863a','#7a3a2c','#5f7a4a');r=R(9)
    for i,(x,y) in enumerate(((.2,10.4),(1.6,8.9),(3.2,8.2),(5.3,8.3),(7.1,9.0),(8.3,10.6),(2.5,10),(6.0,10.1),(-2.6,9.6),(10.6,9.5))): robe((x,y,0),math.atan2(-(4.3-x),13.4-y)+r.uniform(-.3,.3),1.12,c[i%6],('#efe2c4','#2f2620')[i%2],('#1f1712','#8d8378')[i%4==3],i%2==0,('tu','cao')[i%5==2],sit=i not in(0,8,9),arm=(.4,.5,1.3) if i in(0,9) else None)
    ding(-1.9,12.3,0,1.35);lamp(-1.9,12.3,1.35,120,s=.16);ding(10.6,12.6,0,1.35)
    for x,y in((1.9,7.2),(4.6,6.9)): slips((x,y,.02),rad(r.uniform(-30,30)),.7,14,1.0,4)
    hall(-7,40,0,10,5,4);starry('#2a3a5c','#3a4a66',.55,260,lo=14);light('AREA',(-8,2,12),(2,13,1),900,'#9fb2e6',8);light('AREA',(4,5,6),(4,12,1),260,'#ffcf9a',5);haze('#56648a',130,('haze1','denl','sao','lua'));cam((-.3,-4.0,4.2),(1.9,12,2.35),27)
def hanfei():
    """Ngục nước Tần: một cửa sổ trăng, thẻ tre và bình thuốc."""
    S=stone('da','#6a6660','#3e3b38',.5,.9,.7,.07);box(18,16,.3,stone('nen','#5a5650','#38352f',.6,.85,.4,.04),(3,9,-.15),bev=0);box(18,.5,8,S,(3,15,4),bev=0);box(.5,16,8,S,(9.6,9,4),bev=0);box(.5,16,8,S,(-5.5,9,4),bev=0)
    for z in range(7):
        for i in range(10): box(1.72,.16,.98,S,(-4.6+i*1.75+(z%2)*.8,14.72,.55+z*1.06),(0,0,0),.05)
    lt=emis('trang','#cfe0ff',5);box(2.6,.1,1.7,lt,(4.8,14.6,5.1),bev=0);W=mat('songc','#1f1a17',.7)
    for i in range(6): box(.13,.2,1.8,W,(3.65+i*.46,14.5,5.1),bev=.02)
    box(3.0,.3,.2,S,(4.8,14.5,4.12));box(3.0,.3,.2,S,(4.8,14.5,6.08))
    robe((4.9,10.4,.25),rad(162),1.55,'#d9cdb2','#a89a80','#1f1712',True,'tu',sit=True,arm=(.32,.55,.95));box(3.4,2.2,.22,mat('rom','#a8874a',1),(4.9,10.5,.1),bev=.05)
    r=R(1);blades([(r.uniform(2.4,7.4),r.uniform(8.9,11.8),.15) for _ in range(1600)],.3,mat('rm','#c9a452',1),1.4,.012,2)
    table(4.7,8.9,0,2.5,.8,.62,'#4a2c1c');slips((4.55,8.9,.68),0,.72,18,.85,4);roll((6.3,8.5,.1),rad(60),1);roll((6.7,8.9,.1),rad(20),1);roll((6.45,8.75,.28),rad(40),1);roll((2.7,8.3,.1),rad(-50),1)
    jar(2.3,9.9,0,.75,'#2f5f52');lamp(3.2,8.75,.68,70,s=.07)
    for i in range(9): box(.16,.16,7.6,W,(-4.9+i*.62,11.9,3.8),bev=.03)
    box(5.4,.2,.24,W,(-2.5,11.9,2.1));box(5.4,.2,.24,W,(-2.5,11.9,4.8));robe((-2.2,13.3,0),rad(140),1.45,'#5a1f18','#c9973e','#1f1712',True,'cao');light('POINT',(-3.4,13.5,3.6),(0,0,0),150,'#ff9a4a',.3)
    light('SPOT',(4.8,14.3,8.2),(4.9,10,0),2200,'#bcd0ff',.35,spot_size=rad(40),spot_blend=.6);light('AREA',(4.8,13.9,5.2),(4.9,10,1),420,'#b8ccff',1.8);light('AREA',(-1,0,7),(4,10,1),240,'#8ea4d8',5);flat('#1c2434',.35);cam((.6,-.6,3.3),(2.5,11,2.25),25)

# ---------- Tư tưởng ----------
def idea_confucius():
    hf=lambda x,y:3.1*np.exp(-(((x-7)/5.2)**2+((y-20)/5)**2))+.5*fbm(x/7,y/7,4);grid('doi',-60,70,-6,100,300,300,hf,stone('doi','#7a8a4a','#56663a',.3,1,.5,.1))
    G=[mat('co%d'%i,c,.8) for i,c in enumerate(('#c9c46a','#9fae52','#7f9a48'))]
    for i,g in enumerate(G): blades([p for p in field(hf,-22,26,2,40,30000,i) if math.hypot(p[0]-7,(p[1]-20))>2.2 and math.hypot(p[0]+6.4,p[1]-13)>1.7],.95,g,1.05,.022,i+1,math.pi)
    W=mat('gov','#6a4226',.85);hz=Hh(hf,-6.4,13)
    for a in(-1,1): [tube([(-6.4+a*1.1,13+b*1.1,hz-.2),(-6.4+a*.8,13+b*.8,hz+5)],.09,W) for b in(-1,1)]
    box(2.3,2.3,.15,W,(-6.4,13,hz+4.3));obj('mai',roof(3.4,3.4,1.2,mat('ngoi','#3a4448',.8),.1,.25),(-6.4,13,hz+6.3));[tube([(-6.4+a*.85,13+b*.85,hz+4.3),(-6.4+a*.85,13+b*.85,hz+6.4)],.06,W) for a in(-1,1) for b in(-1,1)];[box(2.2,.07,.07,W,(-6.4,12+a*2,hz+5.1)) for a in(0,1)]
    box(1.5,.25,1.3,W,(-4.2,10.6,hz+1.0));[tube([(-4.2+a*.6,10.6,hz-.1),(-4.2+a*.6,10.6,hz+1)],.07,W) for a in(-1,1)]
    top=Hh(hf,7,20);B=stone('nen','#c9b894','#9a8a68',.8,.9,.3,.03);box(4,4,.4,B,(7,20,top+.1),bev=.05);robe((7,20,top+.3),rad(178),1.75,'#7a2a1c','#e6c27a','#8d8378',True,'tu',arm=(.3,.35,1.15))
    r=R(3);cs=('#e6d8b8','#b8653a','#3f6b66','#8a7a4a')
    for i,(x,y) in enumerate(((-1.4,13),(-.3,15),(1.3,13.8),(2.6,16),(-2.7,16.5),(3.3,13.2))): robe((x,y,Hh(hf,x,y)),math.atan2(-(7-x),20-y),1.1,cs[i%4],None,'#1f1712',i%2==0,'tu')
    st=emis('bd','#fff6da',60);obj('bd',lathe('bd',sphere(.7,16),st,20),(24,120,54))
    sm=emis('sao','#dfe8ff',2.2)
    for k in range(1,11):
        q=4.2*k;a0=r.random()*6.3
        for j in range(2+k%3): a=a0+j*6.283/(2+k%3);tube([(24+q*math.cos(a+t),121,54+q*math.sin(a+t)) for t in np.linspace(0,.75,20)],.07+.01*k,sm)
    starry('#27406a','#4a5a7a',.62,240,5,16);light('AREA',(10,4,16),(4,16,1),2600,'#bcd0ff',8);light('AREA',(-9,0,8),(0,14,1),1100,'#ffd09a',6);haze('#5a769a',120,('haze1','sao','bd'));cam((.2,-4.6,4.2),(1.1,15,4.9),25)
def idea_laozi():
    box(60,60,.3,stone('san','#c2a878','#9d845a',.5,.9,.3,.03),(0,24,-.15),bev=0);W=mat('goxe','#5a2c1a',.6)
    wheel(-5.1,9.5,1.95,1.9,W,30,rad(80));light('SPOT',(-5.1,13.5,2.1),(-5.0,5,1.2),500,'#ffe2ae',.2,spot_size=rad(50))
    box(1.8,1.8,.7,stone('be','#8f8068','#6a5d48',.9,.9,.3,.03),(0,8.6,.35),bev=.05)
    obj('bi',lathe('bi',smoothprof([(.01,0),(.34,.02),(.82,.65),(.92,1.15),(.6,1.62),(.42,1.8),(.55,1.98),(.5,1.97),(.36,1.8),(.5,1.55),(.01,1.5)],8),stone('gom','#b8683c','#8f4826',1.3,.6,.3,.02),80,lambda t,z:1+.006*math.sin(z*60)),(0,8.6,.7))
    V=stone('vach','#e0cfa8','#bfa97c',.5,.95,.3,.04);P=mat('cot',RED,.6);x,y=5.9,13
    for a,b,c,d,e_ in((-2.9,0,1.5,4,2),(2.9,0,1.5,4,2),(0,0,4.6,.9,3.55),(0,0,0,0,0)):
        if c: box(c,.3,d,V,(x+a,y,e_),bev=.02)
    box(.3,5,4,V,(x-3.6,y+2.5,2),bev=0);box(.3,5,4,V,(x+3.6,y+2.5,2),bev=0);[box(1.1,.3,4,V,(x+a,y+5,2),bev=0) for a in(-3.1,3.1)];box(5.2,.3,1.1,V,(x,y+5,.5),bev=0);box(5.2,.3,.8,V,(x,y+5,3.6),bev=0)
    for a in(-2.1,2.1): box(.22,.4,3.2,P,(x+a,y,1.6))
    box(4.5,.4,.22,P,(x,y,3.15));obj('mai',roof(9.6,8,2.4,mat('ngoi','#3a4448',.7)),(x,y+2.4,4.0));box(7.4,5.4,.06,mat('sg','#a8763f',.6),(x,y+2.5,.03),bev=0)
    table(x-.5,y+2.2,0,1.5,.9,.5,'#6a3a22');jar(x-.5,y+2.2,.55,.55,'#3f6b5c');light('AREA',(x,y+2.5,3.8),(x,y+2.5,0),260,'#ffe8bc',3)
    hf=lambda a,b:-.4+1.4*fbm(a/9,b/9,5);grid('dat',-60,70,20,140,160,160,hf,stone('dat','#93a060','#6f8048',.1,1,.4,.2))
    for a,b,r_,h,s in((2,70,20,16,2),(14,85,26,24,4),(-26,90,34,22,6),(38,90,30,20,7)): mountain(a,b,-1,r_,h,mat('nuix','#7fa39a',1),s)
    for a,b in((7.9,24),(4.3,27),(-5,25),(-9,22)): tree(a,b,0,4.5,1.7,'#8fa24c',5,.13,int(a*4+70),dens=1100)
    robe((2.3,10.8,0),rad(150),1.25,'#e6dcc2','#8f9a8a','#e9e4da',True,'tu',arm=(-.2,.55,1.25))
    day(27,-60,'#ffddaa',4.8,.5,.28,'#e6dfc8',110);cam((-.1,-4.4,3.9),(.3,11,2.3),26)
def idea_mozi():
    hf=lambda x,y:np.where(np.abs(x-.3*np.sin(y/6))<2.2,-1.3,0)+.3*fbm(x/5,y/5,5)+np.clip((y-34)/18,0,3)*1.2*fbm(x/12,y/12,4);grid('dat',-60,60,-6,120,420,300,hf,stone('dat','#9fa05a','#7a8048',.25,1,.4,.1));box(12,140,.1,water('song','#2f7a86',.05,.6,.15),(0,50,-.55),bev=0)
    for s,c,c2,rf in((-1,'#c08a5c','#966440','#8f3424'),(1,'#a9a884','#7f8064','#2f5f56')):
        M=stone('th'+c,c,c2,.4,.95,.5,.06)
        for a,b,L,r_ in((6.9,11,7.4,0),(6.9,19.5,7.4,0),(10.6,15.2,8.5,90),(3.3,13,2.8,90),(3.3,18,3.2,90)):
            x=s*a;h=2.1;box(L,.7,h,M,(x,b,h/2-.1),(0,0,rad(r_)),.04)
            for i in range(int(L/.7)): u=-L/2+.35+i*.7;box(.36,.72,.34,M,(x+u*math.cos(rad(r_)),b+u*math.sin(rad(r_)),h+.05),(0,0,rad(r_)),.03)
        r=R(4+s)
        for a,b in((5.1,13.6),(7.2,13.3),(9.1,13.9),(5.4,16.3),(7.7,16.6),(9.3,17.4)): house(s*a,b,0,1.5,1.3,1.1,'#ead7ad',rf,r.uniform(-.15,.15));light('POINT',(s*a,b-.95,.6),(0,0,0),22,'#ffb45a',.1)
        hall(s*7,18.2,0,2.6,1.3,1.2,steps=False,tile=rf);banner(s*8.9,11,2,3,rf,.9,.7*s)
    G=mat('gocau','#8a5a34',.85);N_=24
    for i in range(N_): x=-3.3+6.6*i/(N_-1);box(.25,1.9,.1,G,(x,15.4,.35+.6*math.sin(math.pi*i/(N_-1))),bev=.01)
    for q in(-1,1): tube([(-3.3+6.6*t,15.4+q*.92,1.0+.6*math.sin(math.pi*t)) for t in np.linspace(0,1,20)],.05,mat('son',RED,.6))
    zb=lambda x:.4+.6*math.sin(math.pi*(x+3.3)/6.6)
    for x,a,c,c2 in((-2.2,-90,'#c98a4a','#8f3424'),(-.9,-90,'#8f3424','#efe2c4'),(.7,90,'#3f6b66','#efe2c4'),(1.9,90,'#8a9a6a','#2f5f56')):
        robe((x,15.1,zb(x)),rad(a),.95,c,c2,'#1f1712',x>0,'tu',arm=(.25,.5,1.15));jar(x+(.55 if a<0 else -.55),15.1-.2,zb(x)+1.0,.34,'#d8a24a')
    robe((-.1,9.2,0),rad(175),1.35,'#3a3a34','#5f4a34','#2a2018',True,'tu',arm=(.55,.3,1.3)) if False else None
    W=mat('go','#6a4226',.8);ladder(-7.6,8.3,0,4.2,rad(48),rad(6),W);tube([(-9.3,8.8,.1),(-5.9,8.5,.15)],.1,W);wheel(-5.2,8.6,.5,.5,W,10,rad(50))
    for x,y in((-3.9,9.6),(3.9,9.4),(4.7,24),(-4.6,23)): tree(x,y,0,2.8,1.0,'#8fa24c',5,.09,int(x*9+80),dens=900)
    for x,y,r_,h,s in((-26,90,34,18,2),(22,95,40,24,4)): mountain(x,y,-1,r_,h,mat('nuix','#8aa39a',1),s)
    day(21,-52,'#ffcf98',4.6,.5,.25,'#ead6b2',150);cam((0,-5.4,8.6),(0,14,1.2),27)
def idea_mencius():
    hf=ground('#98a058','#737f42',.5,90,8);S=stone('gieng','#a39c8c','#6f695c',.9,.9,.5,.04);X,Y=1.0,10.5
    for k in range(4):
        for i in range(12): a=(i+.5*(k%2))/12*6.283;box(.62,.34,.3,S,(X+1.25*math.cos(a),Y+1.25*math.sin(a),.16+k*.3),(0,0,a+math.pi/2),.05)
    obj('n',lathe('n',[(.01,.15),(1.1,.15)],mat('nc','#0f2a30',.05),40),(X,Y,0))
    W=mat('go','#6a4226',.85);[tube([(X+q*1.5,Y+.5,0),(X+q*1.3,Y+.5,3.0)],.08,W) for q in(-1,1)];tube([(X-1.6,Y+.5,2.8),(X+1.6,Y+.5,2.8)],.08,W);tube([(X+.5,Y+.45,2.8),(X+.5,Y+.45,.9)],.015,mat('dt','#d9c49a',.9));obj('g',lathe('g',[(.01,0),(.16,0),(.2,.3),(.18,.3),(.01,.05)],W,18),(X+.5,Y+.45,.62))
    c=robe((X-1.02,Y-.35,1.18),rad(-72),.62,'#d8432c','#f0d68a','#1f1712',False,'tu',arm=(.28,.62,1.3));c.rotation_euler=(rad(-30),0,rad(-72))
    m=robe((X+4.0,Y-.5,0),rad(82),1.3,'#4f6f8a','#efe2c4','#3a2a20',True,'tu',arm=(-.05,.85,1.35));m.rotation_euler=(rad(-16),0,rad(82));B=mat('gio','#b98a4a',.9);obj('gi',lathe('gi',[(.01,0),(.28,.02),(.34,.3),(.3,.3),(.01,.06)],B,24),(X+4.9,Y-1.3,.25),(rad(70),rad(20),0));r=R(4);[obj('q',lathe('q',sphere(.1,10),mat('qua','#e0862f',.5),14),(X+3.6+r.uniform(0,1.5),Y-1.9+r.uniform(-.3,.5),.1)) for _ in range(9)]
    robe((X+6.6,Y+3.2,0),rad(110),1.15,'#a8743f',None,'#1f1712',False,'tu',arm=(.2,.6,1.5))
    G=mat('mam','#8fc04a',.6);sx,sy=-3.3,6.2;tube([(sx,sy,0),(sx+.03,sy,.28),(sx-.02,sy,.55)],.035,G)
    def leaf(x,y,z,a,L,t): obj('la',lathe('la',sphere(.5,14),G,18),(x+L*.5*math.cos(a)*math.cos(t),y,z+L*.5*math.sin(t)),(0,-t if math.cos(a)>0 else t,0),(L,L*.5,.05))
    leaf(sx,sy,.55,0,.62,.5);leaf(sx,sy,.55,math.pi,.56,.55);obj('dat2',lathe('dat2',smoothprof([(.01,.14),(.4,.1),(.75,-.05)],6),stone('dt','#7a5636','#5a3e26',2,1,.5,.05),30),(sx,sy,0))
    for x,y,h in((-5.5,15,4.6),(8.9,16,5),(-9.5,20,5)): tree(x,y,0,h,1.9,'#7f9a48',5,.13,int(x*6+80),dens=1500)
    house(-3.9,21,0,4,3,2.2,'#dcc79c','#6a5a48');house(5.5,24,0,4.4,3,2.3,'#dcc79c','#6a5a48')
    blades([p for p in field(hf,-13,14,2,22,16000,3) if math.hypot(p[0]-X,p[1]-Y)>1.7 and math.hypot(p[0]-sx,p[1]-sy)>.9],.2,mat('co','#9fae52',.9),.4,.014)
    for x,y,r_,h,s in((-30,80,34,18,2),(24,85,40,24,4)): mountain(x,y,-1,r_,h,mat('nuix','#8aa898',1),s)
    day(33,-58,'#ffe2b2',4.8,.52,.27,'#e6e0c4',130);cam((-.2,-3.2,3.3),(.4,10,1.35),27)
def idea_huishi():
    X,Y=0,16;G=stone('dia','#8fa05c','#66783e',.5,1,.5,.08);E=stone('dat','#8a623c','#5a3e26',.7,1,.7,.12)
    hf=lambda x,y:np.where(np.hypot(x-X,(y-Y))<8.3,.35*fbm(x/2.4,y/2.4,5)+.9*np.clip(fbm(x/3+4,y/3,5)-.55,0,1)*3*(np.hypot(x-X,y-Y)>3.2),-.2);n=120;V=[];F=[]
    for j in range(40):
        for i in range(n): q=8.3*j/39;a=i/n*6.2832;x,y=X+q*math.cos(a),Y+q*math.sin(a);V.append((x,y,float(hf(np.array(x),np.array(y)))))
    for j in range(39):
        for i in range(n): F.append((j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n))
    obj('d',mesh('d',V,F,G,True));obj('de',lathe('de',smoothprof([(8.3,.2),(8.2,-.5),(6.6,-1.7),(3.6,-3.1),(.01,-4.2)],6),E,100,lambda t,z:1+.05*math.sin(7*t+z*2)+.04*math.sin(13*t-z)),(X,Y,0))
    w=water('song','#3f8fa8',.05,1,.1);P=[(-7.4+i*.5,14.2+1.4*math.sin(i*.42)) for i in range(31)];V=[]
    for x,y in P: z=Hh(hf,x,y)+.12;V+=[(x,y-.28,z),(x,y+.28,z)]
    obj('s',mesh('s',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(30)],w))
    for (x,y),c in zip(((-5.6,19.5),(5.9,12.6),(0,16),(-4.9,12.4),(4.8,20.2),(.3,21.6)),(RED,'#2f6b5c','#d8a24a','#4f6f8a','#8a5a8a','#c9763a')):
        z=Hh(hf,x,y);banner(x,y,z,3.6 if(x or 0) else 4.2,c,.95,.8);[house(x+a,y+b,z-.1,.9,.8,.7,'#ead7ad',c) for a,b in((-.9,-.5),(.9,.3),(-.3,.9))]
        robe((x+.45,y-1.0,Hh(hf,x+.45,y-1)),rad(180),.75,c,'#efe2c4','#1f1712',True,'tu',arm=(.35,.3,1.55))
        ring(x,y,z+.14,1.75,.03,emis('v'+c,'#ffe2a0',2.2),0,60)
    r=R(4)
    for _ in range(36):
        a,q=r.random()*6.3,r.uniform(2.6,7.7);x,y=X+q*math.cos(a),Y+q*math.sin(a)
        if min(math.hypot(x-u,y-v) for u,v in((-5.6,19.5),(5.9,12.6),(0,16),(-4.9,12.4),(4.8,20.2),(.3,21.6)))>1.9: tree(x,y,Hh(hf,x,y),1.2,.42,'#6f8a44',3,.06,_,dens=260)
    starry('#16213f','#3a4a66',.6,900,7,-70);obj('tr',lathe('tr',sphere(4.2,24),emis('trang','#ffe9bd',1.5),40),(-34,110,40));obj('mt',lathe('mt',sphere(3,24),emis('mtr','#ff9a52',3),40),(42,110,18))
    light('AREA',(-10,0,16),(0,15,0),9000,'#ffdca6',7);light('AREA',(12,22,9),(0,15,0),4200,'#8fb0f0',7);light('AREA',(0,6,-9),(0,15,-2),2200,'#6f86c8',7);cam((0,-3.4,9.4),(0,15.5,.85),25)
def idea_zhuangzi():
    hf=ground('#4f6f5a','#35503f',.6,80,8);r=R(2);X,Y=-2.9,9.6
    T=mat('go','#5a3422',.7);box(3.9,1.7,.42,T,(X,Y,.45),bev=.05);[box(.18,.18,.3,T,(X+a*1.7,Y+b*.65,.15)) for a in(-1,1) for b in(-1,1)];box(3.7,1.5,.08,mat('chieu','#c9a860',.9),(X,Y,.7),bev=.02)
    e=robe((X+1.15,Y-.05,1.03),0,1.45,'#e9dcc0','#6f9a90','#2a1c14',True,'tu',arm=(.06,.3,1.02));e.rotation_euler=(rad(90),0,rad(-90));obj('goi',lathe('goi',sphere(.3,14),mat('gv',RED,.9),20),(X-1.45,Y,.88),(0,0,0),(.7,1.6,.55))
    def fly(loc,s,rot,c,c2,fl=.5,glow=0):
        g=emis('cg'+c+str(s),c,glow) if glow else mat('cg'+c,c,.5);k=mat('cb'+c2,c2,.6);os=[]
        up=[(0,.1),(.35,.75),(.85,1.15),(1.3,1.1),(1.42,.75),(1.2,.3),(.6,.02),(0,-.02)];dn=[(0,0),(.6,0),(1.0,-.22),(1.08,-.6),(.85,-.98),(.6,-.8),(.48,-1.15),(.28,-.75),(0,-.15)]
        for q in(-1,1):
            for P,m,sc,dy in((up,k,1,0),(up,g,.84,-.012),(dn,k,1,.004),(dn,g,.82,-.014)):
                cx=sum(a for a,_ in P)/len(P);cy=sum(b for _,b in P)/len(P);V=[((cx+(a-cx)*sc)*math.cos(fl)*q,-(cx+(a-cx)*sc)*math.sin(fl)+dy,cy+(b-cy)*sc) for a,b in P];os.append(obj('w',mesh('w',V,[tuple(range(len(P)))],m)))
            for a,b,z in((1.0,.78,.12),(.72,-.45,.1)): os.append(obj('m',lathe('m',[(.01,0),(z,0)],k,20),(q*a*math.cos(fl),-a*math.sin(fl)-.03,b),(rad(90),0,-q*fl)))
            os.append(tube([(0,0,.3),(q*.12,-.05,.6),(q*.3,-.05,.82)],.012,k))
        os.append(obj('t',lathe('t',sphere(.5,16),k,16),(0,0,-.05),(0,0,0),(.13,.13,.9)));o=grp(loc,0,s,os);o.rotation_euler=rot;return o
    fly((3.3,10.5,4.1),1.75,(rad(-14),rad(-16),rad(14)),'#f0a040','#2a1a2a',.42,1.15);light('POINT',(3.2,9.2,4),(0,0,0),320,'#ffc070',.8)
    M=emis('mong','#ffdca0',2.2);r=R(7)
    for k in range(190): t=r.random();a=t*5.5;x=X+1.1*(1-t)-1.4*(1-t)+t*5.2+.5*math.sin(a*1.6);z=1.5+2.6*t+.5*math.sin(a*2)+r.gauss(0,.22);obj('b',lathe('b',sphere(r.uniform(.012,.04),6),M,8),(x,Y+.4*math.sin(a)+r.gauss(0,.2),z))
    for l,s,c in(((-1.2,10.4,3.0),.3,'#8fc0d8'),((.4,11.5,4.9),.36,'#e87a5a'),((6.6,12,2.4),.4,'#8fc0d8'),((1.1,9.2,2.3),.24,'#f0d68a'),((-5.6,12,4.4),.34,'#f0a040'),((5.9,9,1.4),.22,'#e87a5a')): fly(l,s,(rad(r.uniform(-30,10)),rad(r.uniform(-35,35)),rad(r.uniform(-40,40))),c,'#2a1a2a',r.uniform(.2,.9),.7)
    tree(-7.6,12.2,0,7.2,2.9,'#4f8a78',7,.15,5,dens=2600);tree(9.5,16,0,6.5,2.6,'#3f7a70',6,.15,8,dens=1800)
    fl=[mat('h%d'%i,c,.7) for i,c in enumerate(('#e8a0a8','#f0d68a','#c8a0e0'))]
    for i,m in enumerate(fl): P=field(hf,-11,12,4,18,420,i+20);obj('h',leaves('h',[(x,y,z+.3+.15*r.random()) for x,y,z in P if not(-5.2<x<-.7 and 8.4<y<10.8)],.09,m))
    blades([p for p in field(hf,-14,15,2,24,20000,5) if not(-5.1<p[0]<-.8 and 8.6<p[1]<10.6)],.36,mat('co','#5f9a78',.9),.5,.015)
    obj('tr',lathe('tr',sphere(7.5,30),emis('trang','#fdeec6',1.25),50),(25,100,35));starry('#1e3a52','#3a4a66',.75,420,7,4,120,110)
    for x,y,r_,h,s in((-26,80,34,18,2),(20,85,40,20,4)): mountain(x,y,-1,r_,h,mat('nuix','#3f6a78',1),s)
    light('AREA',(8,2,14),(0,10,1),1500,'#a8d0f0',7);light('AREA',(-6,3,6),(X,Y,1),330,'#ffd8a4',3);haze('#3f6a80',110,('haze1','trang','sao','mong'));cam((-.1,-3.8,3.3),(.35,10.5,2.75),26)
def idea_xunzi():
    box(60,40,.2,stone('san','#b0946a','#8a7250',.5,.95,.4,.04),(0,18,-.1),bev=0);W=mat('go','#b8824a',.75);W2=mat('go2','#7a4a28',.8);P=mat('cot',RED,.6)
    for x in(-8.5,-3,3,8.5): obj('c',lathe('c',[(.24,0),(.22,9)],P,24),(x,15,0))
    box(20,.4,.5,P,(0,15,5.6));VA=stone('vach','#c9a878','#a98658',.5,.95,.3,.04);box(44,.3,10,VA,(0,18,5),bev=0);E=emis('cuas','#ffe6b4',2.6)
    for x in(-5.8,0,5.8):
        box(3.2,.1,2.3,E,(x,17.8,3.5),bev=0);[box(.07,.1,2.3,W2,(x-1.6+i*.4,17.7,3.5),bev=0) for i in range(9)];[box(3.3,.1,.07,W2,(x,17.7,2.35+i*.46),bev=0) for i in range(6)]
    for i in range(7): tube([(-2.2+i*.72,17.5,2.0),(-2.2+i*.72,17.5,1.0+.12*(i%3))],.05,W2)
    # gỗ cong, lò hấp, khuôn nẹp
    for k,(x,y,z) in enumerate(((-6.9,11.6,.15),(-6.6,11.1,.15),(-6.3,11.9,.4),(-7.3,11.0,.4))): tube([(x-1.3,y,z),(x-.6,y+.35*(1 if k%2 else -1),z+.55),(x+.2,y-.2,z+.15),(x+.9,y+.3,z+.6),(x+1.5,y,z+.1)],.13,W2)
    ding(-4.0,9.3,0,1.35);F=emis('lua','#ff8a30',9);r=R(3);[obj('l',lathe('l',smoothprof([(.01,0),(.1,.12),(.01,.5)],5),F,10),(-4.0+r.gauss(0,.22),9.2+r.gauss(0,.15),.05),(0,0,0),r.uniform(.7,1.4)) for _ in range(12)];light('POINT',(-4,8.7,.5),(0,0,0),150,'#ff8a3a',.25);[tube([(-4.5+i*.2,9.3+(-1)**i*.35,.07),(-3.6+i*.05,9.1,.1)],.06,W2) for i in range(5)]
    tube([(-4.9,9.3,1.5),(-4.2,9.3,2.15),(-3.4,9.3,1.95),(-2.9,9.3,1.4)],.1,W)
    table(-.4,9.0,0,3.6,1.1,.9,'#6a3f24')
    for x in(-1.6,-.4,.8): box(.18,.9,.55,W2,(x,9.0,1.2));box(.5,.16,.16,mat('sat','#4a5250',.4,.8),(x,9.0,1.5))
    tube([(-2.5,9.0,1.35),(-1.6,9.0,1.16),(-.4,9.0,1.12),(.8,9.0,1.12),(1.9,9.0,1.12)],.1,W)
    for i in range(9): box(3.4-.0*i,.2,.14,W,(5.9,12.0+(i%3)*.26,.1+(i//3)*.16),bev=.01)
    for i in range(5): tube([(7.5+i*.35,14.6,0),(7.5+i*.35,14.9,4.6)],.07,W)
    robe((-.6,10.4,0),rad(182),1.35,'#3a3a5a','#e0c184','#b8b0a2',True,'tu',arm=(.4,.5,1.05));robe((1.1,10.3,0),rad(170),1.18,'#8f5a34',None,'#1f1712',False,'tu',arm=(-.1,.6,1.1))
    # thầy trò bên phải
    box(4.2,3.2,.06,mat('chieu','#b98a4a',.95),(5.9,8.7,.03),bev=0);table(5.9,8.5,0,1.7,.7,.45,'#5a3020');slips((5.9,8.5,.52),0,.52,16,.9,4)
    robe((5.9,9.7,.05),rad(178),1.25,'#e9dcc0','#7a2a1c','#a39a8c',True,'tu',sit=True,arm=(.3,.55,.95));robe((4.5,7.9,.05),rad(-58),.95,'#3f6b66','#d8a24a','#1f1712',False,'tu',sit=True);robe((7.3,7.9,.05),rad(58),.95,'#b8653a','#efe2c4','#1f1712',False,'tu',sit=True)
    obj('pb',leaves('pb',[(r.uniform(-3,3),r.uniform(6.6,9.5),.02) for _ in range(240)],.06,W))
    light('AREA',(-7,3,9),(0,10,1),1500,'#ffe0b0',5);light('AREA',(6,5,8),(6,9,1),420,'#ffe6c4',4);day(30,-60,'#ffd8a4',3.6,.5,.25,'#ead8b4',150);cam((.1,-3.6,3.9),(.3,11,1.9),27)
def idea_hanfei():
    F=mat('san','#2a2624',.18);box(50,70,.3,F,(0,26,-.15),bev=0);P=mat('cot','#7a1d14',.35);G=mat('vang','#e0a93c',.25,1);S=stone('bac','#4a4642','#302d2a',.6,.6,.3,.03)
    for y in(9,14,19,24):
        for q in(-1,1): obj('c',lathe('c',[(.55,0),(.5,11)],P,36),(q*8.2,y,0));obj('c',lathe('c',[(.75,0),(.75,.3),(.56,.45)],S,36),(q*8.2,y,0))
    for i in range(7): box(7.6-.55*i,6.2-.6*i,.34,S,(0,21.5+.15*i,.17+i*.34),bev=.03)
    z=2.4;box(2.2,1.3,.9,mat('ngai','#1f1712',.3),(0,22.6,z+.45),bev=.04);box(2.6,.25,3.4,mat('ngai','#1f1712',.3),(0,23.3,z+1.7),bev=.05);[box(2.7,.28,.1,G,(0,23.28,z+a)) for a in(1.3,3.35)];robe((0,22.4,z+.72),rad(180),1.65,'#14110f','#c9973e','#1f1712',True,'cao',sit=True,arm=(.62,.35,1.2))
    box(13,.3,11,mat('man','#5a1610',.95),(0,27,5.5),bev=0);ring(0,26.7,7.2,2.4,.14,G,math.pi/2);ring(0,26.7,7.2,1.7,.07,G,math.pi/2)
    # hai cái cán: vàng để thưởng, rìu để phạt
    def handle(x,y,m,red):
        box(1.7,1.7,.9,S,(x,y,.45),bev=.05);tube([(x,y,.8),(x*.93,y-.2,4.6)],.2,mat('cango','#8a3a20',.4));tx,ty,tz=x*.93,y-.2,4.7
        if red:
            V=[(0,0,.5),(.35,0,.55),(1.25,0,1.0),(1.45,0,.1),(1.25,0,-.75),(.35,0,-.35),(0,0,-.3)];V=V+[(a,.14,c) for a,_,c in V];n=7;sx=1 if x<0 else -1;obj('riu',mesh('riu',[(sx*a*1.35,b-.07,c*1.35) for a,b,c in V],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],m),(tx,ty,tz));obj('k',lathe('k',sphere(.24,14),m,20),(tx,ty,tz+.6))
        else:
            obj('k',lathe('k',sphere(.72,20),m,30),(tx,ty,tz+.5));r=R(1);[obj('xu',lathe('xu',[(.01,.04),(.16,.04),(.16,0),(.01,0)],G,18),(x+r.gauss(0,.45),y-1.1+r.gauss(0,.25),.03+r.random()*.3),(r.uniform(-.4,.4),r.uniform(-.4,.4),0)) for _ in range(90)]
    handle(-4.3,15.6,G,False);handle(4.3,15.6,mat('thep','#c2c8cc',.22,1),True)
    c=('#3f5f5a','#5a4a6a','#6a3a24','#3f4f6a')
    for j in range(5):
        for i,x in enumerate((-4.6,-3.1,-1.7,1.7,3.1,4.6)):
            e=robe((x,5.9+j*1.75,0),0,1.05,c[(i+j)%4],'#d8c49a' if (i+j)%3==0 else None,'#1f1712',False,'cao',sit=True);e.rotation_euler=(rad(-24),0,0)
    box(2.2,18,.04,mat('tham','#8f2a1c',.95),(0,11.5,.02),bev=0)
    for x,y in((-6.3,12),(6.3,12),(-6.3,20.5),(6.3,20.5)): ding(x,y,0,1.0);lamp(x,y,1.05,220,'#ff9a48',.2)
    light('SPOT',(0,15,11),(0,22.5,3.5),2600,'#ffd89a',.6,spot_size=rad(34),spot_blend=.7);light('SPOT',(-4.1,11,10),(-4,17,3),1100,'#ffd070',.4,spot_size=rad(26),spot_blend=.6);light('SPOT',(4.1,11,10),(4,17,3),1100,'#cfe0ff',.4,spot_size=rad(26),spot_blend=.6);light('AREA',(0,-2,9),(0,10,0),1500,'#a8b6d0',6);light('AREA',(0,12,10.5),(0,20,1),1400,'#ffc890',6);flat('#2a2630',.6);cam((0,-3.4,5.2),(0,16,3.3),27)
if __name__=='__main__':
    for a in sys.argv[4:]:
        reset();t=time.time();globals()[a.replace('-','_')]();render(f'{HERE}/out/{a}.png',int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),{'hanfei':.75,'idea-hanfei':.9,'idea-huishi':.5,'idea-confucius':.35,'xunzi':.35}.get(a,0),bounces=8);print('DONE',a,round(time.time()-t),flush=True)
