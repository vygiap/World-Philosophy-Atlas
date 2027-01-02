"""Cảnh Hán tới Đường. python handuong.py RỘNG CAO SỐ_MẪU tên ... (cảnh tư tưởng mang tên idea_…)"""
from kinhdien import *
from kinhdien import day
NG='#2f6f63'
def chu(t,loc,size,m,rot=(rad(90),0,0),ex=.01,doc=True):
    """Chữ Hán; doc: viết dọc."""
    cu=bpy.data.curves.new('c','FONT');cu.font=bpy.data.fonts.load('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',check_existing=True);cu.body='\n'.join(t) if doc else t;cu.size=size;cu.extrude=ex;cu.space_line=.92;cu.align_x='CENTER';cu.align_y='CENTER';cu.materials.append(m);return obj('chu',cu,loc,rot)
def nguoihan(loc,rot=0,s=1,c='#e9dcc0',c2=RED,hair='#1f1712',beard=True,hat='tu',arm=None,sit=False,skin='#d9a67c'): return robe(loc,rot,s,c,c2,hair,beard,hat,arm,sit,skin)
def nu(loc,rot=0,s=1,c='#b3402a',c2='#e0a63a',sit=False,arm=None,hair='#17110f'):
    """Phụ nữ: áo dài, búi tóc cao, trâm."""
    e=robe(loc,rot,s,c,c2,hair,False,None,arm,sit,'#e6bd9a');z=-.42 if sit else 0;Z=1.72+z;h=mat('tocnu'+hair,hair,.7);G=mat('vangn','#e0a63a',.25,1)
    for o in(obj('b',lathe('b',sphere(.10,14,1.0),h,20),(0,-.05,Z+.17)),obj('b',lathe('b',sphere(.13,14,.8),h,20),(0,-.07,Z+.05)),tube([(-.17,-.05,Z+.20),(.17,-.05,Z+.20)],.009,G),obj('g',lathe('g',sphere(.025,8),G,10),(.18,-.05,Z+.20))): o.parent=e
    return e
def su_t(loc,rot=0,s=1,sit=False,i=0,arm=None):
    """Nhà sư Trung Hoa: áo xám nâu, đầu trọc."""
    c=('#8a7a5c','#a8643a','#6f6a5a','#b5803a')[i%4];e=robe(loc,rot,s,c,'#5a3a26','#d9a67c',False,None,arm,sit,'#d9a67c');z=-.42 if sit else 0;o=obj('tr',lathe('tr',sphere(.118,16,1.18),mat('datroc','#d9a67c',.5),24),(0,-.005,1.745+z));o.parent=e;return e
def lacda(loc,rot=0,s=1,c='#b98a55',hang=True,ng=None):
    """Lạc đà hai bướu, đầu về +y."""
    M=mat('ld'+c,c,.85);D=mat('ldd','#6f4a2a',.95);S=lambda q,l,sc,r=(0,0,0),m=M:obj('o',lathe('o',sphere(q,18),m,26),l,r,sc);os=[S(.52,(0,0,1.75),(.82,1.75,.9)),S(.26,(0,.38,2.2),(.8,.9,1.25),m=D),S(.26,(0,-.38,2.2),(.8,.9,1.25),m=D),S(.17,(0,1.62,2.55),(.8,1.6,.85),(rad(-12),0,0)),S(.1,(0,1.85,2.46),(.95,1.1,.85)),tube([(0,.75,1.8),(0,1.12,1.55),(0,1.38,1.85),(0,1.48,2.45)],.17,M),tube([(0,-.9,1.85),(0,-1.02,1.3)],.035,D)]
    for q in(-1,1):
        os+=[S(.04,(q*.11,1.42,2.72),(1,.6,1.5))]
        for y in(-.6,.55): os+=[tube([(q*.27,y,1.5),(q*.27,y+.04,.85),(q*.27,y,.05)],.085,M),S(.1,(q*.27,y+.03,.05),(1,1.3,.5))]
    if hang:
        V=mat('thamld','#a8321f',.9);os+=[obj('p',lathe('p',sphere(.55,18),V,30),(0,0,1.8),(0,0,0),(.86,.62,.95))]
        for q in(-1,1): os+=[obj('b',lathe('b',sphere(.3,14),mat('bao%d'%(q>0),('#d8c49a','#3f6b66')[q>0],.95),20),(q*.55,0,1.65),(0,0,0),(.7,1.5,1)),tube([(q*.62,-.35,1.95),(q*.78,-.1,1.65),(q*.62,.1,1.35)],.02,D)]
    if ng: os.append(nguoihan((0,0,1.55),0,.95,ng,'#3a2a20',hat=None,sit=True))
    return grp(loc,rot,s,os)
def thaplau(x,y,z,tang=5,s=1,c=RED,rot=0):
    """Tháp gỗ nhiều tầng."""
    P=mat('cot'+c,c,.55);T=mat('ngoi#3a4448','#3a4448',.7);W=mat('vachtrang','#e6d8b8',.9);G=mat('vangn','#e0a63a',.25,1);K=mat('toi','#2a1710',1);os=[box(5.6,5.6,.6,stone('nen','#b9a98c','#8f8068',.8,.9,.3,.03),(0,0,.3))];z0=.6
    for i in range(tang):
        w=4.0*(1-.13*i);h=1.9*(1-.06*i);os+=[box(w,w,h,W,(0,0,z0+h/2)),box(w*.24,.1,h*.7,K,(0,-w/2-.02,z0+h*.36),bev=0)]+[box(.16,.16,h,P,(q*w*u,-w/2-.04,z0+h/2)) for q in(-1,1) for u in(.49,.2)]+[obj('m',roof(w+1.9,w+1.9,.95,T,.5,.32,25),(0,0,z0+h))];z0+=h+.62
    os.append(tube([(0,0,z0),(0,0,z0+1.9)],.06,G));os+=[ring(0,0,z0+.5+.3*i,.3-.05*i,.035,G,0) for i in range(4)];return grp((x,y,z),rot,s,os)
def sutu(loc,rot=0,s=1,M=None):
    """Sư tử vàng ngồi chồm, đầu về +y."""
    M=M or mat('vangst','#e8a92e',.18,1);S=lambda q,l,sc=(1,1,1),r=(0,0,0),m=M:obj('o',lathe('o',sphere(q,20),m,30),l,r,sc);r=R(4);os=[S(.55,(0,-.1,.85),(.85,1.1,1.15),(rad(-28),0,0)),S(.48,(0,-.5,.45),(1.15,1.05,.9)),S(.42,(0,.5,1.65),(1,.95,1)),S(.22,(0,.88,1.52),(1.1,.9,.8)),S(.09,(0,1.06,1.6),(1.3,.8,.8))]
    for i in range(46): a=i*2.4;t=i/46;q=.5;th=.5+2.0*t;os.append(S(.13,(q*math.sin(th)*math.cos(a),.32+q*.6*math.sin(th)*math.sin(a)*.7-.08,1.68+q*math.cos(th)),(1,1,1)))
    for q in(-1,1): os+=[tube([(q*.3,.25,1.05),(q*.32,.5,.5),(q*.32,.52,.08)],.14,M),S(.17,(q*.32,.64,.09),(1,1.35,.6)),S(.18,(q*.46,-.15,.12),(1,1.7,.65)),S(.06,(q*.17,.86,1.76),m=mat('matst','#2a1208',.2)),S(.1,(q*.34,.5,2.02))]
    os.append(tube([(0,-.95,.4),(0,-1.25,.8),(.1,-1.15,1.4),(.15,-1.0,1.75)],.09,M));os.append(S(.17,(.15,-.98,1.85),(.9,.9,1.3)));return grp(loc,rot,s,os)
def truc(pts,seed=1,h=7):
    """Khóm trúc."""
    r=R(seed);M=[mat('truc%d'%i,c,.45) for i,c in enumerate(('#6f8f3a','#87a04a','#587a34'))];L=mat('latruc','#6f9a3a',.6,0);N=mat('dot','#4a6a2a',.6);P=[]
    for x,y,z in pts:
        q=h*r.uniform(.75,1.15);b=r.uniform(-.5,.5);m=r.choice(M);w=r.uniform(.05,.085);pp=[(x+b*t*t,y,z+q*t) for t in np.linspace(0,1,9)];tube(pp,w,m);[obj('d',lathe('d',[(w*1.05,-.02),(w*1.3,0),(w*1.05,.02)],N,12),p) for p in pp[1:-1]]
        for k in range(70): t=r.uniform(.45,1.02);P.append((x+b*t*t+r.gauss(0,.45),y+r.gauss(0,.4),z+q*t+r.gauss(0,.2)))
    obj('l',leaves('l',P,.2,L))
def cat(a='#d9a860',b='#b8844a',amp=3.2,near=12,y1=160,sc=16):
    """Cồn cát có sống sắc."""
    def hf(x,y): u=fbm(x/sc,y/(sc*.8),4);return amp*(1-np.abs(2*u-1))**1.6*np.clip((y-near)/12,.03,2.4)
    grid('cat',-100,100,-7,y1,340,340,hf,stone('cat',a,b,.15,1,.35,.05));return hf

# ---------- Mở đầu thời kỳ ----------
def silkroad():
    """Đoàn lạc đà ra khỏi cồn cát, trước mặt là vách hang Đôn Hoàng và dãy lầu chín tầng."""
    hf=cat(near=16);M=stone('vachdh','#c09a68','#94703f',.3,1,.9,.14);hv=lambda x,y:np.clip((y-30-.18*x)/1.4,0,1)*np.clip((x+3)/3,0,1)*(8+.05*x)+1.0*(fbm(x/4,y/2,5)-.5)*np.clip((y-27)/3,0,1)-.4;grid('vach',-4,60,22,60,380,260,hv,M)
    T=mat('ngoi#3a4448','#3a4448',.7);P=mat('cot'+RED,RED,.55);W=mat('vachtrang','#e6d8b8',.9);X=11.5;Y=30.5
    for i in range(6): w=7.0-.75*i;z=i*1.75;box(w,2,1.6,W,(X,Y,z+.8),bev=0);[box(.16,.2,1.6,P,(X+q*w/2*.96+0,Y-1.05,z+.8)) for q in(-1,-.5,0,.5,1)];obj('m',roof(w+1.8,4.2,.75,T,.55,.35,25),(X,Y-.2,z+1.5))
    K=mat('toi','#2a1710',1);r=R(3)
    for i in range(22): x=(3.5+1.35*(i%11)) if i%11<4 else (11+1.35*(i%11));z=1.0+2.7*(i//11)+r.uniform(-.2,.2);y=30.2+.18*x+.2;box(.75,.5,1.15,K,(x,y-.25,z+.5),(0,0,rad(10)),.1);box(1.1,.25,.14,W,(x,y-.6,z-.1),(0,0,rad(10)))
    road=lambda t:(-9.5+13.5*t,20.5-9.5*t+1.8*math.sin(t*4))
    for i in range(6):
        t=.02+i*.185;x,y=road(t);u,v=road(t+.03);a=math.atan2(-(u-x),v-y);lacda((x,y,Hh(hf,x,y)),a,1.0+.05*i,('#b98a55','#a87848','#c99a64')[i%3],ng=('#3f6b66' if i==5 else '#a8321f' if i==2 else None))
    nguoihan((5.2,9.6,Hh(hf,5.2,9.6)),rad(-120),1.3,'#3a5a7a','#d8a24a',hat='toc',arm=(.3,.5,1.2));su_t((6.9,11.3,Hh(hf,6.9,11.3)),rad(-100),1.3,i=1);su_t((8.0,12.0,Hh(hf,8.0,12.0)),rad(-95),1.25,i=3);nguoihan((-1.2,12.4,Hh(hf,-1.2,12.4)),rad(-130),1.25,'#a8643a','#3a2a20',hat=None)
    song(7,24,16,23,-.0,'#3f8f9a');[tree(x,y,0,h,1.9,'#9aa040',5,.14,int(x*3+y),dens=1500) for x,y,h in((6.2,25,4.6),(17,24.4,5.5),(-13,22,5.5),(14.5,15.0,5.5))]
    G=mat('say2','#a89a4a',.9);blades([(r.uniform(6,13),r.uniform(14.6,16.2),0) for _ in range(260)],.9,G,.3,.02,3);xa_nui('#c0a890');day(16,-62,'#ffc884',5.4,.48,.27,'#f0d2a0',249,'#ffd8a4');cam((-.3,-4.4,4.5),(1.0,14,3.3),26)
# ---------- Trang từng người ----------
def dongzhongshu():
    """Trước Hán Vũ Đế: dâng lời đối sách, trời ngoài điện đổi sắc."""
    F=stone('san','#8f7a66','#6b5848',.5,.45,.3,.03);box(40,30,.3,F,(3,14,-.15),bev=0);P=mat('cot'+RED,RED,.5);G=mat('vangn','#e0a63a',.25,1);B=stone('nen','#b9a98c','#8f8068',.8,.9,.3,.03)
    for x in(-5.5,-.5,8.5,13.5):
        for y in(10.5,19): obj('c',lathe('c',smoothprof([(.5,0),(.5,.3),(.3,.5),(.29,6.6)],5),P,28),(x,y,0))
    box(22,.5,.8,P,(4,10.5,6.6));box(22,.5,.8,P,(4,19,6.6));box(22,.54,.14,G,(4,10.48,6.35),bev=0);[box(.6,9,.5,P,(x,14.7,6.7)) for x in(-5.5,-.5,8.5,13.5)]
    for i in range(3): box(5.4-.8*i,4-.6*i,.35,B,(4,16.6+.2*i,.17+.35*i),bev=.04)
    box(2.6,1.3,.5,mat('sonden','#1a1210',.3),(4,17.3,1.3));box(3.4,.16,2.6,mat('binh','#7a1f18',.4),(4,18.3,2.3));[ring(4,18.18,2.5,q,.03,G,rad(90)) for q in(.5,.8)];nguoihan((4,17.1,1.5),rad(180),1.55,'#1f1a18',RED,hat='cao',sit=True,arm=(.3,.4,1.0))
    nguoihan((3.0,11.4,0),rad(-8),1.5,'#e9dcc0','#3a5a7a','#8a8378',True,'cao',arm=(.25,.5,1.35));slips((3.3,12.7,.05),rad(8),.9,18,1.2,5)
    for i,(x,q) in enumerate(((-.8,1),(-1.4,1),(-2.0,1),(8.8,-1),(9.4,-1),(10.0,-1))): nguoihan((x,12.6+1.5*(i%3),0),rad(-80*q),1.35,('#7a3a2c','#3f6b66','#4a5a7a')[i%3],'#e0a63a',beard=i%2==0,hat='cao',arm=(.1,.42,1.2))
    for x in(.9,7.2): ding(x,14.4,0,1.0);light('POINT',(x,14.2,1.7),(0,0,0),60,'#ffa850',.3);obj('l',lathe('l',sphere(.3,10,1.2),emis('than','#ff8a2a',3),14),(x,14.4,1.05))
    # trời đổi sắc: mây cuộn và tia chớp ngoài hiên
    box(220,.1,60,mat('troid','#5a6a86',1,Emission_Color=hexc('#6a7ea6'),Emission_Strength=.5),(0,62,12),bev=0);C=mat('mayd','#8a90a4',1);r=R(4);[obj('m',lathe('m',sphere(r.uniform(2.5,5),14,.5),C,20),(r.uniform(-32,34),r.uniform(48,58),r.uniform(7,20))) for _ in range(46)];S=emis('chop','#fff2c0',9);tube([(13,46,20),(11,46,15.5),(12.2,46,14.6),(9.8,46,9.5),(10.9,46,8.8),(9.4,46,4)],.12,S);tube([(11,46,15.5),(8.2,46,12.4),(7.4,46,10)],.07,S);[mountain(x,70,-3,26,11,mat('nuid','#3f4a60',1),s) for x,s in((-24,3),(18,6))]
    light('AREA',(-5,2,10),(3,13,1),1500,'#ffe0b0',7);light('AREA',(4,13.5,5.5),(4,17.2,2),260,'#ffd8a0',1.5);light('AREA',(12,36,16),(4,15,0),2600,'#b8c8f4',9);flat('#5a5a70',.55);cam((-.2,-3.7,4.0),(2.0,13,2.9),27)
def wangchong():
    """Đứng đọc nhờ ở quầy sách chợ Lạc Dương."""
    hf=ground('#b09468','#8f774e',.15,120,9);r=R(5)
    def quay(x,y,a,mai,hang_):
        P=mat('goq','#6a4428',.8);os=[tube([(q*1.5,d,0),(q*1.5,d,2.9 if d<0 else 3.3)],.06,P) for q in(-1,1) for d in(-.8,.8)]+[box(3.2,1.3,.1,P,(0,0,.95)),box(3.0,.06,.9,P,(0,-.6,.5))]
        n=14;V=[(-1.8+3.6*i/n,-1.5+3.0*j,(2.75+.7*j)-.10*math.sin(math.pi*i/n)) for j in(0,1) for i in range(n+1)];M1,M2=mat('mq'+mai,mai,.9),mat('mq2','#eadfc4',.9);os+=[obj('mai',mesh('mai',[V[i],V[i+1],V[n+2+i],V[n+1+i]],[(0,1,2,3)],(M1,M2)[i%2])) for i in range(n)];return grp((x,y,0),a,1.2,os+hang_)
    quay(5.6,12.4,rad(-6),'#3f6b66',[roll((-1.1+.26*i,-.1+.3*(j%2),1.12+.2*j),rad(90),.8) for j in range(2) for i in range(8-j)]+[slips((.95,-.15,1.03),.1,.5,12,.9,4)])
    nguoihan((3.1,10.5,0),rad(-62),1.5,'#a8927a','#5a4a3a',beard=False,hat='toc',arm=(.14,.5,1.2));p=Vector((3.1,10.5,0))+Vector((.88,.47,0))*.95;slips((p.x,p.y,1.78),rad(28),.62,14,.8,4);nguoihan((6.2,14.1,0),rad(175),1.4,'#7a3a2c','#e0a63a','#8a8378',True,'tu',arm=(.3,.35,1.2))
    quay(-3.6,15.5,rad(14),'#a8321f',[chum(0,0,0,0) if False else obj('o',lathe('o',smoothprof([(.01,0),(.2,.02),(.28,.25),(.15,.45),(.19,.5)],5),mat('sanhq','#7f9a86',.4),22),(-1.1+.55*i,0,1.0)) for i in range(5)]);quay(10.8,19,rad(-12),'#c98a3a',[box(.5,.35,.3,mat('vaiq%d'%i,c,.9),(-1.0+.62*i,0,1.15)) for i,c in enumerate(('#a8321f','#3a5a7a','#d8a24a','#5f7a4a'))]);quay(1.2,20.5,rad(4),'#c98a3a',[])
    for i,(x,y,a,c,w) in enumerate(((-1.6,13.5,70,'#4a5a7a',0),(-5.2,12.8,-30,'#b3402a',1),(.3,17.5,150,'#8f5a34',0),(8.3,16.6,-60,'#5f7a4a',0),(-7.6,19,-80,'#e9dcc0',0),(9.3,10.4,70,'#c9803a',1),(4.0,18.6,-20,'#7a3a2c',0))): nu((x,y,0),rad(a),1.3,c) if w else nguoihan((x,y,0),rad(a),1.3,c,'#2f2620',beard=i%2==0,hat=('tu','toc')[i%2])
    ox((-8.4,14.6,0),rad(-70),1.1);hall(-14,31,0,9,4,3.2,rad(14),wall='#d9c39a');hall(15,33,0,10,4,3.2,rad(-12),wall='#d9c39a');wall(2,40,0,46,5.6);banner(-7.2,17.5,0,5,RED);banner(8.4,13.2,0,4.6,'#d8a24a')
    for x,y,h in((-11,22,7),(13,24,7)): tree(x,y,0,h,3,'#8a9a44',6,.16,int(x+50),dens=2000)
    xa_nui('#a8a898');day(28,-52,'#ffdaa6',4.9,.5,.28,'#ecdcb8',211,'#ffe8c8');light('AREA',(0,3,7),(4,11,1.5),260,'#ffe2b8',4);cam((-.2,-3.9,3.5),(1.5,12,2.3),27)
def thuvien(M_=True):
    """Gác sách: giá đầy cuộn thẻ tre, cửa sổ chấn song."""
    F=stone('sango','#8a5a3a','#6b4228',.8,.45,.3,.02);box(40,30,.3,F,(2,14,-.15),bev=0);W=mat('vachk','#d9c49a',.95);P=mat('cot'+RED,RED,.5);box(40,.3,9,W,(2,20,4.5),bev=0)
    K=mat('gokesach','#5a2f1c',.6);r=R(6)
    for x in(-8.2,-3.4,9.2,14):
        for k in range(5): box(4.2,1.0,.1,K,(x,19,.35+1.15*k))
        for q in(-1,0,1): box(.12,1.0,5.3,K,(x+q*2.05,19,2.65))
        for k in range(4):
            for i in range(13):
                if r.random()<.86: [roll((x-1.9+.31*i+.02,18.9,.52+1.15*k+.22*j),0,.95) for j in range(1+(r.random()<.55))]
    for x in(-10.6,3,16.5): obj('c',lathe('c',[(.34,0),(.3,.3),(.28,8)],P,26),(x,17.6,0))
    box(40,.5,.7,P,(2,17.6,7.3));S=emis('cuasogiay','#ffe9c4',1.1);box(4.6,.1,3.4,S,(3,19.8,3.4),bev=0);[box(.1,.2,3.5,K,(.8+.55*i,19.7,3.4)) for i in range(9)];[box(4.8,.22,.1,K,(3,19.68,1.75+.85*i)) for i in range(5)]
def banzhao():
    """Gác sách Đông Quán: bà viết nốt bộ sử, học trò ngồi quanh."""
    thuvien();box(2.8,1.5,.75,mat('banvan','#4a2014',.4),(4.2,11.6,.4));nu((4.4,13.1,0),rad(176),1.6,'#a8321f','#e0a63a',True,arm=(.22,.55,1.0),hair='#3a302c');slips((4.2,11.6,.8),0,.85,22,1.0,5);tube([(4.05,12.2,1.0),(4.15,12.45,1.5)],.022,mat('but','#3a2416',.6));den_(5.35,11.9,.78,1.3,60);obj('ng',lathe('ng',[(.01,.05),(.14,.05),(.17,0)],mat('sonden','#1a1210',.3),20),(3.1,11.9,.79))
    box(7,5,.05,mat('chieu','#b98a4a',.95),(3.6,10.6,.03),bev=0)
    for i,(x,y,c,w) in enumerate(((.9,10.6,'#3f6b66',1),(1.9,8.8,'#d8a24a',1),(6.9,9.2,'#4a5a7a',0),(7.8,11.2,'#8f5a34',0),(4.3,8.1,'#b56a8a',1))): a=math.atan2(-(4.3-x),12-y);(nu if w else nguoihan)((x,y,.05),a,1.35,c,'#e9dcc0',sit=True);slips((x+(4.3-x)*.16,y+(12-y)*.22,.08),a,.42,12,.9,3)
    nguoihan((9.9,13.9,0),rad(75),1.45,'#e9dcc0',RED,'#8a8378',True,'cao',arm=(.15,.5,1.2));[roll((8.6+.3*i,16.4,.15),0,1) for i in range(5)];nu((-1.9,14.6,0),rad(-60),1.45,'#5f7a4a','#e9dcc0',arm=(.1,.5,1.2));[roll((-1.25+.02*i,14.95,1.72+.2*i),rad(20),.8) for i in range(2)]
    light('AREA',(-6,0,9),(3,12,1),1350,'#ffe0b0',7);light('AREA',(3,17,5.5),(4,10,0),420,'#fff0d4',4);light('AREA',(11,4,7),(5,12,1),420,'#dce4f4',5);flat('#6a5a50',.5);cam((-.2,-3.7,3.7),(2.0,12.5,2.35),27)
def wangbi():
    """Dưới bóng trúc, một người rất trẻ ngồi trước quẻ Dịch và chiếc bình rỗng."""
    hf=ground('#7f8a4a','#626f36',.6,120,9,near=9);r=R(8);truc([(r.uniform(-9,-2.0),r.uniform(13,20),0) for _ in range(34)]+[(r.uniform(8.6,15),r.uniform(13,21),0) for _ in range(32)]+[(r.uniform(-3,10),r.uniform(20,26),0) for _ in range(40)],3,7.5)
    B=stone('nen','#b9a98c','#8f8068',.8,.9,.3,.03);box(6.2,4.4,.35,B,(4.2,12.0,.12),bev=.05);box(2.9,1.7,.05,mat('chieu','#b98a4a',.95),(4.2,12.9,.32),bev=0);nguoihan((4.3,13.0,.34),rad(176),1.6,'#eee6d2',NG,'#17110f',False,'tu',arm=(.3,.5,1.15),sit=True)
    table(4.2,11.5,.3,2.3,.8,.45,'#4a2014');slips((3.7,11.5,.8),0,.5,14,.9,4)
    V=mat('thienthanh','#8fb5a0',.15,0,Coat_Weight=.6);obj('b',lathe('b',smoothprof([(.01,0),(.2,.02),(.32,.3),(.26,.55),(.12,.75),(.15,.9),(.12,.88),(.08,.7),(.01,.3)],7),V,40),(5.0,11.5,.79))
    K=mat('sonden','#1a1210',.3);[box(1.1 if j%2 else .48,.14,.05,K,(7.0+(0 if j%2 else q*.31),10.2+.24*j,.36),bev=.01) for j in range(6) for q in((0,) if j%2 else(-1,1))]
    nguoihan((1.3,11.6,.3),rad(-80),1.5,'#7a3a2c','#e0a63a','#2a1c14',True,'cao',arm=(.25,.5,1.2),sit=True);nguoihan((7.6,13.3,.3),rad(95),1.45,'#4a5a7a','#e9dcc0',beard=True,hat='tu',sit=True)
    x,y=10.8,11.0;rocks([(10.6,11.4,.1,1.1),(11.6,11.0,0,.7),(-3.0,11.0,0,.8)],'#9a988c','#6a675c');C=mat('hac','#f4f0e6',.6)
    coday(hf,-15,16,2,26,13000,.24,lambda p:.9<p[0]<7.5 and 9.6<p[1]<14.4);xa_nui('#9ab0a0');light('AREA',(0,2,8),(4,12,1),520,'#fff0cc',5);day(34,-50,'#ffeab8',4.6,.5,.3,'#dfe6cc',207,'#fff0d4');haze('#dfe8d0',520);cam((-.2,-3.6,3.3),(1.9,12,2.35),27)
def xuanzang():
    """Một người, một con ngựa già, sa mạc và tháp canh."""
    hf=cat('#d8a05c','#a8743e',2.9,12,170,17);x,y=4.0,11.0;z=Hh(hf,x,y);su_t((x,y,z),rad(-78),1.6,i=1,arm=(.2,.5,1.2));tube([(x+.85,y+.25,z),(x+.85,y+.25,z+3.0)],.03,mat('gay','#5a3a20',.8));e=[box(.55,.35,1.1,mat('gui','#8a6434',.9),(0,-.38,1.35)),obj('l',lathe('l',smoothprof([(.01,.22),(.4,.1),(.75,-.06)],5),mat('longx','#d8b070',.8),30),(0,-.3,2.25))];grp((x,y,z),rad(-78),1.6,e)
    ngua((.5,11.5,Hh(hf,.5,11.5)),rad(-80),1.35,'#a8492a');e2=grp((.5,11.5,Hh(hf,.5,11.5)),rad(-80),1.35,[obj('b',lathe('b',sphere(.28,12),mat('bao1','#d8c49a',.95),18),(q*.4,-.2,1.15),(0,0,0),(.7,1.2,1)) for q in(-1,1)])
    F=mat('vetchan','#8f5f34',1);[obj('v',lathe('v',[(.01,.02),(.13,.02),(.16,0)],F,12),(X,Y,Hh(hf,X,Y)+.02),(0,0,0),(1.3,.8,1)) for X,Y in((-1.0-.55*i,11.4+.2*(i%2)+.05*i,) for i in range(22))]
    T=stone('thapcanh','#b08450','#85602f',.6,1,.5,.07);tx,ty=-7.0,27;tz=Hh(hf,tx,ty);obj('t',lathe('t',[(2.3,0),(1.6,5.2),(1.75,5.3),(1.75,5.9)],T,4,smooth=False),(tx,ty,tz-.5),(0,0,rad(45)));r=R(3);K=mat('khoin','#cfc0b0',1,Alpha=.2);[obj('k',lathe('k',sphere(.35+1.0*t,10),K,14),(tx+2.6*t*t,ty,tz+5.9+5*t)) for t in np.linspace(0,1,24)]
    for X,Y in((16,44),(-20,52)): obj('t',lathe('t',[(1.9,0),(1.35,4.6),(1.5,5.1)],T,4,smooth=False),(X,Y,Hh(hf,X,Y)-.3),(0,0,.8))
    B=mat('xuong','#eadfc8',.7);X,Y=7.8,8.9;Z=Hh(hf,X,Y);obj('so',lathe('so',sphere(.2,14),B,20),(X,Y,Z+.12),(0,0,0),(.8,1.4,.8));[tube([(X+.9+.22*i,Y-.4,Z),(X+.9+.22*i,Y-.3,Z+.5),(X+.9+.22*i,Y+.2,Z+.55),(X+.9+.22*i,Y+.35,Z)],.035,B) for i in range(6)]
    obj('mt',lathe('mt',sphere(6.5,30),emis('mattroi','#ffcf8a',2.0),44),(38,160,20));xa_nui('#b58a78');day(9,-35,'#ffb266',5.0,.45,.25,'#f4c48c',229,'#ffcf9a');light('AREA',(-2,2,8),(3.5,11,1.5),420,'#ffd8ac',5);cam((-.2,-4.0,3.3),(1.7,12,2.6),27)
def fazang():
    """Trong cung Võ Tắc Thiên: nhà sư chỉ vào con sư tử vàng."""
    F=stone('san','#7a6a5a','#5a4c40',.5,.22,.25,.02);box(40,30,.3,F,(3,14,-.15),bev=0);P=mat('cot'+RED,RED,.45);G=mat('vangn','#e0a63a',.25,1)
    for x in(-6.5,-1.5,9,14): obj('c',lathe('c',smoothprof([(.5,0),(.5,.3),(.3,.5),(.29,7)],5),P,28),(x,17.5,0));obj('v',lathe('v',[(.33,-.2),(.33,.2)],G,28),(x,17.5,5.2))
    box(40,.5,.9,P,(3,17.5,7.2));box(40,.3,9,mat('vachc2','#a83a2a',.9),(3,20.5,4.5),bev=0);r=R(3);[ring(-10+2.6*i,20.3,3.5+1.8*j,.55,.04,G,rad(90)) for i in range(11) for j in range(2)]
    B=stone('nen','#d9cdb4','#b0a284',.8,.5,.3,.02);box(2.6,2.6,.7,B,(4.3,12.6,.35),bev=.06);sutu((4.3,12.5,.7),rad(160),1.35)
    su_t((1.6,10.9,0),rad(-62),1.6,i=1,arm=(.3,.62,1.4));box(1.9,1.0,.03,mat('casa2','#b5401f',.8),(-.0,0,-.5),bev=0)
    for i in range(2): box(3.6-.7*i,3-.5*i,.35,B,(9.3,13.6+.2*i,.17+.35*i),bev=.04)
    box(1.9,1.1,.5,G,(9.4,14.2,.95));box(2.2,.16,2.3,mat('binh','#7a1f18',.4),(9.4,14.85,1.9));nu((9.4,14.1,1.15),rad(125),1.6,'#e0a63a','#a8321f',True,arm=(.3,.45,1.0));[tube([(9.4+q*.1,14.05,3.45),(9.4+q*.45,14.05,3.9)],.03,G) for q in(-2,-1,0,1,2)]
    nu((11.7,13.0,0),rad(100),1.4,'#3f6b66','#e9dcc0');nu((12.5,14.3,0),rad(100),1.4,'#b56a8a','#e9dcc0');tube([(12.0,12.9,1.2),(12.0,12.9,4.6)],.03,P);obj('q',lathe('q',[(.01,0),(.7,0),(.7,.04)],mat('quat','#3f7f6a',.6),30),(12.0,12.9,5.0),(rad(90),0,0),(.8,1,1))
    for i,x in enumerate((-3.2,-4.5,-5.8)): nguoihan((x,13.4+.8*i,0),rad(-85),1.45,('#4a5a7a','#7a3a2c','#5f7a4a')[i],'#e0a63a',beard=i!=1,hat='cao')
    for x in(-.9,7.0): tube([(x,15.8,0),(x,15.8,2.2)],.05,G);den_(x,15.8,2.2,1.6,110)
    light('AREA',(-4,1,9),(4,12,1),1500,'#ffe2b0',6);light('AREA',(11,3,8),(7,13,1),650,'#ffd0a0',5);light('SPOT',(3.0,6,9),(4.3,12.5,1.5),900,'#fff0c8',.35);flat('#6a4a40',.5);cam((-.2,-3.6,3.7),(2.2,12.5,2.5),27)
def huineng():
    """Nhà bếp chùa Hoàng Mai ban đêm: người giã gạo đeo đá vào lưng, trên tường là bài thơ."""
    hf=ground('#6a5a48','#4f4236',.15,110,9);W=mat('vachtrang','#e6d8b8',.9);P=mat('cotn','#5a3422',.7);box(13,.35,5.2,W,(4.5,16.5,2.6),bev=0);[box(.3,.5,5.4,P,(x,16.3,2.7)) for x in(-2,2.3,6.7,11)];obj('mai',roof(16,7,1.8,mat('ngoi#3a4448','#3a4448',.7),.6,.3),(4.5,15.6,5.3))
    I=mat('muc3','#2a1d18',.8);[chu(t,(5.9-.72*i,16.28,2.9),.52,I) for i,t in enumerate(('身是菩提樹','心如明鏡臺','時時勤拂拭','勿使惹塵埃'))]
    # cối giã đạp chân
    X,Y=7.6,11.0;T=mat('gocoi','#7a5232',.85);S=stone('dacoi','#a09888','#756c5e',1.2,.95,.4,.03);obj('c',lathe('c',smoothprof([(.01,.3),(.3,.35),(.42,.7),(.58,.72),(.62,.4),(.5,0)],5),S,36),(X+1.9,Y,0));obj('g',lathe('g',sphere(.36,14,.3),mat('gao','#f2ead8',.9),22),(X+1.9,Y,.6));box(4.2,.26,.2,T,(X,Y,1.25),(0,rad(-8),0),.03);tube([(X+1.9,Y,1.5),(X+1.9,Y,.72)],.13,T);[tube([(X-.3,Y+q*.45,0),(X-.3,Y+q*.45,1.35)],.08,T) for q in(-1,1)];tube([(X-.3,Y-.5,1.22),(X-.3,Y+.5,1.22)],.06,T)
    e=nguoihan((X-2.1,Y,.75),rad(-90),1.5,'#a8865a','#5a3a26','#1f1712',False,'toc',arm=(.25,.4,1.15));obj('d',lathe('d',sphere(.3,14),S,20),(X-2.5,Y-.1,2.1),(0,0,0),(.6,1,1));box(1.0,1.2,.75,S,(X-2.3,Y,.37),bev=.05);tube([(X-2.0,Y-1.0,2.15),(X-.9,Y-1.0,2.15)],.05,T);[tube([(x_,Y-1.0,0),(x_,Y-1.0,2.15)],.05,T) for x_ in(X-2.0,X-.9)]
    su_t((1.6,13.9,0),rad(-35),1.5,i=3,arm=(.25,.5,1.3));den_(1.95,14.7,1.95,1.6,170);su_t((-1.0,14.2,0),rad(-70),1.4,i=2)
    for x,y,s in((3.3,9.3,1.1),(2.5,8.5,.8),(10.9,9.4,1.2)): obj('b',lathe('b',smoothprof([(.01,0),(.38,.03),(.5,.4),(.36,.78),(.16,.92),(.2,1.0),(.01,.95)],6),mat('baogao','#cdb080',.95),26),(x,y,0),(0,0,0),s)
    den_(5.9,15.7,2.0,1.4,150);den_(9.8,12.6,1.0,1.4,110);box(.5,.5,1.0,T,(9.8,12.6,.5));tree(-6.5,15,0,7.5,3.4,'#4a5f3a',6,.16,7,dens=2600);thaplau(-9.5,32,0,5,1.1);hall(15,28,0,9,4,3,rad(-12));truc([(13+R(i).random()*3,15+R(i+9).random()*5,0) for i in range(14)],4,7)
    starry('#1f2a48','#3a4a6a',.5,480,lo=10);obj('tr',lathe('tr',sphere(3.6,26),emis('trang','#fff2d0',2.2),40),(-36,140,54));light('AREA',(-6,0,11),(3,12,1),900,'#90a6dc',8);light('AREA',(4,4,7),(6,13,1.5),420,'#ffc890',4);cam((-.2,-3.7,3.3),(2.0,12.5,2.7),27)

# ---------- Tư tưởng ----------
def dan(x,y,z,rot,s,rung_=False):
    """Đàn sắt trên giá; rung_: dây đang rung."""
    W=mat('godan','#6a3a1c',.35,0,Coat_Weight=.5);K=mat('sonden','#1a1210',.3);D=mat('daydan','#fff0c4',.4);os=[box(4.6,1.3,.26,W,(0,0,1.1),bev=.1),box(.14,1.1,.18,K,(-1.9,0,1.3)),box(.14,1.1,.18,K,(1.9,0,1.3))]+[box(.12,1.0,1.0,K,(q*1.6,0,.5)) for q in(-1,1)]
    for i in range(7):
        yy=-.42+.14*i
        if rung_ and i==3:
            G=emis('dayrung','#ffd060',3);os+=[tube([(t,yy,1.42+a*math.cos(t*math.pi/3.7)) for t in np.linspace(-1.85,1.85,30)],.012,G) for a in(-.16,-.08,0,.08,.16)]
        else: os.append(tube([(-1.85,yy,1.42),(1.85,yy,1.42)],.01,D))
    return grp((x,y,z),rot,s,os)
def idea_dongzhongshu():
    """Gảy dây này, dây kia rung theo: dưới là hai cây đàn và nhà vua, trên là trời nửa yên nửa giông."""
    box(60,40,.3,stone('sand','#8a7a68','#665848',.5,.55,.3,.03),(0,18,-.15),bev=0);B=stone('nen','#b9a98c','#8f8068',.8,.9,.3,.03);dan(-5.7,10.6,0,rad(-12),1.05,True);dan(5.9,10.6,0,rad(12),1.05,True);nguoihan((-5.9,12.3,0),rad(188),1.55,'#e9dcc0','#3a5a7a',sit=False,hat='tu',arm=(.2,.55,1.15))
    G=emis('song1','#ffdf9a',1.2)
    for k in range(7): x=-2.9+.95*k;tube([(x,10.6+.35*math.cos(t),1.7+(.38+.06*k)*math.sin(t)) for t in np.linspace(0,6.28,40)],.016,G)
    for i in range(3): box(4.2-.8*i,3.2-.6*i,.4,B,(0,17+.2*i,.2+.4*i),bev=.04)
    nguoihan((0,17.2,1.2),rad(180),1.9,'#1f1a18',RED,hat='cao',arm=(.45,.3,1.2));K=emis('soi','#ffe6a8',1.4);tube([(0,17.2,4.9),(0,17.6,9.5)],.02,K)
    # trời: trái sáng, phải giông
    C1,C2=mat('maysang','#f2e6d4',1),mat('maytoi','#4a5068',1);r=R(5)
    for i in range(30): x=r.uniform(-17,17);obj('m',lathe('m',sphere(r.uniform(.9,2.0),14,.5),C1 if x<0 else C2,20),(x,24+r.uniform(0,3),8.2+r.uniform(-.8,3.0)+(.9 if abs(x)<4 else 0)))
    obj('mt',lathe('mt',sphere(1.35,26),emis('mattroi','#ffc65a',2.2),40),(-8.5,23.5,8.1));[tube([(-8.5+1.7*math.cos(a),23.4,8.1+1.7*math.sin(a)),(-8.5+2.3*math.cos(a),23.4,8.1+2.3*math.sin(a))],.05,emis('tia','#ffc65a',2)) for a in np.linspace(0,6.28,17)[:-1]]
    S=emis('chop','#fff2c0',8);tube([(8.0,22.8,8.4),(7.2,22.8,6.9),(7.9,22.8,6.5),(6.8,22.8,4.4),(7.4,22.8,4.1),(6.6,22.8,2.4)],.07,S);tube([(11.4,22.8,8.0),(10.8,22.8,6.6),(11.5,22.8,6.2),(10.7,22.8,4.6)],.05,S);R_=mat('mua','#a8b8d8',.3,0,Alpha=.5);[tube([(x,22,z),(x-.1,22,z-.6)],.012,R_) for x,z in((r.uniform(4,15),r.uniform(1,7.4)) for _ in range(120))]
    box(80,.1,30,mat('trois','#6a86a8',1,Emission_Color=hexc('#8aa4c4'),Emission_Strength=.45),(0,34,10),bev=0);L=mat('lua2','#d8b64a',.8);blades([(r.uniform(-15,-4.4),r.uniform(16,22),0) for _ in range(2600)],1.0,L,.35,.03,3);blades([(r.uniform(4.4,15),r.uniform(16,22),0) for _ in range(900)],.55,mat('kho','#7a6a4a',1),1.4,.03,4)
    light('AREA',(-7,1,11),(-3,13,1),1500,'#ffe2b0',7);light('AREA',(9,2,11),(5,14,1),600,'#b0c0ec',7);flat('#6a6a7c',.5);cam((0,-4.6,3.9),(0,13,4.1),26)
def idea_wangchong():
    """Nếu ai chết cũng thành ma thì đường đã chật; băng tan thì lại là nước."""
    hf=ground('#7a6c54','#5c5140',.15,120,9);Q=mat('ma','#cfe0f0',.5,0,Alpha=.15,Emission_Color=hexc('#a8c4e8'),Emission_Strength=.42);r=R(4)
    def ma(x,y,s):
        os=[obj('t',lathe('t',smoothprof([(.5,0),(.42,.3),(.3,.9),(.24,1.35),(.09,1.5),(.01,1.5)],6),Q,26,lambda t,z:1+.12*max(0,1-z/.8)*math.sin(6*t)),(0,0,.2)),obj('d',lathe('d',sphere(.15,12,1.15),Q,18),(0,0,1.88))]+[tube([(q*.2,0,1.5),(q*.32,.25,1.25),(q*.25,.5,1.3)],.06,Q) for q in(-1,1)];grp((x,y,0),rad(r.uniform(150,210)),s,os)
    for j in range(8):
        for i in range(5+j//2): ma(4.3+(i-(4+j//2)/2)*1.12+r.uniform(-.2,.2),11.2+1.55*j+r.uniform(-.3,.3),1.25*r.uniform(.9,1.1))
    hall(-4.6,26,0,8,4,3,rad(8),wall='#b9a67f');hall(13.8,25,0,8,4,3,rad(-10),wall='#b9a67f');wall(4.3,34,0,34,5)
    nguoihan((2.0,8.6,0),rad(-20),1.55,'#a8927a','#5a4a3a','#4a4038',True,'tu',arm=(.3,.6,1.35));den_(3.2,8.3,0,1.8,150)
    # băng và nước
    I=mat('bang','#cfeaf4',.05,0,Transmission_Weight=.75,Alpha=.9);box(1.5,1.3,1.35,I,(-2.9,9.9,.72),(0,0,.3),.14);obj('v',lathe('v',smoothprof([(.01,.05),(1.5,.045),(2.0,.005)],6),mat('nuocv','#5f9ab0',.03),60,lambda t,z:1+.14*math.sin(3*t)+.07*math.sin(5*t)),(-2.5,9.6,0),(0,0,0),(1.25,.8,1));[obj('g',lathe('g',sphere(.05,8),mat('nuocg','#8fd0e0',.02,Transmission_Weight=.6),12),(-2.9+r.uniform(-.8,.8),9.2+r.uniform(-.2,.2),r.uniform(.1,.9))) for _ in range(12)];light('AREA',(-6,7,5),(-4.0,11.5,.6),300,'#c0e0ff',1.5)
    # nấm đất và cỏ
    M=stone('namdat','#6f5c44','#52432f',1,1,.6,.07);obj('n',lathe('n',smoothprof([(1.5,0),(1.25,.45),(.6,.95),(.01,1.05)],6),M,40),(-6.1,13.4,0));blades([(-6.1+r.gauss(0,.6),13.3+r.gauss(0,.5),.55) for _ in range(260)],.5,mat('coM','#6f8f3a',.8,0),.5,.02,3);box(.55,.14,1.1,stone('bia','#a39a88','#7a7264',1,.95,.4,.03),(-5.5,12.1,.55))
    # quan xử và kẻ bị tố: ghế trống
    tree(-10.5,19,0,6.5,2.8,'#4f5f3a',5,.16,5,dens=1700);tree(11.6,15.2,0,6.8,2.6,'#4f5f3a',5,.16,8,dens=1700);starry('#1f2a48','#3a4a6a',.55,420,lo=10);obj('tr',lathe('tr',sphere(3.4,26),emis('trang','#f4f2e0',2.2),40),(-30,140,48));light('AREA',(-6,0,11),(0,12,1),900,'#9fb4e6',8);light('AREA',(5,3,8),(3,10,1),300,'#ffce98',4);cam((-.1,-4.2,3.7),(.2,12.5,2.5),27)
def idea_banzhao():
    """Bên trái con trai được học; bên phải cô bé cầm chổi đứng ngoài cửa; bà mở cánh cửa."""
    F=stone('sango','#8a5a3a','#6b4228',.8,.45,.3,.02);box(60,30,.3,F,(0,16,-.15),bev=0);W=mat('vachk','#d9c49a',.95);P=mat('cot'+RED,RED,.5);K=mat('gokesach','#5a2f1c',.6);box(10.6,.3,7.4,W,(-5.6,17.5,3.7),bev=0);box(12,.3,7.4,mat('vachtoi','#6a6a7c',.95),(7.4,17.5,3.7),bev=0);V=box(.35,5.6,7.4,W,(.9,14.9,3.7),bev=0);box(.45,.45,7.6,P,(.9,12.0,3.8));[box(.4,.4,7.5,P,(x,17.2,3.75)) for x in(-10.8,13.2)];box(24.6,.4,.6,P,(1.2,17.2,7.3))
    S=emis('cuasogiay','#ffe9c4',1.2);box(3.4,.1,2.6,S,(-5.6,17.3,3.8),bev=0);[box(.09,.2,2.7,K,(-7.2+.53*i,17.2,3.8)) for i in range(7)];[box(3.5,.2,.09,K,(-5.6,17.2,2.6+.8*i)) for i in range(4)];chu('學',(-9.2,17.3,4.3),1.5,mat('muc3','#2a1d18',.8))
    nguoihan((-8.6,14.3,0),rad(-95),1.5,'#4a5a7a','#e0a63a','#cfc6b4',True,'cao',arm=(.25,.55,1.3))
    for i,(x,y) in enumerate(((-5.9,13.9),(-3.4,13.9),(-5.9,11.3),(-3.4,11.3),(-1.0,13.9),(-1.0,11.3))): table(x-.75,y,0,.7,1.1,.5,'#6a3a20');slips((x-.75,y,.55),rad(90),.4,12,.9,3);nguoihan((x,y,0),rad(88),1.05,('#3f6b66','#8f5a34','#a8321f','#5f7a4a','#4a5a7a','#c9803a')[i],'#e9dcc0',beard=False,hat='toc',sit=True)
    # cô bé bên ngoài và cánh cửa đang mở
    nu((4.3,12.2,0),rad(75),1.1,'#c98a9a','#e9dcc0',arm=(.2,.4,1.1));tube([(3.85,12.4,.15),(3.75,12.35,2.0)],.03,K);blades([(3.86+R(i).gauss(0,.08),12.42,.38) for i in range(60)],-.38,mat('choi','#b08a4a',1),.25,.02,2)
    D=box(1.9,.12,4.4,K,(8.2,16.3,2.2),(0,0,rad(-62)),.02);box(2.2,.08,4.5,emis('cuamo','#ffdf9a',1.7),(9.9,17.28,2.3),bev=0);[box(.2,.3,4.7,P,(x,17.2,2.35)) for x in(8.7,11.1)];box(2.7,.3,.25,P,(9.9,17.2,4.75));light('AREA',(9.9,16.6,2.6),(7.0,11,0),420,'#ffd890',1.9)
    nu((8.3,13.8,0),rad(70),1.6,'#a8321f','#e0a63a',arm=(.3,.62,1.2),hair='#3a302c');[roll((9.2+.27*i,12.2+.1*(i%2),.14),rad(8),1) for i in range(4)];slips((7.0,11.0,.03),rad(10),.75,16,1.0,4)
    # vòng âm dương trên sàn
    L,D_=mat('duong','#f0e4c8',.5),mat('am','#2a2024',.5);q=1.25;X,Y=1.6,8.8;n=40;ar=lambda r_,a0,a1,cx,cy:[(cx+r_*math.cos(t),cy+r_*math.sin(t)) for t in np.linspace(a0,a1,n)]
    for m,sg in((L,1),(D_,-1)): pts=ar(q,math.pi/2,math.pi/2+math.pi*sg,0,0)+ar(q/2,-math.pi/2,-math.pi/2+math.pi*sg*-1 if False else -math.pi/2-math.pi*1*sg*-1 if False else (-math.pi/2+math.pi),0,-q/2)+ar(q/2,-math.pi/2,-3*math.pi/2,0,q/2);obj('ad',mesh('ad',[(X+a,Y+b,.03+.004*(sg>0)) for a,b in pts],[tuple(range(len(pts)))],m))
    [obj('n',lathe('n',[(.01,.012),(.2,.012),(.2,0)],m,24),(X,Y+d,.035)) for m,d in((D_,q/2),(L,-q/2))];ring(X,Y,.04,q,.035,mat('vangn','#e0a63a',.25,1))
    light('AREA',(-8,2,9),(-5,13,1),1350,'#ffe2b0',6);light('AREA',(9,1,9),(5,12,1),380,'#a8b8e0',6);flat('#5a5560',.5);cam((-.1,-4.5,4.4),(.4,13,2.7),26)
def idea_wangbi():
    """Một vòng tròn rỗng; từ đó mọi vật có hình mới hiện ra."""
    box(160,120,.2,water('guong','#3a5a66',.05,.25,.08),(0,50,-.1),bev=0);M=mat('vongtron','#f4ecd8',.35);tube([(3.5*math.cos(t),14+.0*t,4.1+3.5*math.sin(t)) for t in np.linspace(0,6.2832,97)],.16,M);light('AREA',(0,17,4.1),(0,6,2.5),900,'#ffeecb',5);obj('sg',lathe('sg',[(.01,0),(3.45,0)],emis('longkhong','#ffeecb',1.25),80),(0,14.4,4.1),(rad(90),0,0))
    r=R(5);X=(-9.2,-6.5,6.3,9.1)
    lua_(-5.6,9.4,1.25,1.25,260);obj('dl',lathe('dl',smoothprof([(.01,0),(.5,.04),(.75,.35),(.7,.35),(.01,.12)],6),mat('dongd','#7a5a34',.35,1),36),(-5.6,9.4,.95))
    I=mat('bang','#cfeaf4',.05,0,Transmission_Weight=.75,Alpha=.92);[box(s,s,s*1.3,I,(-8.6+dx,11.6+dy,s*.6+.1),(r.uniform(-.1,.1),r.uniform(-.1,.1),r.random()),.08) for s,dx,dy in((1.3,0,0),(.8,1.1,-.5),(.6,-.9,-.5))]
    obj('tr',lathe('tr',sphere(1.0,30),mat('trontron','#c0402a',.25,0,Coat_Weight=.6),44),(5.3,9.6,1.1));box(1.7,1.7,1.7,mat('vuong','#3f6b86',.35),(8.5,11.4,.95),(0,0,.5),.05)
    S=stone('danui','#7f9086','#5a6a62',.8,1,.7,.1);[mountain(x,y,-.4,q,h,mat('nuixb','#7f9a98',1),s) for x,y,q,h,s in((-17,40,9,8,2),(-10,48,10,11,5),(13,44,10,9,7),(21,42,9,7,9))]
    V=mat('hac','#f4f0e6',.6);D=mat('duoihac','#1d1714',.8)
    for x,y,z,s,a in((-3.4,12.0,7.6,1.0,.5),(3.7,11.6,7.0,.85,.9),(6.9,13.5,8.2,.7,.7)): os=[obj('b',lathe('b',sphere(.2,12),V,18),(0,0,0),(0,0,0),(.7,2.2,.7)),tube([(0,.35,0),(0,.75,.12),(0,1.1,.1)],.045,V),tube([(0,-.4,0),(0,-1.0,-.05)],.03,D)]+[obj('c',mesh('c',[(0,.25,0),(q*.9,.15,.35),(q*1.7,-.25,.25),(q*.9,-.3,.28),(0,-.3,0)],[(0,1,3,4),(1,2,3)],V)) for q in(-1,1)];grp((x,y,z),-a*2.2,s,os)
    tree(10.8,15.2,0,5.5,2.2,'#7f9a4a',5,.14,4,dens=2200);obj('dao',lathe('dao',sphere(1.9,18,.3),S,34),(10.8,15.2,-.1));nguoihan((0,8.2,.12),0,1.5,'#eee6d2',NG,'#17110f',False,'tu',sit=True);obj('bt',lathe('bt',sphere(1.15,18,.22),S,34),(0,8.2,-.05))
    light('AREA',(-6,0,10),(0,11,2),800,'#ffe8c4',7);day(14,-60,'#ffdcb0',2.6,.5,.27,'#e8e0d0',199,'#ffecd4');haze('#e6e2d4',330);cam((0,-4.4,3.4),(0,13,3.5),26)
def idea_xuanzang():
    """Cắt ngang mặt đất: trên là người đang ngủ, dưới là dòng sông mang hạt giống."""
    D=stone('datcat','#6a4a34','#4a3224',.6,1,.7,.08);box(60,2,20,D,(0,15,-7.0),bev=0);hf=lambda x,y:3.0+.25*np.sin(x/3)+0*y;grid('matdat',-30,30,10.9,40,160,90,hf,stone('dat','#7f8f46','#62702f',.3,1,.4,.06));box(60,.5,7,D,(0,11.2,-.75),bev=0)
    n=90;Yr=10.9;mid=lambda x:-.15+.45*math.sin(x*.42);V=[(x,Yr,mid(x)+q*(1.15+.15*math.sin(x*.9))) for x in np.linspace(-16,16,n) for q in(-1,1)];obj('song',mesh('song',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)],mat('tangthuc','#1f6f86',.15,0,Emission_Color=hexc('#2f9fc0'),Emission_Strength=.55)));G=emis('vangsong','#bff0ff',1.3);r=R(6)
    for k in range(7): tube([(x,Yr-.08,mid(x)+(-.85+.28*k)+.10*math.sin(x*1.6+k)) for x in np.linspace(-16,16,110)],.014,G)
    H=mat('hat','#f0c060',.35,0,Emission_Color=hexc('#ffb040'),Emission_Strength=.5)
    for i in range(70): x=r.uniform(-14,14);obj('h',lathe('h',sphere(.11,12,1.5),H,16),(x,Yr-.2,mid(x)+r.uniform(-.9,.9)),(0,r.uniform(0,3),0),r.uniform(.7,1.4))
    L=mat('mam','#8fd04a',.45,0,Emission_Color=hexc('#8fd04a'),Emission_Strength=.15)
    for i,x in enumerate((-9.6,-7.2,3.0,5.0,7.0,8.8,10.6)):
        z0=mid(x)+.7;z1=3.0+(1.4 if i%2 else .9);tube([(x,Yr-.25,z0),(x+.2*math.sin(i),Yr-.25,(z0+3)/2),(x,Yr-.1,3.0),(x+.1,Yr+.1,z1)],.045,L);[obj('l',leaves('l',[(x+.1+.28*math.cos(k*2.4),Yr+.1,z1-.08*k) for k in range(8)],.2,L))];obj('hh',lathe('hh',sphere(.2,12,1.3),H,18),(x,Yr-.28,z0));(i%2 and sen_(x+.1,Yr+.1,z1+.02,1.3,('#e88aa0','#f0c060','#a8c0f0')[i%3]))
    # người ngủ, người soi sông
    box(3.6,1.4,.3,mat('giuong','#5a2f1c',.6),(-4.0,12.2,3.25));e=nguoihan((-2.6,12.1,3.78),0,1.5,'#e9dcc0',RED,hat=None,beard=False);e.rotation_euler=(rad(90),0,rad(-90));box(.6,.9,.3,mat('goi','#d8a24a',.9),(-5.2,12.2,3.5),bev=.1);[ring(-5.0+.42*i,12.0,4.7+.36*i,.11+.07*i,.02,emis('mo','#fff0d0',1.2),rad(90)) for i in range(3)]
    su_t((1.6,11.8,3.05),rad(185),1.5,True,1,arm=(.2,.5,.9));tree(-11.6,16,3,5.6,2.6,'#7f9a4a',5,.15,4,dens=2000);tree(12.4,16,3,5.4,2.4,'#7f9a4a',5,.15,9,dens=2000);[mountain(x,70,2,22,9,mat('nuix','#8aa39a',1),s) for x,s in((-22,2),(6,5),(30,8))]
    light('AREA',(0,2,-.5),(0,11,.2),420,'#8fd8f4',7);light('AREA',(-5,1,9),(-1,12,3),700,'#ffe0b0',6);day(24,-50,'#ffdcaa',4.0,.5,.3,'#e6dcc0',231,'#ffe8cc',(),-30);cam((0,-5.2,2.9),(0,12,2.15),26)
def idea_fazang():
    """Căn phòng gương: mười tấm gương, một tượng Phật, một ngọn đuốc."""
    M=mat('guongdong','#f4ead4',.015,1);F=mat('sanbong','#2a1c1c',.12);G=mat('vangn','#e0a63a',.25,1);K=mat('sonden','#1a1210',.3);box(40,40,.2,F,(0,13,-.1),bev=0);C=Vector((0,13.5,0));n=8
    for i in range(n):
        a=rad(-90+45*(i+.5))
        if i in(0,7): pass
        x,y=5.4*math.cos(a),5.4*math.sin(a)
        if y<-3: continue
        rt=a-math.pi/2+math.pi;e=grp((C.x+x,C.y+y,0),rt+math.pi,1,[obj('g',lathe('g',[(.01,0),(1.75,0)],M,64),(0,-.06,2.9),(rad(90),0,0)),ring(0,-.04,2.9,1.8,.11,G,rad(90)),box(.2,.2,1.1,K,(0,0,.55)),box(1.6,.6,.16,K,(0,0,.08))])
    for z,w in((.02,2.0),): obj('g',lathe('g',[(.01,.02),(w,.02),(w+.05,0)],M,64),(C.x,C.y,z));ring(C.x,C.y,.05,w+.06,.07,G)
    obj('gt',lathe('gt',[(.01,0),(1.9,0)],M,64),(C.x,C.y,7.6),(math.pi,0,0));ring(C.x,C.y,7.6,1.95,.1,G)
    B=stone('nen','#d9cdb4','#b0a284',.8,.5,.3,.02);obj('be',lathe('be',smoothprof([(.01,.95),(.85,.95),(.95,.8),(.6,.55),(.95,.25),(1.0,.05)],5),G,40,lambda t,z:1+.05*abs(math.sin(8*t))),(C.x,C.y,0));nguoi((C.x,C.y,.95),rad(180),1.55,gio=sang('phat','#ffcf6a','#ff9a30',.35),sit=True,top='bupha')
    X,Y=C.x+1.5,C.y-1.0;tube([(X,Y,0),(X,Y,1.9)],.05,G);den_(X,Y,1.9,2.4,420)
    su_t((-3.1,8.6,0),rad(-28),1.6,i=1,arm=(.3,.6,1.4));nu((3.5,8.3,0),rad(25),1.6,'#e0a63a','#a8321f',arm=(.1,.4,1.2));nu((5.0,8.9,0),rad(35),1.4,'#3f6b66','#e9dcc0')
    W=mat('vachc2','#5a1f1a',.9);box(40,.3,12,W,(0,24,6),bev=0);[obj('c',lathe('c',[(.36,0),(.33,10)],mat('cot'+RED,RED,.45),26),(x,21,0)) for x in(-9,-4.5,4.5,9)];light('AREA',(-5,2,9),(0,13,1),420,'#ffdca8',5);light('AREA',(6,3,9),(1,13,1),260,'#ffc890',5);flat('#3a2620',.35);cam((0,-3.9,4.0),(0,13,3.2),26)
def idea_huineng():
    """Trái: lau gương từng ngày. Phải: không gương, không đài, chỉ có ánh sáng và ô cửa mở."""
    F=stone('san','#8a7a66','#665848',.5,.6,.3,.03);box(60,40,.3,F,(0,16,-.15),bev=0);W=mat('vachtrang','#e6d8b8',.9);P=mat('cotn','#5a3422',.7);I=mat('muc3','#2a1d18',.8)
    box(11,.35,7,W,(-6.0,16.5,3.5),bev=0);[box(.35,.5,7.2,P,(x,16.3,3.6)) for x in(-11.5,-.4)];box(11.4,.5,.5,P,(-6,16.3,7.1));[chu(t,(-8.3-.78*i,16.28,3.8),.66,I) for i,t in enumerate(('時時勤拂拭','勿使惹塵埃'))]
    G=mat('vangn','#e0a63a',.25,1);K=mat('sonden','#1a1210',.3);os=[obj('g',lathe('g',[(.01,0),(1.35,0)],mat('guongdong','#f4ead4',.03,1),64),(0,-.06,2.7),(rad(90),0,0)),ring(0,-.04,2.7,1.42,.11,G,rad(90)),box(.25,.25,1.3,K,(0,0,.65)),box(2.0,.9,.18,K,(0,0,.09))];grp((-4.3,13.6,0),rad(12),1.15,os)
    su_t((-6.3,11.9,0),rad(-50),1.6,i=2,arm=(.34,.7,1.5));box(.5,.3,.2,mat('khanlau','#d8d0c0',.95),(-5.2,12.9,2.45),(0,.3,.4),.05);r=R(4);B=mat('buig','#9a8a70',1);[obj('b',lathe('b',sphere(r.uniform(.015,.045),6),B,8),(-4.3+r.gauss(0,1.0),12.6+r.gauss(0,.4),r.uniform(.2,4.6))) for _ in range(170)]
    # bên phải: khoảng trống sáng
    hf=ground('#8a9a50','#6a7a3a',.3,120,9,name='dat2',near=20);bpy.data.objects['dat2'].location.z=-.45;tube([(5.9+3.1*math.cos(t),16.3,3.6+3.1*math.sin(t)) for t in np.linspace(0,6.2832,90)],.16,P);V=[(5.9+3.1*math.cos(t),16.4,3.6+3.1*math.sin(t)) for t in np.linspace(0,2*math.pi,49)[:-1]];n=48;O=[]
    for t in np.linspace(0,2*math.pi,49)[:-1]: c,s=math.cos(t),math.sin(t);k=min(6.6/max(abs(c),1e-6),(3.4 if s>0 else 3.6)/max(abs(s),1e-6));O.append((5.9+c*k,16.4,3.6+s*k))
    obj('tg',mesh('tg',V+O,[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],W));box(.35,.5,7.2,P,(12.6,16.3,3.6));box(13,.5,.5,P,(6.1,16.3,7.1));[mountain(x,80,-2,24,h,mat('nuix','#8fb0a8',1),s) for x,h,s in((4,12,2),(28,16,5),(-14,10,8))];truc([(10+r.random()*2.5,20+r.random()*3,0) for _ in range(9)],4,6);obj('mt',lathe('mt',sphere(5,30),emis('mattroi','#ffe6a8',1.8),40),(34,150,38))
    e=nguoihan((4.1,11.9,0),rad(-35),1.55,'#a8865a','#5a3a26','#1f1712',False,'toc',arm=(-.05,.35,.95) if False else None,sit=True);light('AREA',(5.9,15.6,4.2),(4,9,0),950,'#fff0c8',4);obj('b',lathe('b',smoothprof([(.01,0),(.35,.03),(.5,.3),(.45,.3),(.01,.1)],5),mat('gocoi','#7a5232',.85),28),(6.6,11.6,0));obj('g',lathe('g',sphere(.38,14,.35),mat('gao','#f2ead8',.9),22),(6.6,11.6,.24))
    light('AREA',(-7,1,9),(-4,13,1),900,'#ffe0b4',6);light('AREA',(7,1,9),(5,12,1),420,'#fff0d8',6);day(28,-20,'#ffe2b0',2.6,.5,.3,'#e6e0cc',219,'#ffeed4');cam((-.1,-4.3,3.7),(.1,13,3.0),26)
if __name__=='__main__':
    for a in sys.argv[4:]:
        reset();random.seed(7);np.random.seed(7);t=time.time();globals()[a.replace('-','_')]();render(f'{HERE}/out/{a}.png',int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),{'huineng':.95,'idea-wangchong':.95,'idea-fazang':1.35,'dongzhongshu':.55,'banzhao':.7,'fazang':.5,'idea-banzhao':.85}.get(a,.62),look='AgX - Punchy',bounces=8);print('DONE',a,round(time.time()-t),flush=True)
