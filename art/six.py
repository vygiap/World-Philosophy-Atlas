"""Sáu triết gia thêm sau: cảnh mở trang và cảnh tư tưởng (tiền tố idea_).
python six.py RỘNG CAO SỐ_MẪU protagoras idea_protagoras ..."""
from ideas_modern import *
from modern import chair,cup,fir
from scenes import ship,scrollroll
def ball(x,y,z,q,m,sq=1,n=14): return obj('bl',lathe('bl',sphere(q,n,sq),m,int(n*1.6)),(x,y,z))
def put(loc,rot,parts,s=1):
    e=obj('cum',None,loc,(0,0,rot),s)
    for o in parts: o.parent=e
    return e
def board(x0,x1,y0,y1,z,c,w=.5,seed=1):
    r=R(seed);x=x0
    while x<x1: k='#%02x%02x%02x'%tuple(int(min(255,int(c[i:i+2],16)*r.uniform(.82,1.12))) for i in(1,3,5));box(w*.97,y1-y0,.12,mat('van'+k,k,.55),(x+w/2,(y0+y1)/2,z-.06),bev=.01);x+=w

def barque(loc,rot,s=1):
    """Thuyền buồm ba cột, thế kỷ 18."""
    w=mat('vo','#4a3020',.7);v=mat('buom','#f6ecd6',.9,0,Subsurface_Weight=.2);y_=mat('vien','#d8a850',.6);V=[];F=[];n=30;q=10
    for i in range(n+1):
        t=i/n*2-1;wd=1.25*(1-max(0,t)**3*.98)*(1-max(0,-t)**4*.45);k=1.6+.55*t*t+(.5 if t<-.62 else 0)
        for j in range(q+1): a=math.pi*j/q;V.append((t*5.4,-math.cos(a)*wd,k-(k+.3)*math.sin(a)**.6))
    for i in range(n):
        for j in range(q): a=i*(q+1)+j;F.append((a,a+1,a+q+2,a+q+1))
    o=[obj('vo',mesh('vo',V,F,w,True)),box(9.6,1.8,.1,w,(0,0,1.45)),box(9.9,2.56,.14,y_,(-.2,0,1.25)),tube([(4.8,0,1.9),(7.8,0,3.1)],.09,w)]
    for x,h in((2.9,8.6),(0,9.8),(-3.1,7.2)):
        o.append(tube([(x,0,1),(x,0,h+1)],.1,w))
        for zz,ww,hh in((h*.34,2.5,h*.30),(h*.68,1.9,h*.25)):
            V=[];F=[]
            for i in range(13):
                for j in range(9): u=i/12*2-1;b=j/8;V.append((x+.18+.75*math.sin(math.pi*b)*(1-u*u*.6),u*ww*(1.06-.12*b),1+zz-hh*.5+hh*b))
            for i in range(12):
                for j in range(8): a=i*9+j;F.append((a,a+1,a+10,a+9))
            o+=[obj('b',mesh('b',V,F,v,True)),tube([(x+.1,-ww,1+zz+hh*.5),(x+.1,ww,1+zz+hh*.5)],.06,w)]
    o.append(obj('b3',mesh('b3',[(7.4,0,3.0),(3.0,0,8.4),(3.2,0,3.0)],[(0,1,2)],v)))
    return put(loc,rot,o,s)

# ---------- Protagoras ----------
def protagoras():
    """Ngọn lao cắm trên sân vận động, hai ghế đá đối nhau."""
    G=stone('cat','#d0a870','#b08a55',.5,.98,.5,.05);grid('dat',-50,50,-5,60,160,160,lambda x,y:.16*(fbm(x/3,y/3,5)-.5)+np.clip((y-26)/20,0,1)*3*fbm(x/9,y/9,5),G)
    S=marble('cam','#efe3cd','#b8a486',1.0,.45)
    for i in range(6):
        for q in(-1,1): box(1.6,26,.62,S,(q*(9+i*1.5),16,.3+i*.6),(0,0,0),.05)
    for i in range(5): box(16,1.5,.62,S,(0,31+i*1.5,.3+i*.6),bev=.05)
    for x in(-6.3,-3.8,-1.3,1.2,3.7,6.2): col(5.0,.42,S,(x,40,3.2))
    box(15.5,1.6,.9,S,(0,40,8.7),bev=.05)
    wd=mat('lao','#7a4a26',.5);br=mat('dong','#d8a24a',.25,1);e=obj('lao',None,(.15,10.2,0),(rad(24),rad(-16),0));o=[obj('l',lathe('l',[(.01,-.3),(.045,0),(.05,2.6),(.03,5.6),(.01,5.7)],wd,16)),obj('l',lathe('l',[(.01,-.6),(.09,-.15),(.055,.1),(.055,.25)],br,16)),obj('l',lathe('l',[(.062,2.4),(.07,2.6),(.062,3.0)],mat('da','#a8402c',.8),16))]
    for q in o: q.parent=e
    for i in range(16): a=i*.4;ball(.15+.34*math.cos(a),10.15+.3*math.sin(a),.03,.07+.03*(i%3),G,.7,8)
    for q in(-1,1):
        put((q*3.3,11.4,0),q*rad(-28),[box(1.5,.8,.18,S,(0,0,.86),bev=.05),box(.24,.7,.8,S,(-.55,0,.4),bev=.04),box(.24,.7,.8,S,(.55,0,.4),bev=.04)],1.15)
    scrollroll((3.2,11.2,1.15),(0,rad(90),rad(-20)),.9,.1);obj('vai',lathe('vai',[(.01,.12),(.5,.1),(.62,.03),(.6,0)],mat('vai','#a8302a',.95),24,lambda t,z:1+.12*math.sin(5*t)),(-3.3,11.4,1.07),(0,0,.4),(1,.6,1))
    for i in range(7): tube([(-5.6+.01*i,6+i*3.2,.02),(-5.6,7.6+i*3.2,.02)],.03,mat('voi','#fbf4e4',1));tube([(5.6,6+i*3.2,.02),(5.6,7.6+i*3.2,.02)],.03,mat('voi','#fbf4e4',1))
    for x,y in((-13,44),(-10.5,47),(12,45),(15,48),(9.5,50)): obj('tb',cypress(mat('bach','#3f5a30',.9),5200,8,1.0),(x,y,2))
    sky(20,-58,.3,1,1.6,clouds=(2.2,2.4,0),cover=.45,ctint='#f6cfa0',cst=1.1);sun(20,-58,5,'#ffce90',1);haze('#e6c8a0',190,('haze1',));cam((-.7,-1.6,2.1),(.35,12,2.55),27)
def idea_protagoras():
    """Một cơn gió, hai người; giữa là người đứng làm thước đo."""
    G=stone('dt','#c98a52','#a86a3a',.5,.95,.5,.06);grid('dat',-40,40,-5,60,160,160,lambda x,y:.25*(fbm(x/5,y/5,5)-.5)+np.clip((y-22)/14,0,1)*5*fbm(x/10+3,y/10,5),G);wh=mat('voi','#f7ecd4',.9);ink=mat('muc','#3a1a10',.8)
    S=marble('cam','#efe0c6','#b89c7a',1.0,.5)
    box(3.0,.5,7.2,S,(0,14.6,3.6),bev=.05);box(3.5,1.2,.4,S,(0,14.4,.2),bev=.05)
    for i in range(1,27): w=.95 if i%5==0 else .45;box(w,.06,.055,ink,(-1.45+w/2,14.33,.4+i*.25),bev=0);box(w,.06,.055,ink,(1.45-w/2,14.33,.4+i*.25),bev=0)
    for i in range(1,6): text('ΑΒΓΔΕ'[i-1],(0 if 0 else -.28 if i<0 else 1.0-1.55*0-.05,14.3,.68+i*1.25),.34,ink)
    robe((0,13.5,.4),rad(180),2.35,'#f4e8d0','#a8302a','#4a3020',True,arm=(.62,.05,1.42))
    a,b=(-5.2,11.4),(5.2,11.4)
    robe((*a,0),rad(215),1.35,'#3f6f96','#2f4f78','#2a1c14',True,'khan',arm=(-.02,.28,1.25));robe((*b,0),rad(150),1.35,'#e8b04a',None,'#6a4528',False,arm=(.55,.2,1.75),skin='#d09a70')
    bl=mat('gio1','#8fc4dc',.5,0);am=mat('gio2','#f0b060',.5,0);r=R(4)
    def wind(y,z,m,x0,x1,k):
        P=[(x0+(x1-x0)*t,y+.5*math.sin(t*7+k),z+.35*math.sin(t*9+k*1.7)) for t in np.linspace(0,1,50)];c=P[-1];d=1 if x1>x0 else -1
        P+=[(c[0]+d*.55*math.sin(t)*(1-t/8),c[1],c[2]+.55-.55*math.cos(t)*(1-t/9)) for t in np.linspace(.2,4.9,26)];tube(P,.05,m)
    for i,(z,x0,x1) in enumerate(((.9,-13,-6.6),(2.3,-13,-3.9),(3.5,-12,-5.2),(1.6,-13,-7.2),(4.5,-13,-4.0))): wind(11.9+.4*(i%2),z,bl,x0,x1,i)
    for i,(z,x0,x1) in enumerate(((1.0,3.0,8.2),(3.3,2.6,7.2),(4.3,3.3,9.4),(2.2,6.4,10.6))): wind(12.0+.4*(i%2),z,am,x0,x1,i+2)
    for i in range(46): x=r.uniform(-11,-3);ball(x,r.uniform(9,13),r.uniform(.3,5),.05,wh,1,6)
    for i in range(26): t=r.uniform(0,1);p=(r.uniform(3,10),r.uniform(9,13),r.uniform(.5,5));box(.16,.02,.1,mat('la%d'%(i%3),('#d8702f','#e8a03a','#b8402a')[i%3],.8),p,(r.uniform(0,6),r.uniform(0,6),0),0)
    tree(8.6,15.5,0,4.6,1.5,'#d8923a',5,.17,3,dens=800);tree(-8.8,15.5,0,4.6,1.2,'#8fa8b0',5,.15,4,dens=420)
    sky(26,-40,.3,1,1.4,clouds=(2.2,2.3,0),cover=.45,ctint='#ffe0b8',cst=1.1);sun(30,-35,4.6,'#ffe0b0',1);light('SPOT',(-7,2,9),(-5.2,11.4,1),1800,'#8fc8ff',.5,spot_size=rad(36),spot_blend=.7);light('SPOT',(8,2,9),(5.2,11.4,1),1800,'#ffb060',.5,spot_size=rad(36),spot_blend=.7);cam((0,-5.2,4.2),(0,13,2.9),28)

# ---------- Maimonides ----------
def maimonides():
    """Bàn của thầy thuốc ban đêm ở Fustat."""
    W=stone('tuong','#b88a5c','#94683f',.5,.95,.5,.05);box(7,.5,12,W,(-5.6,14,5),bev=0);box(7,.5,12,W,(6.9,14,5),bev=0);box(5.4,.5,4.2,W,(.65,14.02,10.2),bev=0);box(5.4,.5,2.1,W,(.65,14.02,.95),bev=0)
    tr=mat('tr','#f0dcb4',.7);n=24;tube([(.6+2.5*math.cos(t)*1.0,13.7,5.9+2.1*math.sin(t)) for t in np.linspace(0,math.pi,n)],.13,tr);[tube([(.6+q*2.5,13.7,2),(.6+q*2.5,13.7,5.9)],.13,tr) for q in(-1,1)];box(6,1.0,.2,tr,(.6,13.7,2.05),bev=.03)
    N_=mat('thanh','#4a4f78',.95);r=R(6)
    for i in range(36): x=r.uniform(-9,11);y=r.uniform(24,44);h=r.uniform(1.5,4.2);box(r.uniform(1.6,3),2,h+4,N_,(x,y,h/2-2),bev=.03);r.random()<.6 and box(.22,.05,.32,emis('cs','#ffb85a',3),(x+r.uniform(-.5,.5),y-1.03,h-.9),bev=0)
    for x,y,q,z in((-1.2,32,1.9,3.4),(3.4,38,2.6,4.0)): obj('vom',lathe('vom',smoothprof([(q,0),(q*1.02,q*.5),(q*.6,q*1.15),(.01,q*1.45)],8),mat('vom','#6f78a8',.7),40),(x,y,z))
    for x,y,h in((1.5,29,7.4),(-3.2,37,8.6)): obj('th',lathe('th',[(.42,0),(.38,h*.7),(.6,h*.71),(.6,h*.75),(.3,h*.76),(.28,h*.9),(.36,h*.92),(.01,h*1.07)],N_,20),(x,y,0))
    obj('tg',lathe('tg',sphere(1.15,20),emis('tg','#fff0cc',3.2),40),(4.6,70,16));wd=mat('ban','#6a3f22',.45);bump(wd,noise(wd,2,8,.6,stretch=(1,12,1)),.15,.02);box(13,4.6,.3,wd,(0,9.6,1.6),bev=.05)
    top=1.76;book(-.9,8.8,top,2.3,'#7a2a22',rad(6));scrollroll((1.7,8.5,top+.13),(0,rad(90),rad(24)),1.5,.13)
    ink=mat('chu','#3a2415',1)
    for s in(-1,1):
        for k in range(8): box(.72 if k%3 else .5,.025,.012,ink,(-.9+s*.6,9.35-.145*k,top+.33-.0*k),(0,rad(-8*s),rad(6)),0)
    for i,(x,c,s) in enumerate(((-4.6,'#2f8f9a',1.5),(-3.6,'#d8a04a',1.1),(-5.4,'#b8472f',1.2),(3.9,'#3f6fa8',1.35),(4.9,'#e8dcc0',1.6),(5.7,'#4f8f5a',1.05))): jar(x,10.4+.3*(i%2),top,s,c)
    br=mat('dong','#d8a040',.25,1);obj('coi',lathe('coi',smoothprof([(.01,0),(.3,0),(.24,.12),(.42,.7),(.37,.7),(.2,.2)],6),br,40),(3.0,9.0,top));tube([(3.0,9.0,top+.25),(3.5,8.8,top+1.15)],.07,br)
    tube([(-2.7,9.4,top),(-2.7,9.4,top+1.3)],.05,br);obj('de',lathe('de',[(.01,.06),(.34,.05),(.36,0)],br,30),(-2.7,9.4,top));obj('dn',lathe('dn',smoothprof([(.01,0),(.28,.05),(.32,.16),(.2,.22)],6),br,30),(-2.7,9.4,top+1.25));lamp(-2.45,9.25,top+1.5,170,'#ffb054',.13)
    for i in range(7): a=i*.9;tube([(4.4+.1*i,8.5,top+.02),(4.5+.1*i+.1*math.cos(a),8.8,top+.05),(4.55+.12*i,9.1,top+.02)],.025,mat('thao','#6f8f4a',.9))
    for i in range(6): a=.5*(i-2.5);ball(1.15+.13*i,9.35+.05*(i%2),top+.07,.07,mat('ngoc','#58c0b0',.15),1,10)
    light('AREA',(-3,3,7),(0,10,1.5),330,'#ffca88',3);light('SPOT',(4.4,26,13),(-.3,9,1.5),9000,'#90a8ff',1,spot_size=rad(26),spot_blend=.8);grad('#8a6a80','#3a3f70','#12162f',.5);cam((-.2,2.3,4.5),(.1,11,2.75),27)
def idea_maimonides():
    """Ba tấm bia bị gạch bỏ: đá, cây, cánh cửa; xa dần là con tàu trong sương."""
    water_=water('bien','#7fa8b8',.42,.5,.3);box(300,300,.2,water_,(0,140,-.35),bev=0);D=stone('cau','#a88a68','#7a6048',.6,.95,.5,.05)
    for i in range(15): box(.95,3.6,.2,mat('v%d'%(i%3),('#a8743f','#94622f','#b8844a')[i%3],.8),(-8.2+i*.98,10.0,.1),(0,0,0),.03)
    for i in range(8): obj('coc',lathe('coc',[(.16,-2),(.16,.9),(.12,.95),(.01,.95)],mat('coc','#5a3a22',.9),16),(-8.4+i*1.95,8.3,0))
    rd=mat('gach','#d8402f',.5);P=[-6.6,-3.5,-.5]
    def cross(x,y,z,q): [tube([(x-s*q,y,z-q),(x+s*q,y,z+q)],.1,rd) for s in(-1,1)]
    rocks([(P[0],10.7,.95,1.0)],'#a8a49a','#6f6a62',5,.85);tree(P[1],10.8,.2,3.0,.95,'#6f9a4a',5,.14,2,dens=900)
    wd=mat('cuago','#8a5230',.6);box(1.5,.16,2.5,wd,(P[2],10.8,1.45),bev=.03);[box(.56,.06,.9,mat('cg2','#a86a40',.6),(P[2]+a*.34,10.69,b),bev=.02) for a in(-1,1) for b in(.95,2.05)];ball(P[2]+.5,10.62,1.4,.08,mat('vg','#e0a93c',.25,1))
    cross(P[0],9.55,1.15,.95);cross(P[1],9.6,1.75,1.0);cross(P[2],10.45,1.5,.95)
    robe((2.5,9.7,.2),rad(-42),1.35,'#2f5f6a','#e0b060','#3a2a20',True,'khan',arm=(.42,.55,1.55));robe((3.6,9.2,.2),rad(-10),1.2,'#a8503a',None,'#2a1c14',False,'khan')
    ship((9.6,25,.1),rad(200),1.05)
    wh=mat('suong','#eee6e0',1,0,Subsurface_Weight=.3)
    grid('may1',-40,40,29,80,200,130,lambda x,y:-.9+3.6*fbm(x/7,y/7,6)*np.clip((y-29)/10,0,1),wh)
    r=R(3)
    for i in range(18): x=r.uniform(-14,18);y=r.uniform(17,30);q=r.uniform(.5,1.3);obj('s',lathe('s',sphere(q,12,.3),wh,20,lambda t,z:1+.1*math.sin(3*t)),(x,y,-.25),(0,0,0),(2.6,1,1)) if not(5<x<14 and y<27) else None
    sky(12,40,.3,1,1.8,clouds=(2.0,2.4,0),cover=.5,ctint='#f8d8c8',cst=1.0);sun(16,35,3.6,'#ffd9a8',2);sun(38,-150,2.0,'#fff0dc',3);haze('#e8d8d4',62,('haze1',));cam((-.3,-4.6,4.2),(1.3,13,2.4),27)

# ---------- Berkeley ----------
def berkeley():
    """Chiếc ghế trống dưới vách đá ở Rhode Island, sách mở, biển trước mặt."""
    G=mat('co','#7d9650',1);hf=lambda x,y:.5*(fbm(x/5,y/5,5)-.5)-np.clip((y-15)/4,0,1)*4;grid('dat',-45,45,-5,40,200,160,hf,G);z=dropf(hf);sea(z=-2.2,col='#2a6f8a')
    S=stone('vach','#8f877a','#5f574c',.35,.95,.7,.16);r=R(8)
    for x,y,q,sq,zz in((-7.6,12,4.6,1.0,1.6),(-6.3,13.5,4.2,1.1,3.6),(-10,16,5,1.1,2.5),(-5.0,11.7,2.2,.8,6.3),(-3.4,12.2,1.9,.55,6.5)): a,b=r.uniform(0,6),r.uniform(0,6);obj('da',lathe('da',sphere(q,60,sq),S,120,lambda t,h:1+.10*math.sin(3*t+a+h)+.07*math.sin(5*t+b-h*2)+.05*math.sin(11*t+h*3)+.035*math.sin(19*t+b+h*7)+.03*math.sin(h*9+a)),(x,y,zz))
    wd=mat('ghe','#5a3420',.45);chair((-.9,10.6,z(-.9,10.6)),rad(158),wd,mat('nem','#a8302a',.9),0,1.35)
    x,y=1.7,10.2;table(x,y,z(x,y)-.05,1.7,1.1,1.15,'#6a4226',rad(-8));h=z(x,y)+1.16;book(x-.25,y,h,1.0,'#24406a',rad(-12));ch=mat('anh','#b01f2a',.12);[ball(x+.55+a,y+.1+b,h+.08,.085,ch) for a,b in((0,0),(.16,.05),(.06,.17))];[tube([(x+.55+a,y+.1+b,h+.15),(x+.68,y+.28,h+.42)],.012,mat('cu','#4f7a3a',.8)) for a,b in((0,0),(.16,.05),(.06,.17))]
    for i in range(380): a,b=r.uniform(-9,13),r.uniform(3.5,15);zz=z(a,b);tube([(a,b,zz-.05),(a+r.uniform(-.12,.12),b,zz+r.uniform(.25,.6))],.02,mat('c%d'%(i%3),('#8fa850','#6f8a44','#b8b060')[i%3],.95) if i<3 else bpy.data.materials['c%d'%(i%3)])
    fl=[mat('h%d'%i,c,.7) for i,c in enumerate(('#f6efe0','#e87a8a','#f0c23a'))]
    for i in range(70): a,b=r.uniform(-4,11),r.uniform(5,14);ball(a,b,z(a,b)+r.uniform(.25,.5),.07,fl[i%3],.6,6)
    barque((9.5,52,-2.0),rad(14),1.25);W=mat('chim','#fbf6ea',.8)
    for x,y,zz,s in((3.6,26,6.4,.5),(5.4,30,7.6,.5),(1.9,34,8.4,.45)): [tube([(x,y,zz),(x+q*.9*s,y,zz+.45*s),(x+q*2*s,y,zz+.1*s)],.07*s,W) for q in(-1,1)]
    sky(24,62,.3,1,1.3,clouds=(2.4,2.4,0),cover=.5,ctint='#ffe8d0',cst=1.2);sun(26,-70,4.6,'#ffe2b4',1);haze('#d8e0e0',240,('haze1',));cam((1.0,.6,3.0),(.5,12,2.35),27)
def idea_berkeley():
    """Trong vùng mắt nhìn tới thì có màu, ngoài vùng ấy chỉ còn khung dây."""
    F=mat('san','#3c4874',.7);box(120,90,.2,F,(0,40,-.1),bev=0);gy=emis('day','#a8b8ea',1.1)
    gent((-6.3,9.6,0),rad(-78),1.55,'#5a4a7a','#efe9dc');
    V=[(-5.55,9.75,2.55)];cone=see('non','#ffe7a8',.13,.9);b=cone.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=hexc('#ffdf98');b.inputs['Emission Strength'].default_value=.35
    L=12.6;e=obj('non',lathe('non',[(.05,0),(3.5,L)],cone,60));d=Vector((6.6,13.0,2.3))-Vector(V[0]);e.location=V[0];e.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    Gr=mat('co','#7fae4f',.95);obj('dao',lathe('dao',[(.01,.24),(3.6,.2),(3.9,0)],Gr,60),(3.2,12.4,0))
    tree(4.9,13.2,.2,4.6,1.55,'#5f9a44',6,.17,5,dens=900);rd=mat('anh','#c8202c',.1);r=R(2)
    for i in range(30): a=r.uniform(0,6.28);h=r.uniform(-.7,1.0);q=1.5*math.sqrt(max(.1,1-(h/1.5)**2));ball(4.9+q*math.cos(a),13.2+q*math.sin(a)*.9-.1,3.6+h,.13,rd,1,10)
    table(1.7,11.3,.2,1.9,1.1,1.0,'#a8643a');obj('bat',lathe('bat',smoothprof([(.01,0),(.25,0),(.52,.3),(.56,.42),(.5,.4),(.01,.1)],6),mat('su','#3f7fb0',.15),40),(1.7,11.3,1.25));[ball(1.7+.3*math.cos(i*2.4)*(i/14)**.5*1.1,11.3+.3*math.sin(i*2.4)*(i/14)**.5*1.1,1.62+.12*(1-i/14),.12,rd,1,10) for i in range(14)]
    def wire(P,w=.028): tube(P,w,gy)
    def wbox(x,y,w,d,h,z=0):
        C=[(x-w/2,y-d/2),(x+w/2,y-d/2),(x+w/2,y+d/2),(x-w/2,y+d/2),(x-w/2,y-d/2)];wire([(a,b_,z) for a,b_ in C]);wire([(a,b_,z+h) for a,b_ in C]);[wire([(a,b_,z),(a,b_,z+h)]) for a,b_ in C[:4]]
    def whouse(x,y,w,d,h): wbox(x,y,w,d,h);[wire([(x-w/2,y+q*d/2,h),(x-w/2,y,h+1.1) if 0 else (x,y+q*d/2,h+1.2),(x+w/2,y+q*d/2,h)]) for q in(-1,1)];wire([(x,y-d/2,h+1.2),(x,y+d/2,h+1.2)])
    def wtree(x,y,h,q):
        wire([(x,y,0),(x,y,h-q)]);[ring(x,y,h-q+q+k*q*1.0-q*.0,q*math.sqrt(1-k*k)*1.0,.022,gy,n=40) for k in(-.75,-.4,0,.4,.75)]
        for a in np.linspace(0,math.pi,5)[:-1]: wire([(x+q*math.cos(t)*math.cos(a),y+q*math.cos(t)*math.sin(a),h+q*math.sin(t)) for t in np.linspace(0,2*math.pi,37)],.022)
    whouse(10.2,19,3.4,2.6,2.6);whouse(-1.2,20.5,3.6,2.6,2.8);wtree(-5.2,18.5,3.6,1.4);wtree(13.4,16.5,3.4,1.3);wtree(5.2,22.5,4.0,1.6);wtree(-9.6,16,3.4,1.3);wbox(-2.6,12.9,1.4,.9,1.0)
    for i in range(-14,15): wire([(i*1.5,15.8,.02),(i*2.0,40,.02)],.012)
    for i in range(8): wire([(-24,16+i*2.4,.02),(24,16+i*2.4,.02)],.012)
    light('SPOT',(-5.5,6,7),(3.6,12.6,1.5),5200,'#ffe8b8',.5,spot_size=rad(44),spot_blend=.5);light('SPOT',(-9,3,8),(-6.3,9.6,1.5),1500,'#ffe0b8',.4,spot_size=rad(24),spot_blend=.7);light('AREA',(3,5,9),(3.5,12.5,1),700,'#fff0d0',3);light('AREA',(-4,0,12),(0,16,0),1500,'#8fa0e0',8);grad('#6a6f9f','#343c70','#1a2048',.8);cam((0,-4.8,4.3),(.5,13,2.35),28)

# ---------- James ----------
def james():
    """Con sóc bám thân cây, dấu chân đi thành vòng quanh gốc, hồ và núi New Hampshire."""
    G=stone('dat','#a8783f','#7f5a30',.5,1,.6,.06);hf=lambda x,y:.5*(fbm(x/6,y/6,5)-.5)*np.clip((y-3)/6,.1,1)-np.clip((y-21)/5,0,1)*2;grid('dat',-45,45,-5,32,200,160,hf,G);z=dropf(hf);W=water('ho','#4a7f9a',.06,.4,.12);box(300,120,.2,W,(0,80,-1.1),bev=0)
    mountain(7,105,-1,34,23,snowy('nui','#6f7488','#c8c4cc',15,.25),4);mountain(-24,120,-1,46,18,mat('nui2','#7f8ca8',1),9)
    bk=stone('vo','#7a5436','#4a3020',1.6,1,1,.14);X,Y=.9,10.6
    obj('than',lathe('than',smoothprof([(1.5,-.2),(1.05,.5),(.86,2),(.8,5),(.72,9)],8),bk,60,lambda t,h:1+.05*math.sin(9*t+h*.6)+.03*math.sin(17*t-h)),(X,Y,z(X,Y)))
    for a,h,l_ in((.4,5.2,4.5),(2.7,5.8,5),(5.2,6.4,3.6)): tube([(X,Y,h),(X+l_*.5*math.cos(a),Y+l_*.3*math.sin(a),h+.7),(X+l_*math.cos(a),Y+l_*.5*math.sin(a),h+1.0)],.2,bk)
    r=R(5);P=np.array([(X+r.gauss(0,3.6),Y+r.gauss(0,1.8),6.9+r.gauss(0,.75)) for _ in range(7000)])
    for i,c in enumerate(('#d8622a','#e8a03a','#b8382a','#c88a34')): obj('la',leaves('la',P[i::4],.2,mat('la%d'%i,c,.75)))
    Q=[]
    for _ in range(3600):
        a,b=r.uniform(-12,13),r.uniform(3,20)
        if abs(math.hypot(a-X,(b-Y)*1.05)-2.9)<.42: continue
        Q.append((a,b,z(a,b)+.04))
    Q=np.array(Q)
    for i in range(4): obj('ll',leaves('ll',Q[i::4],.17,bpy.data.materials['la%d'%i],.9))
    dk=mat('buoc','#4f3820',1)
    for i in range(26): a=i/26*6.283;q=2.9+(.15 if i%2 else -.15);x,y=X+q*math.cos(a),Y+q*math.sin(a)/1.05;obj('b',lathe('b',sphere(.16,10,.07),dk,14),(x,y,z(x,y)+.05),(0,0,a),(.75,1.5,1))
    f=mat('soc','#b85a2a',.9);w=mat('bung','#f0dcc0',.9);e=obj('soc',None,(X-.78,Y-.42,3.15),(0,rad(4),rad(-38)),1.25)
    o=[obj('s',lathe('s',sphere(.2,14,1.65),f,20),(0,-.14,0)),obj('s',lathe('s',sphere(.15,14,1.05),f,20),(0,-.2,.42)),obj('s',lathe('s',sphere(.12,12,1.7),w,16),(0,-.24,-.02)),tube([(0,-.1,-.28),(-.25,-.25,-.5),(-.5,-.28,-.2),(-.48,-.25,.25),(-.68,-.25,.5)],.14,f)]+[obj('s',lathe('s',[(.05,0),(.01,.14)],f,8),(q*.08,-.18,.54)) for q in(-1,1)]+[ball(q*.07,-.33,.45,.025,mat('mat','#1b1512',.2)) for q in(-1,1)]+[tube([(q*.1,-.1,h),(q*.24,.12,h+.12)],.04,f) for q in(-1,1) for h in(.14,-.2)]
    for q in o: q.parent=e
    tt=mat('leu','#efe2c6',.95);x,y=-5.2,14.6;obj('l',mesh('l',[(-1.9,-1.5,0),(1.9,-1.5,0),(1.9,1.5,0),(-1.9,1.5,0),(0,-1.5,2.5),(0,1.5,2.5)],[(1,2,5,4),(0,4,5,3),(2,3,5)],tt),(x,y,z(x,y)),(0,0,rad(-16)));lamp(x+.2,y-1.0,z(x,y)+.8,140,'#ffb860',.12)
    x,y=-2.9,12.3;flame(x,y,z(x,y),.8,160);hp=mat('cu','#5a3a24',.9);[tube([(x+.7*math.cos(a),y+.7*math.sin(a),z(x,y)+.08),(x-.3*math.cos(a),y-.3*math.sin(a),z(x,y)+.2)],.08,hp) for a in(.3,1.5,2.7,4,5.2)]
    bag=mat('cap','#7a4a2a',.6);x,y=3.9,8.4;box(.95,.4,.7,bag,(x,y,z(x,y)+.35),(0,0,rad(20)),.08);book(x-1.0,y-.2,z(x,y),.9,'#2f4f78',rad(-25),False);obj('mu',lathe('mu',[(.01,.3),(.2,.29),(.23,.06),(.44,.03),(.44,0)],mat('mu','#4a3a30',.8),30),(x,y,z(x,y)+.72))
    sky(22,-60,.3,1,1.4,clouds=(2.3,2.3,0),cover=.45,ctint='#ffdcc0',cst=1.1);sun(24,-60,5,'#ffd8a0',1);haze('#d8d0c8',170,('haze1',));cam((-.4,-.8,3.1),(.35,12,2.95),25)
def idea_james():
    """Lạc trong rừng, vệt đường bò đi, và ngôi nhà sáng đèn ở cuối đường."""
    G=mat('co','#3f5a3c',1);path=lambda y:-3.9+.64*(y-7)+1.1*math.sin((y-7)*.55);yy=np.linspace(-5,46,500);px=np.array([path(v) for v in yy])
    hf=lambda x,y:.5*(fbm(x/5,y/5,5)-.5)*1.2+np.clip((y-17)/10,0,1)*1.5-.16*np.exp(-((x-np.interp(y,yy,px))/.6)**2);grid('dat',-40,40,-5,50,260,240,hf,G);z=dropf(hf);r=R(12)
    D=mat('duong','#c8a070',1);V=[];F=[]
    Y_=np.linspace(4.2,18.9,90)
    for i,y in enumerate(Y_):
        x=path(y);w=.5+.06*math.sin(i*.9);V+=[(x-w,y,z(x-w,y)+.05),(x,y,z(x,y)+.06),(x+w,y,z(x+w,y)+.05)]
    for i in range(len(Y_)-1): F+=[(3*i,3*i+1,3*i+4,3*i+3),(3*i+1,3*i+2,3*i+5,3*i+4)]
    obj('d',mesh('d',V,F,D,True));dk=mat('dau','#6f5234',1)
    for i in range(34): y=4.6+i*.42;x=path(y)+(.16 if i%2 else -.16);[ball(x+q*.055,y,z(x,y)+.08,.06,dk,.25,6) for q in(-1,1)]
    ft=mat('thong','#2f5a48',.95);ft2=mat('thong2','#456f4a',.95);tk=mat('tk','#4a3424',.95);FM=[fir(ft,tk,h,3600) for h in(7,8.5)]+[fir(ft2,tk,h,3600) for h in(6.2,7.8)]
    n=0
    while n<74:
        x,y=r.uniform(-17,19),r.uniform(7.5,33)
        if abs(x-path(min(y,20)))<(1.7 if y<14 else 2.2) or (.9<x<13 and 8.2<y<27) or (abs(x+5.9)<1.6 and y<11): continue
        k=r.randrange(4);s=r.uniform(.75,1.15);a=r.uniform(0,6);[obj('f',q,(x,y,z(x,y)),(0,0,a),(s,s,s)) for q in FM[k]];n+=1
    hx_,hy=path(19.2)+.5,20.6;house(hx_,hy,z(hx_,hy)-.1,3.9,2.8,2.5,'#e8cfa8','#8a3f2f',rad(-12));gl=emis('cs','#ffc468',7)
    for q in(-1.25,1.25): box(.75,.08,.85,gl,(hx_+q*math.cos(rad(-12)),hy-1.45+q*math.sin(rad(-12)),z(hx_,hy)+1.45),(0,0,rad(-12)),0)
    box(.72,.1,1.5,emis('cua','#ffb458',3.5),(hx_-.0,hy-1.47,z(hx_,hy)+.7),(0,0,rad(-12)),0);light('POINT',(hx_-.2,hy-2.6,z(hx_,hy)+1.4),(0,0,0),900,'#ffb050',.4);box(.5,.5,1.3,mat('ok','#7a4a3a',.9),(hx_+1,hy+.2,z(hx_,hy)+4.0),bev=.02);sm=mat('khoi','#d8d0d8',1)
    for i in range(8): ball(hx_+1+.28*i+.1*math.sin(i),hy+.2,z(hx_,hy)+4.95+.48*i,.2+.07*i,sm,.8,12)
    x,y=path(7.2)-.1,7.3;man((x,y,z(x,y)+.05),rad(-28),1.35,'#a8402c','#3a2a1c',True);tube([(x+.42,y+.15,z(x,y)),(x+.5,y+.35,z(x,y)+1.7)],.035,mat('gay','#8a5a34',.8));box(.55,.3,.62,mat('balo','#c89a4a',.8),(x-.14,y-.34,z(x,y)+1.72),(0,0,rad(-28)),.08)
    c=mat('bo','#8a5232',.8);x,y=path(12.8)+2.6,13.2;h=z(x,y);box(1.5,.62,.8,c,(x,y,h+1.05),(0,0,rad(18)),.2);box(.5,.36,.42,c,(x-.95,y-.3,h+1.45),(0,0,rad(18)),.12);[tube([(x+a*.55,y+b*.2+a*.17,h-.05),(x+a*.55,y+b*.2+a*.17,h+.8)],.08,c) for a in(-1,1) for b in(-1,1)];[tube([(x-.95,y-.3+q*.14,h+1.62),(x-.98,y-.3+q*.34,h+1.82)],.035,mat('sung','#f0e2c8',.6)) for q in(-1,1)];box(.5,.64,.35,mat('dom','#f0e2c8',.8),(x+.2,y,h+1.3),(0,0,rad(18)),.12)
    light('SPOT',(-9,-2,10),(path(8),8,1),2600,'#ffdcb0',.6,spot_size=rad(34),spot_blend=.8);light('AREA',(-6,2,13),(0,14,0),1500,'#a8b8f0',9);grad('#f8b080','#8f7aa0','#36447a',1.1);haze('#9a8fa8',75,('cs','cua'));cam((-.6,-4.4,5.0),(1.2,13,2.3),27)

# ---------- Popper ----------
def popper():
    """Cây cời lò trước lò sưởi, những chiếc ghế quay quanh, phòng H3 ở Cambridge."""
    W=mat('tuong','#5f7a70',.9);box(24,.4,12,W,(0,14,6),bev=0);board(-11,11,0,14,0,'#7a4a2c',.55,3);box(24,.18,.5,mat('chan','#efe4cc',.6),(0,13.75,.25),bev=.02)
    M=marble('lo','#e8dcc8','#a8988a',1.2,.3);X=-.9;[box(.8,.9,3.3,M,(X+q*2.0,13.5,1.65),bev=.04) for q in(-1,1)];box(5.4,1.2,.35,M,(X,13.4,3.45),bev=.05);box(3.2,.9,.8,M,(X,13.5,2.95),bev=.03);box(3.3,.1,2.8,mat('den','#14100e',1),(X,13.75,1.4),bev=0);box(5.4,1.5,.14,M,(X,12.5,.07),bev=.03)
    flame(X-.35,13.2,.42,1.15,420);flame(X+.45,13.25,.4,.85,200);cu=mat('cui','#3a241a',1);[tube([(X-1+i*.3,13.1+.1*(i%2),.35),(X+.1+i*.35,13.35,.45)],.13,cu) for i in range(4)];ir=mat('sat','#4a4e58',.35,1);[tube([(X-1.2+i*.48,12.85,.2),(X-1.2+i*.48,12.85,.6)],.03,ir) for i in range(6)];tube([(X-1.25,12.85,.6),(X+1.25,12.85,.6)],.035,ir)
    br=mat('dong','#d8a040',.25,1);P=(.2,8.9,0);e=obj('coi',None,(.55,9.4,1.02),(rad(8),rad(64),rad(12)),1.0);o=[obj('p',lathe('p',[(.01,-2.5),(.045,-2.45),(.05,1.9)],ir,16)),obj('p',lathe('p',smoothprof([(.05,1.85),(.09,1.95),(.06,2.1),(.12,2.3),(.01,2.45)],6),br,24)),tube([(0,0,-2.3),(.3,0,-2.42),(.42,0,-2.2)],.045,ir)]
    for q in o: q.parent=e
    lt=mat('da1','#8a3a24',.35);gr=mat('da2','#2f5a4a',.4);wd=mat('go','#4a2a1a',.4)
    chair((-4.9,10.2,0),rad(118),wd,lt,2,1.55);chair((4.6,10.4,0),rad(-112),wd,gr,2,1.55);chair((3.1,11.9,0),rad(-30),wd,mat('nem','#d0a050',.8),0,1.05)
    for i,(x,y,a) in enumerate(((-6.9,7.6,70),(6.9,7.4,-60),(-2.9,6.6,20))): chair((x,y,0),rad(a+180),wd,mat('n%d'%i,('#b88a4a','#8a6a4a','#a87a4a')[i],.8),0,1.15)
    tp=mat('tham','#a8402f',1);obj('th',lathe('th',[(.01,.03),(3.3,.03),(3.35,0)],tp,64),(.2,9.6,0),(0,0,0),(1.25,.8,1));ring(.2,9.6,.045,2.75,.06,mat('vien','#e8c47a',1),sq=.64)
    for a in np.linspace(0,6.283,20)[:-1]: ball(.2+2.35*1.25*math.cos(a),9.6+2.35*.8*math.sin(a),.03,.09,mat('ht','#26405a',1) if a==0 else bpy.data.materials['ht'],.2,6)
    for i,(x,c) in enumerate(((X-2.2,'#3f6f8c'),(X+2.3,'#c8643a'))): jar(x,13.3,3.63,.75,c)
    obj('dh',lathe('dh',[(.01,.0),(.48,0),(.5,.2),(.01,.21)],wd,40),(X,13.25,4.2),(rad(90),0,0));obj('dm',lathe('dm',[(.01,0),(.4,0)],mat('mt','#fbf4e2',.4),40),(X,13.03,4.2),(rad(90),0,0));tube([(X,13.0,4.2),(X,13.0,4.5)],.025,cu);tube([(X,13.0,4.2),(X+.18,13.0,4.1)],.03,cu);box(.9,.4,.3,wd,(X,13.25,3.75),bev=.03)
    box(3.0,1.2,7.5,mat('ke','#5a3420',.5),(5.9,13.4,3.75),bev=.03);r=R(4)
    for s in range(6):
        x=4.6
        while x<7.1: w=r.uniform(.14,.3);h=r.uniform(.72,.98);c=r.choice(['#8c2f2a','#2f5f6c','#c89a44','#4a6a4a','#7a4a6a','#d8c8a0']);box(w*.94,.5,h,mat('s'+c,c,.7),(x+w/2,12.7,.45+s*1.18+h/2),bev=.01);x+=w
        box(2.7,.7,.08,wd,(5.9,12.75,.42+s*1.18),bev=0)
    light('POINT',(X,12.2,1.1),(0,0,0),620,'#ff8a3a',.4);light('AREA',(-7,3,8),(0,10,1),850,'#b8ccf0',4);light('AREA',(3,4,9),(.5,10,.5),620,'#ffe0b0',3);flat('#5a6070',.45);cam((.2,.2,4.3),(.1,12,2.2),25)
def idea_popper():
    """Một hồ đầy thiên nga trắng, và một con đen."""
    hf=lambda x,y:-.9+2.0*np.clip((np.hypot(x/15,(y-15)/8.3)-1)/.35,0,1)+.35*(fbm(x/4,y/4,5)-.5)*np.clip((np.hypot(x/15,(y-15)/8.3)-.95)*5,0,1)+np.clip((y-28)/16,0,1)*6*fbm(x/11,y/11+2,5);grid('dat',-50,50,-5,62,220,200,hf,mat('co','#6f9a4f',1));z=dropf(hf);W=water('ho','#3f7f92',.05,.8,.22);box(44,28,.1,W,(0,15,-.05),bev=0);r=R(9)
    w=mat('trang','#fbf7ee',.7,Subsurface_Weight=.1);k=mat('den','#1a181d',.45);og=mat('mo','#e8742a',.4);rd=mat('do','#d8302a',.35);bl=mat('mat','#141012',.3)
    def swan(x,y,a,s=1,c=w,up=0):
        e=obj('tn',None,(x,y,-.02),(0,0,a),s);B=og if c==w else rd
        o=[obj('t',lathe('t',sphere(.5,22,.72),c,36,lambda t,h:1+.05*math.sin(6*t)),(0,0,.16),(0,0,0),(1.75,.95,1)),obj('d',lathe('d',[(.01,.75),(.14,.5),(.3,0)],c,20),(-.72,0,.26),(0,rad(-62),0))]
        o+=[obj('c',lathe('c',sphere(.4,16,.62),c,24),(-.12,q*.3,.42),(0,rad(-10),rad(q*6)),(1.6,.42,1)) for q in(-1,1)]
        N_=[(.62,0,.28),(.98,0,.62),(.92,0,1.12),(.80,0,1.5),(.98,0,1.84),(1.2,0,1.78)];o.append(tube(smooth3(N_),.1,c));o.append(obj('h',lathe('h',sphere(.15,14,.85),c,20),(1.2,0,1.77),(0,0,0),(1.25,.85,1)));o.append(obj('m',lathe('m',[(.08,0),(.055,.2),(.01,.36)],B,14),(1.33,0,1.74),(0,rad(100),0)));o+=[ball(1.27,q*.11,1.82,.022,bl) for q in(-1,1)]
        for q in o: q.parent=e
    def smooth3(P):
        out=[];Q=[P[0]]+list(P)+[P[-1]]
        for i in range(1,len(Q)-2):
            for t in np.linspace(0,1,8,endpoint=False): a,b,c,d=[np.array(v) for v in Q[i-1:i+3]];out.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
        return out+[P[-1]]
    S=[(-8.2,13.5,10),(-5.6,11.3,-8),(-6.2,16.2,20),(-3.0,14.0,5),(-3.4,18.3,-12),(-.4,16.6,15),(-.9,11.6,-5),(-9.6,17.4,0),(2.4,19.0,8),(5.6,18.6,170),(8.6,16.6,190),(8.2,20.4,175),(-6.4,20.6,10)]
    for x,y,a in S: swan(x,y,rad(a),r.uniform(1.15,1.35))
    swan(4.9,12.0,rad(168),1.6,k)
    for a in np.linspace(.0,6.28,1)[:0]: pass
    for q in(1.5,2.2,3.0): ring(4.9,12.0,.01,q,.014,mat('gon','#d8eef0',.2) if q==1.5 else bpy.data.materials['gon'],sq=.62)
    p=(5.0,6.3);h=z(*p);man((p[0],p[1],h),rad(42),1.3,'#3f4a6a','#4a3626',False);nb=mat('so','#f6efdc',.8);box(.5,.06,.62,nb,(p[0]-.35,p[1]+.42,h+1.75),(rad(-30),0,rad(42)),.01);p=(6.2,6.9);h=z(*p);lady((*p,h),rad(50),1.2,'#c8643a')
    for i in range(160):
        a=r.uniform(0,6.283);q=r.uniform(.99,1.09);x,y=15*q*math.cos(a),15+8.3*q*math.sin(a)
        if y<8.6 and abs(x)<7.5: continue
        for j in range(4): a_=r.uniform(-.3,.3);tube([(x+j*.1,y,z(x,y)-.1),(x+j*.1+a_*.5,y,z(x,y)+r.uniform(.7,1.5))],.022,mat('say','#8fa04a',.9) if i+j==0 else bpy.data.materials['say'] if 'say' in bpy.data.materials else mat('say','#8fa04a',.9))
    for i in range(20): x=r.uniform(-20,20);y=r.uniform(27,36);tree(x,y,z(x,y)-.2,r.uniform(4,6.5),r.uniform(1.5,2.2),r.choice(['#6f9a44','#8aae50','#4f8448']),5,.22,i,dens=420)
    pl=mat('sung','#5f9a5a',.7)
    for i in range(26): x,y=r.uniform(-11,11),r.uniform(8.6,11);obj('s',lathe('s',[(.01,.02),(.34,.02),(.33,0)],pl,20),(x,y,.01),(0,0,0),(1,.8,1)) if abs(x-4.5)>2 and abs(x+.5)>1.6 and abs(x+5.5)>1.8 else None
    day(30,-50,'#ffe4b4',4.8,.5,.28,'#dfe4dc',240);cam((.3,-4.6,5.0),(.4,13.6,1.25),29)

# ---------- Nussbaum ----------
def nussbaum():
    """Máy khâu bên khung cửa mở, sân nhà ở Ahmedabad sáng nắng."""
    W=mat('tuong','#2f8f9a',.9);bump(W,noise(W,2,6,.6),.1,.02);box(8.6,.5,12,W,(-6.0,14,6),bev=0);box(7,.5,12,W,(7.6,14,6),bev=0);box(5.78,.5,4.6,W,(1.2,14.02,9.4),bev=0);board(-12,12,0,14,0,'#a8603c',1.2,5);fr=mat('khung','#e8a83a',.6)
    [box(.35,.7,7.1,fr,(1.2+q*2.75,13.8,3.5),bev=.03) for q in(-1,1)];box(5.94,.74,.35,fr,(1.2,13.78,7.07),bev=.03)
    G=mat('san','#e0c090',1);box(60,40,.2,G,(0,34,-.1),bev=0);box(30,1,4.6,mat('tg2','#f0d8b0',.95),(0,31,2.3),bev=.05);tree(4.4,26,0,7.5,2.6,'#5f9a44',6,.24,2,dens=1100)
    sr=['#d8305a','#f0a030','#3f7fc0','#7a3f9a'];tube([(-4,24,5.0),(1,24,4.7),(8,24,5.1)],.03,mat('day','#5a4a3a',.9))
    for i,c in enumerate(sr):
        x0=-2.6+i*1.85;V=[];F=[]
        for a in range(21):
            for b in range(13): V.append((x0+a*.08,24+.13*math.sin(a*1.1+i)+.08*math.sin(b*.6),4.78-.24*b))
        for a in range(20):
            for b in range(12): k=a*13+b;F.append((k,k+1,k+14,k+13))
        obj('sari',mesh('sari',V,F,mat('sr'+c,c,.8),True))
    wd=mat('ban','#8a5632',.5);table(-2.1,10.0,0,5.2,2.3,2.1,'#8a5632');top=2.15;bk=mat('den','#17161b',.2);gd=mat('vang','#e0ac44',.25,1);X,Y=-2.2,9.9
    box(2.5,.85,.18,bk,(X,Y,top+.09),bev=.05);box(.5,.55,1.35,bk,(X+.85,Y,top+.8),bev=.14);box(2.0,.42,.42,bk,(X+.0,Y,top+1.4),bev=.14);box(.36,.44,.95,bk,(X-.85,Y,top+1.05),bev=.1);tube([(X-.85,Y,top+.6),(X-.85,Y,top+.2)],.035,ir:=mat('thep','#c0c6cc',.2,1));ring(0,0,0,.5,.07,bk).matrix_world=Matrix.Translation((X+1.28,Y,top+1.2))@Matrix.Rotation(rad(90),4,'Y');[tube([(X+1.28,Y,top+1.2),(X+1.28,Y+.48*math.cos(a),top+1.2+.48*math.sin(a))],.035,bk) for a in np.linspace(0,6.283,6)[:-1]]
    [tube([(X-.75+i*.26,Y-.225,top+1.4+.09*math.sin(i*1.6)),(X-.49+i*.26,Y-.225,top+1.4+.09*math.sin(i*1.6+1.6))],.018,gd) for i in range(5)];obj('chi',lathe('chi',[(.01,0),(.11,0),(.11,.03),(.07,.05),(.07,.25),(.11,.27),(.11,.3),(.01,.3)],mat('chi','#d8305a',.7),20),(X+.3,Y,top+1.6))
    V=[];F=[];n=40;m=26
    for i in range(n+1):
        for j in range(m+1): u,v=i/n,j/m;x=X-3.0+u*2.6;y=Y-1.25+.3+v*1.3;e_=max(0,(-4.72)-x);V.append((max(x,-4.78-.02*math.sin(v*14)) if 1 else x,y,top+.22+.06*math.sin(u*11+v*3)*(1-u)+.03*math.sin(v*17)-max(0,(-4.72)-x)*1.9))
    for i in range(n):
        for j in range(m): k=i*(m+1)+j;F.append((k,k+1,k+m+2,k+m+1))
    obj('vai',mesh('vai',V,F,mat('vai','#e8447a',.8),True));[tube([(-4.8+i*.3,9.0+.02,top+.3),(-4.66+i*.3,9.0,top+.3)],.03,gd) for i in range(7)]
    for i,c in enumerate(('#f0b03a','#3f7fc0','#5f9a4a','#f4ead2')): box(1.15-.05*i,.85,.18,mat('xv'+c,c,.9),(-.35+.03*i,10.35,top+.09+i*.18),(0,0,rad(4*i-5)),.05)
    book(.0,9.25,top,.95,'#3a5a7a',rad(14));chair((-2.2,7.5,0),rad(180),wd,mat('nem','#f0b03a',.8),4,1.5);put((5.7,11.6,0),0,[obj('b',lathe('b',smoothprof([(.01,0),(.5,0),(.85,.7),(.7,1.5),(.5,1.75),(.6,1.9)],8),mat('dg','#c8682f',.6),44)),obj('b',lathe('b',[(.01,1.9),(.62,1.9),(.5,2.1),(.01,2.2)],mat('dgn','#a84f24',.6),30))],1.0);put((4.6,11.0,0),0,[obj('b',lathe('b',smoothprof([(.01,0),(.34,0),(.55,.45),(.4,.95),(.46,1.1),(.4,1.1)],8),mat('dongl','#d89a50',.25,1),40))])
    mg=mat('cuc','#f08a24',.8);[ball(-1.55+5.5*t,13.35,6.75-1.0*math.sin(math.pi*((t*3)%1)),.13,mg if i%2 else gd,1,8) for i,t in enumerate(np.linspace(0,1,54))]
    P=emis('tr','#fff4d8',0) if 0 else None;light('SUN',(4,40,26),(-1.5,9,0),5.5,'#ffe2ac',1);light('AREA',(-6,2,8),(-2,10,2),620,'#ffe6c8',4);light('AREA',(1.2,15.2,4.2),(-.5,9,1.5),520,'#fff0d0',4);sky(50,15,.35,1,1.0,clouds=(2.2,2.2,0),cover=.35,cst=1.2);cam((.4,.9,4.0),(-.15,12,2.9),25)
def idea_nussbaum():
    """Một toà nhà, hai lối vào: bậc thềm và dốc thoải. Mười ô cửa màu đang mở."""
    G=mat('san','#e6d2b0',.9);box(90,60,.2,G,(0,25,-.1),bev=0);S=marble('da','#f4ecdd','#cdbda6',1.0,.5);Hh=1.5
    box(22,8,Hh,S,(0,20,Hh/2),bev=.04)
    for i in range(5): box(5.6,.55,Hh*(i+1)/6,S,(-5.6,13.6+i*.5,Hh*(i+1)/12),bev=.02)
    V=[(2.0,12.6,0),(4.4,12.6,0)];X0,X1=1.2,10.6;yr=15.0
    obj('doc',mesh('doc',[(X0,yr-1.9,0),(X1,yr-1.9,Hh),(X1,yr+1,Hh),(X0,yr+1,0),(X1,yr-1.9,0),(X1,yr+1,0)],[(0,1,2,3),(0,4,1),(4,5,2,1),(3,2,5)],mat('ramp','#f2c25a',.8)));rl=mat('lan','#3f6f8c',.3,.6)
    for q in(-1.8,): tube([(X0+.2,yr+q,1.0),(X1,yr+q,Hh+1.0)],.06,rl);[tube([(X0+.3+t*(X1-X0-.4),yr+q,t*Hh),(X0+.3+t*(X1-X0-.4),yr+q,t*Hh+1.02)],.045,rl) for t in np.linspace(0,1,7)]
    box(3.4,2.9,Hh,S,(X1+1.68,yr-.45,Hh/2),bev=.03);Wl=mat('tg','#fbf3e4',.95);box(23,1,8.6,Wl,(0,23.4,Hh+4.3),bev=.05);box(24,1.8,.5,S,(0,23.2,Hh+8.8),bev=.05)
    C=['#d8452f','#f0a63a','#4f8fc0','#6fa84f','#c8609a','#3f9a92','#e87a4a','#7a68b0','#e0c040','#3f6fa8']
    for i,c in enumerate(C):
        x=-9.0+(i%5)*4.5;zz=Hh+(.0 if i<5 else 4.3);h=3.0 if i<5 else 2.6
        box(2.0,.12,h,emis('sang%d'%i,'#fff0c8',1.5),(x,22.88,zz+h/2),bev=0);fr=mat('k'+c,c,.6);[box(.2,.3,h+.2,fr,(x+q*1.1,22.8,zz+h/2+.1),bev=.03) for q in(-1,1)];box(2.4,.3,.22,fr,(x,22.8,zz+h+.1),bev=.03);box(1.0,.1,h-.1,fr,(x-1.55,22.45,zz+h/2),(0,0,rad(58)),.02)
        if i>4: box(2.6,1.0,.14,S,(x,22.5,zz-.06),bev=.03);tube([(x-1.3,22.05,zz+.8),(x+1.3,22.05,zz+.8)],.04,rl);[tube([(x+u*.43,22.05,zz),(x+u*.43,22.05,zz+.8)],.03,rl) for u in range(-3,4)]
    def wheel(loc,rot,c,s=1,hair='#3a2418',up=0):
        st=mat('xl','#3a4048',.3,.8);e=obj('xe',None,loc,(0,up,rot),s);p=robe((0,0,.28),0,1.0,c,None,hair,False,'tu',arm=(.34,.2,.78),sit=True);o=[p]
        for q in(-1,1):
            w_=ring(0,0,0,.42,.035,st,n=40);w_.rotation_euler=(0,rad(90),0);w_.location=(q*.4,-.06,.43);o.append(w_)
            for a in np.linspace(0,math.pi,5)[:-1]: t=tube([(q*.4,-.06+.4*math.cos(a),.43+.4*math.sin(a)),(q*.4,-.06-.4*math.cos(a),.43-.4*math.sin(a))],.01,st);o.append(t)
        o+=[box(.66,.6,.08,st,(0,.05,.62),bev=.02),box(.66,.06,.75,mat('lung','#2f5f8c',.8),(0,-.3,1.0),bev=.03)]
        for q in o: q.parent=e
        return e
    wheel((-5.0,11.0,0),rad(-4),'#d8452f',1.45);t=(5.9-X0)/(X1-X0);wheel((6.0,yr-.5,Hh*t+.03),rad(-90),'#3f7fa8',1.4,'#1f1814',0)
    man((-7.4,15.1,.95),rad(0),1.25,'#4f6a5a');lady((-3.6,10.4,0),rad(40),1.25,'#7a68b0',arm=(-.1,.45,1.35))
    for i,(x,y,k) in enumerate(((-1.2,18.4,0),(.8,18.2,1),(4.4,19.4,0),(-8.8,19.2,1),(9.6,18.6,0))): (lady if k else man)((x,y,Hh),rad((160,200,175,150,190)[i]),1.15,C[(i*3+1)%10])
    toy('#c89a5a',(2.9,18.8,Hh),.55,rad(70),.17)
    for x,y in((-13.5,19),(14.6,18),(-14.5,25),(16,24)): tree(x,y,0,6.5,2.0,'#7aa84f',5,.2,int(x+20),dens=900)
    for i in range(5): obj('ch',lathe('ch',smoothprof([(.01,0),(.35,0),(.5,.6),(.45,.65)],5),mat('chau','#c8643a',.8),24),(-11.3,12+i*2.2,0));tree(-11.3,12+i*2.2,.5,1.5,.5,'#5f9a4a',4,.1,i,dens=260)
    day(38,-42,'#ffe8bc',4.6,.5,.3,'#e8e0d4',300);cam((.2,-4.4,6.0),(.3,17,3.15),27)
E={'popper':.3,'maimonides':.6,'nussbaum':.2,'idea_james':.35,'idea_berkeley':.35}
if __name__=='__main__':
    for a in sys.argv[4:]:
        reset();t=time.time();globals()[a]();render(f"{HERE}/out/{a.replace('_','-')}.png",int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),E.get(a,0),bounces=8);print('DONE',a,round(time.time()-t),flush=True)
