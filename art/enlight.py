"""Cảnh thời Khai sáng. Cách dùng: python enlight.py RỘNG CAO SỐ_MẪU tên_cảnh ..."""
import sys,time
from baroque import *
def enlight():
    G=stone('co','#7f9a52','#56713a',.06,.95,.5,.3);hf=lambda x,y:3*(fbm(x/50+3,y/50,5)-.5)*np.clip((np.hypot(x-12,y-50)-34)/20,0,1)+np.clip((y-120)/80,0,1)*16*fbm(x/70,y/70+2,5)
    grid('g',-200,240,-20,320,420,340,hf,G);d=dropf(hf);S=stone('vôi','#efe6d4','#cbbfa8',.4,.85,.2,.02)
    # lối đi sỏi, hàng cây cắt tỉa
    obj('loi',mesh('loi',[(9,-10,.04),(15,-10,.04),(15,60,.04),(9,60,.04)],[(0,1,2,3)],stone('soi','#e4d6b8','#c9b790',2,.95,.4,.02)));hd=mat('hang','#40602f',.8);cy=cypress(hd)
    for i in range(7):
        for q in(6.6,17.4): y=6+i*7.5;obj('cy',cy,(q,y,d(q,y)),(0,0,i),.6);box(1.4,5,.7,hd,(q,y+3.7,d(q,y+3.7)+.35),bev=.08)
    # điện tròn tân cổ điển
    X,Y=12,66
    for i in range(4): obj('b',lathe('b',[(12.4-i*.7,i*.4),(12.4-i*.7,i*.4+.4),(.01,i*.4+.4)],S,96),(X,Y,0))
    C=doric(8.5,.62,S)
    for i in range(18): a=i*math.pi/9;put_col(C,(X+8.6*math.cos(a),Y+8.6*math.sin(a),1.6),8.5,.62,S)
    obj('tuong',lathe('t',[(6.4,1.6),(6.4,10.2)],S,96),(X,Y,0));obj('dm',lathe('dm',[(9.6,10.2),(9.6,11.6),(10,11.7),(10,12.1),(8.2,12.3),(8.2,13.4),(7.4,13.5)]+[(7.4*math.cos(t),13.5+6.4*math.sin(t)) for t in np.linspace(0,1.45,18)]+[(.9,20),(.9,21),(.5,21.6),(.01,22.3)],S,96),(X,Y,0));box(2.6,.2,5,mat('cua','#2b2a2c',.5),(X,Y-6.45,4.1),bev=0)
    # khinh khí cầu xanh vàng
    bl=(.05,.16,.42);go=(.78,.50,.10);cr=(.93,.87,.72);rd=(.62,.10,.08);n1,n2=150,240;im=np.zeros((n1*2,n2*4,3),np.float32);hh,ww=im.shape[:2]
    for j in range(hh):
        v=j/hh
        for i in range(ww):
            u=i/ww;a=(u*16)%1-.5;c=bl
            if .10<v<.125 or .30<v<.315 or .70<v<.715 or .865<v<.88: c=go
            elif .125<=v<.30: c=go if (abs(a)*.9+abs((v-.212)/.085)*.35<.36) else bl
            elif .315<=v<.70:
                f=((u*8)%1-.5)*2;r=math.hypot(f*.95,(v-.52)/.165);k=math.atan2((v-.52)/.165,f*.95)
                c=rd if r<.16 else go if r<.34 else cr if r<.40 else (go if r<.72+.14*math.cos(k*16) and r>.44 else bl)
            elif .715<=v<.865: w=.79+.045*math.cos(u*16*2*math.pi);c=rd if v>w+.02 else go if v>w-.006 else bl
            elif v>=.88: c=go if (u*32)%1<.5 else bl
            im[j,i]=c
    from PIL import Image as I_;I_.fromarray((np.clip(im,0,1)**(1/2.2)*255).astype('uint8')).save(f'{HERE}/out/_bong.png')
    m=mat('bong','#ffffff',.55,Sheen_Weight=.3);ti=N(m,'ShaderNodeTexImage');ti.image=bpy.data.images.load(f'{HERE}/out/_bong.png');m.node_tree.links.new(ti.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
    V=[];F=[];U=[]
    for j in range(61):
        t=j/60;ph=math.pi*(.03+.90*t);r=8.2*math.sin(ph)**(.92)*(1 if t<.55 else 1-.10*((t-.55)/.45)**2);z=8.8*math.cos(ph)
        for i in range(129): a=2*math.pi*i/128;rr_=r*(1+.018*abs(math.cos(a*16)));V.append((rr_*math.cos(a),rr_*math.sin(a),z));U.append((i/128,t))
    for j in range(60):
        for i in range(128): k=j*129+i;F.append((k,k+129,k+130,k+1))
    me=mesh('bg',V,F,m,True);uv=me.uv_layers.new(name='U');li=np.zeros(len(me.loops),int);me.loops.foreach_get('vertex_index',li);uv.data.foreach_set('uv',np.array(U)[li].ravel())
    bx,by,bz=3.5,36,21.5;obj('bong',me,(bx,by,bz));B=mat('gio','#a8793f',.8);gd=mat('gdl','#c8963c',.4,.6);rb=mat('bt','#24407c',.8)
    obj('gio',lathe('gio',[(2.3,0),(2.5,1.5),(2.6,1.55),(2.6,1.7),(2.3,1.7),(2.1,.1),(.01,.1)],gd,48),(bx,by,bz-13.4))
    for i in range(16): a=i*math.pi/8;tube([(bx+2.5*math.cos(a),by+2.5*math.sin(a),bz-11.7),(bx+2.0*math.cos(a),by+2.0*math.sin(a),bz-8.6)],.035,B)
    for i in range(16):
        a0=i*math.pi/8;pts=[(bx+(2.62)*math.cos(a0+t*math.pi/8),by+2.62*math.sin(a0+t*math.pi/8),bz-11.8-.5*math.sin(math.pi*t)) for t in np.linspace(0,1,8)];tube(pts,.09,rb)
    P_=lathe('ng',smoothprof([(.01,0),(.3,0),(.25,.7),(.14,1.0),(.17,1.15),(.17,1.3),(.01,1.42)],5),mat('ng','#3c3a52',.8),14)
    for a in(.6,3.6): obj('n',P_,(bx+1.3*math.cos(a),by+1.3*math.sin(a),bz-12.6),(0,0,0),1.3)
    for i in range(46): x=random.choice([random.gauss(3,3.6),random.gauss(21.5,2.5)]);y=random.uniform(14,46);o=P_.copy();o.materials.clear();o.materials.append(mat('v%d'%i,random.choice(['#7c2f33','#31466e','#d9cdb0','#4e5a3a','#8a6a3c','#2e2a30']),.85));obj('ng',o,(x,y,d(x,y)),(0,0,i),random.uniform(1.1,1.3))
    O=olive(mat('la','#54713a',.7),mat('th','#4a382a',.9),8000,2.4,'o')
    for i in range(90):
        x=random.uniform(-90,120);y=random.uniform(40,170)
        if math.hypot(x-X,y-Y)>26 and abs(x-4)>11: [obj('o',o,(x,y,d(x,y)-.2),(0,0,i),random.uniform(1.4,2.4)) for o in O]
    sky(24,-70,.26,1,1.4,clouds=(1.9,2.6,0),cover=.44,cst=1.3);sun(26,-62,7,'#ffe0b4',1);haze('#cfd6dc',520);cam((-1,-14,5.2),(.4,30,13.4),25)
def voltaire():
    G=stone('dat','#5e4128','#3c2817',.9,.98,1.0,.18);Gs=stone('co','#7c9448','#566f30',.1,.95,.5,.2);rows=lambda x,y:np.where((x>1.0)&(x<12)&(y>-1)&(y<13),.14*np.cos((x-1.9)*2*np.pi/1.55)**2+.05*fbm(x*3,y*3),0)
    hf=lambda x,y:rows(x,y)+np.clip((y-34)/120,0,1)**1.3*-6+.35*(fbm(x/14,y/14,4)-.5)*np.clip((y-15)/10,0,1);grid('g',-60,70,-8,150,560,460,hf,Gs);d=dropf(hf);o=grid('dat',1.0,12,-1,13,330,300,lambda x,y:rows(x,y)+.03,G)
    lv=mat('bcai','#6f9a4a',.55);lv2=mat('bcai2','#9aaf5a',.55);tm=mat('ct','#4f7a34',.6)
    def cab(loc,s,m):
        V=[];F=[]
        for r in range(4):
            for q in range(6+r):
                a=q*2*math.pi/(6+r)+r*.5;t0=.10+.11*r;k=len(V)
                for u in np.linspace(0,1,6):
                    for w in np.linspace(-1,1,5):
                        rd_=t0+.26*math.sin(u*1.5)*(.5+r*.22);z=.10+.34*(1-r*.22)*math.sin(u*1.9)+.03*w*w+.018*math.sin(w*9+u*7);aa=a+w*(.48-.05*r)*math.sin(.35+u*2.4);V.append((rd_*math.cos(aa),rd_*math.sin(aa),z))
                for i in range(5):
                    for j in range(4): F.append((k+i*5+j,k+i*5+j+1,k+(i+1)*5+j+1,k+(i+1)*5+j))
        return obj('cab',mesh('cab',V,F,m,True),loc,(0,0,random.random()*6),s)
    A=cab((0,0,-9),1,lv);B_=cab((0,0,-9),1,lv2)
    for c in range(7):
        x=1.9+c*1.55
        for j in range(15):
            y=-.5+j*.92
            if c==1 and j<4 : continue
            o=obj('c',(A if c%3 else B_).data,(x+random.gauss(0,.05),y+random.gauss(0,.05),d(x,y)+.02),(0,0,random.random()*6),random.uniform(.85,1.15))
    # xẻng cắm trong luống, giỏ rau, mũ rơm
    w=wood('can','#5a3a20','#a8794a',(1,1,6));mt=mat('sat','#4a4a4e',.35,1);x,y=3.45,.6;e=obj('x',None,(x,y,d(x,y)),(rad(-6),rad(10),.3));o=obj('can',lathe('can',[(.035,.45),(.032,1.9),(.01,1.92)],w,20));o.parent=e;o=obj('tay',lathe('tay',[(.01,-.17),(.035,-.17),(.035,.17),(.01,.17)],w,16),(0,0,1.92),(0,rad(90),0));o.parent=e;o=box(.34,.03,.62,mt,(0,0,.22),bev=.01);o.parent=e;o=obj('co',lathe('co',[(.05,.4),(.045,.75)],mt,16));o.parent=e
    st=mat('rom','#d9b56a',.85);bump(st,noise(st,30,3,.5,'Object',(1,1,6)),.6,.02);o=obj('mu',lathe('mu',smoothprof([(.62,.0),(.5,.02),(.27,.05),(.25,.2),(.2,.3),(.01,.33)],8),st,64));o.location=(x+.02,y-.02,d(x,y)+1.86);o.rotation_euler=(rad(-14),rad(16),0);o.scale=(.8,.8,.8)
    bk=mat('gio','#9a6a34',.85);bump(bk,noise(bk,22,2,.5,'Object',(1,1,3)),.9,.03);gx,gy=4.72,-.3;obj('g',lathe('g',smoothprof([(.34,0),(.44,.2),(.48,.36)],6)+[(.5,.4),(.46,.42),(.40,.2),(.3,.04)],bk,48),(gx,gy,d(gx,gy)+.1));tube([(gx+.47*math.cos(t),gy,d(gx,gy)+.5+.5*math.sin(t)) for t in np.linspace(0,math.pi,20)],.025,bk)
    for i in range(9): a=i*2.4;obj('tao',lathe('tao',smoothprof([(.01,.02),(.06,0),(.11,.08),(.08,.17),(.01,.15)],6),mat('tao%d'%(i%2),['#b5362a','#d9a23a'][i%2],.35),24),(gx+.25*math.cos(a)*(i/9)**.5*1.2,gy+.25*math.sin(a)*(i/9)**.5*1.2,d(gx,gy)+.42))
    # nhà Ferney và dãy núi
    Wl=stone('tg','#efe3c9','#cdbd9c',.4,.9,.2,.02);rf=mat('mai','#5a6068',.7);sh=mat('cs','#5f7f8c',.6);X,Y=16,44;z=d(X,Y)
    def house(cx,wd,h,dd):
        box(wd,dd,h,Wl,(cx,Y,z+h/2),bev=.03);s=wd/2+.5;t=dd/2+.5;obj('m',mesh('m',[(cx-s,Y-t,z+h),(cx+s,Y-t,z+h),(cx+s,Y+t,z+h),(cx-s,Y+t,z+h),(cx-s+t*.8,Y,z+h+3.2),(cx+s-t*.8,Y,z+h+3.2)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],rf));n=int(wd//2.6)
        for i in range(n):
            for zz in(1.9,5.2)[:1 if h<5 else 2]: px=cx-wd/2+(i+.5)*wd/n;box(.95,.1,1.9,mat('kn','#26303a',.15),(px,Y-dd/2,z+zz),bev=0);[box(.45,.08,1.9,sh,(px+q*.75,Y-dd/2-.06,z+zz),bev=.01) for q in(-1,1)]
    house(X,15,7.2,9);house(X-10.5,7,4.2,7);house(X+10.5,7,4.2,7)
    for q in(-4,4): box(1,1,2.4,Wl,(X+q,Y,z+10.6),bev=.04)
    O=olive(mat('la','#5d7a3a',.7),mat('th','#4a382a',.9),9000,2.4,'o')
    for i in range(46):
        x=random.uniform(-45,60);y=random.uniform(28,100)
        if abs(x-X)>17 or y>54: [obj('o',o,(x,y,d(x,y)-.2),(0,0,i),random.uniform(1.3,2.3)) for o in O]
    Mt=stone('nui','#8ea0b8','#6b7c98',.01,.95,.3,2);o=grid('nui',-700,800,380,900,300,100,lambda x,y:-20+np.clip((y-380)/250,0,1)*120*fbm(x/190+5,y/190+1,6,True)**1.5+np.clip((y-380)/250,0,1)*20,Mt)
    sky(20,-80,.26,1,1.5,clouds=(3.4,1.2,0),cover=.5,cst=1.3);sun(23,-75,7,'#ffd9a4',1);haze('#cdd6de',900);cam((-.9,-5.6,2.25),(1.65,4,1.55),26)
def hume():
    F=wood('san','#22140c','#5a3820',(.5,4,4),.4);box(30,24,.2,F,(0,0,-.1),bev=0);W=stone('tuong','#3d5a52','#2c453f',.5,.95,.2,.02);box(30,.4,9,W,(0,7.5,4.5),bev=0);pn=mat('go0','#2c1a10',.45);box(30,.12,1.6,pn,(0,7.25,.8),bev=.02)
    w=wood('ban','#3a1a0e','#7c3a1c',(5,.5,5),.25);ft=mat('ni','#1f6a48',.95,Sheen_Weight=.5);bump(ft,noise(ft,160,2,.5),.25,.004);X,Y=3.0,2.0;L,D=7.2,3.8;box(L,D,.14,ft,(X,Y,1.72),bev=0)
    for q in(-1,1): box(L+.6,.32,.34,w,(X,Y+q*(D/2+.13),1.80),bev=.06);box(.32,D,.34,w,(X+q*(L/2+.13),Y,1.80),bev=.06);box(L,.1,.13,ft,(X,Y+q*(D/2-.06),1.86),bev=.03);box(.1,D,.13,ft,(X+q*(L/2-.06),Y,1.86),bev=.03)
    box(L+.3,D+.3,.5,w,(X,Y,1.42),bev=.04)
    for p in(-1,0,1):
        for q in(-1,1): obj('ch',lathe('ch',smoothprof([(.14,0),(.17,.1),(.1,.3),(.2,.7),(.15,1.0),(.2,1.2)],6),w,24),(X+p*(L/2-.25),Y+q*(D/2-.2),0))
    iv=mat('nga','#f4e8cc',.08,Coat_Weight=1,Subsurface_Weight=.15);rb=mat('do','#b5231c',.06,Coat_Weight=1);R=.17
    def ball(x,y,m): obj('bi',lathe('bi',sphere(R,32),m,48),(x,y,1.79+R))
    # vệt chuyển động: bi trắng lăn tới bi đỏ, rồi bi đỏ đi tiếp
    for i in range(6):
        m=mat('ma%d'%i,'#f4e8cc',.4);m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.05+.05*i;ball(1.05+i*.27,.72+i*.155,m)
    ball(2.75,1.70,iv);ball(3.05,1.86,rb)
    for i in range(5):
        m=mat('mb%d'%i,'#b5231c',.4);m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.24-.045*i;ball(3.42+i*.36,2.05+i*.19,m)
    ball(4.9,1.05,iv)
    cu=wood('co','#c08a4a','#e0b878',(8,8,.6),.25);p0=Vector((.95,.66,1.98));dr=Vector((-1,-.57,.10)).normalized();c=lathe('cue',[(.01,0),(.028,0),(.03,.02),(.06,3.6),(.01,3.62)],cu,20);obj('cue',c,p0,dr.to_track_quat('Z','Y').to_euler())
    # đèn treo ba chụp
    B=mat('dong','#b98a3c',.25,1);tube([(X-2.4,Y,5.0),(X+2.4,Y,5.0)],.05,B);tube([(X,Y,5),(X,Y,9)],.03,B);gs=mat('chup','#1d5a42',.25,Coat_Weight=1)
    for q in(-2,0,2): obj('cp',lathe('cp',[(.12,.5),(.2,.48),(.72,.0),(.70,0),(.19,.44)],gs,48),(X+q,Y,4.3));obj('b',lathe('b',sphere(.13,14),emis('den',"#ffdf9c",26),20),(X+q,Y,4.42));light('SPOT',(X+q,Y,4.24),(X+q,Y,0),950,'#ffdca0',spot_size=rad(115),spot_blend=.5,shadow_soft_size=.12)
    books((-1.3,6.7,1.66),3);
    for i in range(3): fr=mat('kh','#a87f34',.35,1);box(1.9,.1,1.4,fr,(-2.2+i*3.4,7.22,4.2),bev=.04);pt=mat('tr%d'%i,'#3a4a3c',.5);o=noise(pt,1.4,8);pt.node_tree.links.new(ramp(pt,o,[(.35,'#22302c'),(.55,'#6a6a44'),(.75,'#c8b078')]),pt.node_tree.nodes['Principled BSDF'].inputs['Base Color']);box(1.6,.1,1.1,pt,(-2.2+i*3.4,7.16,4.2),bev=0)
    flat('#1c2a33',.3);light('AREA',(-4,-5,5),(2,1,1),260,'#9fb8d0',3);light('AREA',(2,5.5,6.5),(2,7.5,3.5),160,'#ffd9a0',2);haze('#1a2420',60,('den',));cam((-1.35,-5.0,4.35),(1.15,1.7,2.05),27,4.5,7)
def rousseau():
    sea(mat('ho','#2f5d5a',.04),900,0,.5,.10);G=stone('co','#6f8a3c','#4a6328',.15,.95,.6,.2);X,Y=10,34
    isl=lambda x,y:2.0*np.sqrt(np.clip(1-((x-X)/13)**2-((y-Y)/8)**2,0,1))-.35+.12*fbm(x,y);grid('dao',X-15,X+15,Y-10,Y+10,160,110,isl,G);d=dropf(isl)
    lm=mat('labd','#8a9f46',.6);lm2=mat('labd2','#b0a040',.6);tm=stone('thanb','#b8b09a','#7c745e',1,.9,.5,.04)
    def poplar(loc,h,i):
        pts=[]
        for k in range(5200): u=random.random()**.85;z=h*(.12+.88*u);r=h*.085*math.sin(math.pi*min(1,u*.93+.07))**.7*math.sqrt(random.random())*(1+.25*math.sin(z*2.3+i));a=random.random()*6.28;pts.append((r*math.cos(a),r*math.sin(a),z))
        obj('bd',leaves('bd',pts,.24,lm if i%3 else lm2,.5),loc);tube([(loc[0],loc[1],loc[2]-.3),(loc[0],loc[1],loc[2]+h*.8)],.14,tm)
    for i in range(13): a=i*2*math.pi/13+.2;x=X+8.6*math.cos(a);y=Y+5*math.sin(a);poplar((x,y,d(x,y)),random.uniform(12.5,16.5),i)
    S=stone('da','#ece4d2','#c4b89e',.5,.8,.25,.02);z=d(X,Y-1);box(3.9,2.0,.35,S,(X,Y-1,z+.1),bev=.04);box(3.3,1.5,1.5,S,(X,Y-1,z+1),bev=.03);box(3.7,1.8,.2,S,(X,Y-1,z+1.85),bev=.04);obj('np',mesh('np',[(X-1.85,Y-1.9,z+1.95),(X+1.85,Y-1.9,z+1.95),(X+1.85,Y-.1,z+1.95),(X-1.85,Y-.1,z+1.95),(X-1.85,Y-1,z+2.5),(X+1.85,Y-1,z+2.5)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],S));box(2.5,.06,.9,stone('phu','#d8cdb6','#a89c84',2,.9,1,.06),(X,Y-1.77,z+1),bev=.01)
    sh=lambda x,y:-.9+np.clip((y-62-5*np.sin(x/17))/26,0,1)*9+2.0*(fbm(x/16,y/16,5)-.5);grid('bo',-140,170,55,150,300,110,sh,G);ds=dropf(sh);lt=[mat('lt%d'%i,c,.7) for i,c in enumerate(['#4f6e33','#6b7f38','#a8863a','#3f5c34'])];tk=mat('th','#4a382a',.9);Os=[olive(l,tk,7000,2.4,'o%d'%i) for i,l in enumerate(lt)]
    for i in range(210):
        x=random.uniform(-110,140);y=random.uniform(66,120)
        for o in random.choice(Os): obj('o',o,(x,y,ds(x,y)-.3),(0,0,i),random.uniform(1.7,3.2))
    # thuyền con và bến gỗ, mũ cùng sách trên bến
    w=wood('van','#4a3420','#8f6d48',(4,.5,4),.6);e=obj('tc',None,(1.9,10.0,.16),(0,0,rad(24)),1.25);V=[];F=[];n,q=26,12
    for i in range(n+1):
        t=i/n;xx=-2.2+4.4*t;wd=.74*math.sin(math.pi*(.04+.92*t))**.6;top=.5+.22*(2*t-1)**4+.1*(2*t-1)**2
        for j in range(q+1): a=math.pi*j/q;V.append((xx,-wd*math.cos(a),top-(top+.1)*math.sin(a)**.7))
    for i in range(n):
        for j in range(q): k=i*(q+1)+j;F.append((k,k+1,k+q+2,k+q+1))
    o=obj('v',mesh('v',V,F,w,True));o.parent=e;so=o.modifiers.new('s','SOLIDIFY');so.thickness=.05
    for xx in(-.9,.6): o=box(.3,1.25,.05,w,(xx,0,.38),bev=.01);o.parent=e
    for s in(-1,1): o=obj('mc',lathe('mc',[(.03,0),(.025,2.0),(.09,2.15),(.08,2.7),(.01,2.75)],w,12),(0,s*.3,.5),(0,rad(82),s*.55));o.parent=e
    for i in range(15): box(.27,1.9,.07,w,(4.2+i*.29,4.6,.55),(0,0,random.gauss(0,.012)),.01)
    for x in(4.1,6.2,8.3):
        for yy in(3.75,5.45): obj('cc',lathe('cc',[(.09,-1.5),(.09,1.05),(.01,1.08)],w,14),(x,yy,0))
    codex((5.1,4.5,.6),.3,.62);hm=mat('mu','#2e261f',.8);obj('mu',lathe('mu',smoothprof([(.5,.03),(.44,0),(.25,.03),(.23,.24),(.15,.3),(.01,.31)],8),hm,48),(6.2,4.8,.59))
    rs=mat('lau','#7f8f45',.8)
    for i in range(420): x,y=random.choice([(-3.5,7),(9.5,8.5),(-7,13)]);x+=random.gauss(0,1.3);y+=random.gauss(0,.8);h=random.uniform(.8,2);tube([(x,y,-.1),(x+random.gauss(0,.08),y,h*.6),(x+random.gauss(0,.3),y+random.gauss(0,.2),h)],.012,rs)
    sky(13,-60,.24,1,2,clouds=(.8,3.3,0),cover=.46,ctint='#ffd2a2',cst=1.35);sun(17,-66,7,'#ffc98c',1);haze('#d9c8a6',230);cam((-2.2,-4.4,3.1),(2.6,20,4.9),26)
def kant():
    C=stone('dalat','#4c5166','#343a50',1.2,.7,.9,.12);hz=lambda x,y:.07*(fbm(x*2.2,y*2.2,3)-.5);grid('dg',-9,12,-9,60,260,420,hz,C);Gs=mat('n','#1a2238',.9);obj('n',mesh('n',[(-300,-60,-1.5),(300,-60,-1.5),(300,900,-1.5),(-300,900,-1.5)],[(0,1,2,3)],mat('nc','#101c38',.05)))
    S=stone('lc','#767b90','#555b74',.8,.9,.4,.06)
    for x in(-4.2,8.6): box(.5,70,1.15,S,(x,25,.55),bev=.05);box(.7,70,.18,S,(x,25,1.2),bev=.04)
    ir=mat('satden','#14161f',.5,.8);gw=emis('denlong','#ffc266',22)
    def lamp_(x,y,s=1,pw=260):
        obj('cot',lathe('c',smoothprof([(.2,0),(.16,.2),(.07,.5),(.055,3.4),(.1,3.5)],6),ir,20),(x,y,1.2*(0)),(0,0,0),s);e=obj('e',None,(x,y,3.5*s),(0,0,.4),s)
        o=obj('kn',lathe('kn',[(.15,0),(.27,.62)],emis('kinhd','#ffb04a',2.2),4,smooth=False));o.parent=e;o=obj('ng',lathe('ng',sphere(.075,10,1.7),gw,12),(0,0,.25));o.parent=e;o=obj('nap',lathe('nap',[(.34,.62),(.1,.86),(.06,.95),(.01,1.05)],ir,4,smooth=False));o.parent=e;light('POINT',(x-.05,y-.75,3.5*s),(0,0,0),pw,'#ffb765',.2)
    lamp_(4.9,2.6,1,700);
    for i in range(1,6): lamp_(8.2,2.6+i*8.5,.95,160);lamp_(-3.8,2.6+i*8.5-3,.95,160)
    # người đi dạo đúng giờ, gậy và áo choàng dài
    ck=mat('ao','#1a1c28',.85);e=obj('ng',None,(3.35,5.2,0),(0,0,rad(-14)),1.12)
    for o in [obj('ao',lathe('ao',smoothprof([(.01,.12),(.36,.12),(.33,.5),(.24,.98),(.27,1.28),(.17,1.44),(.07,1.5)],8),ck,48,lambda t,z:1+(.09*math.sin(7*t) if z<.9 else 0))),obj('ch1',lathe('c1',[(.05,0),(.06,.5)],mat('vo','#c9c4b4',.8),16),(-.1,0,0)),obj('ch2',lathe('c2',[(.05,0),(.06,.5)],mat('vo2','#c9c4b4',.8),16),(.1,.16,0)),obj('dau',lathe('d',sphere(.125,16,1.2),mat('da','#c89a78',.6),24),(0,0,1.64)),obj('toc',lathe('t',sphere(.14,14,1.05),mat('tocg','#d8d2c2',.8),20),(0,-.03,1.68)),obj('duoi',lathe('du',[(.01,0),(.045,.05),(.03,.3),(.01,.32)],mat('tocg2','#d8d2c2',.8),12),(0,-.16,1.38)),
              obj('mu',mesh('mu',[(.32*math.sin(t),-.05-.32*math.cos(t),.07*abs(math.sin(1.5*t))+.0) for t in np.linspace(0,2*math.pi,48,False)]+[(0,-.02,.14)],[(i,(i+1)%48,48) for i in range(48)],ck,True),(0,0,1.76)),box(.14,.14,.72,ck,(.34,.02,1.02),(0,rad(-10),0),.05),box(.14,.14,.7,ck,(-.33,.05,1.03),(rad(12),rad(10),0),.05)]: o.parent=e
    o=tube([(.43,.10,.72),(.50,.38,.0)],.018,ck);o.parent=e
    # dãy nhà và lâu đài Königsberg
    sl=mat('sil','#1b2340',.9);wn=emis('cso','#ffbe62',5)
    for i in range(26):
        x=-62+i*5.6+random.gauss(0,.6);y=92+random.uniform(-5,8);h=random.uniform(6,11);box(5,5,h,sl,(x,y,h/2-1.5),bev=0);obj('m',mesh('m',[(x-2.8,y-2.8,h-1.5),(x+2.8,y-2.8,h-1.5),(x+2.8,y+2.8,h-1.5),(x-2.8,y+2.8,h-1.5),(x,y-2.8,h+2.2),(x,y+2.8,h+2.2)],[(0,1,4),(2,3,5),(1,2,5,4),(3,0,4,5)],sl))
        for k in range(4):
            if random.random()<.5: box(.55,.1,.9,wn,(x-1.5+k,y-2.56,random.choice([2,4.2])),bev=0)
    X,Y=20,104;box(30,12,13,sl,(X,Y,5),bev=0);box(7,7,31,sl,(X-9,Y-6,14),bev=0);obj('ch',lathe('ch',[(5.2,0),(4.2,1.5),(1.2,8),(.8,9),(.01,22)],sl,4,smooth=False),(X-9,Y-6,29.5),(0,0,math.pi/4));[box(.8,.1,1.5,wn,(X-3+i*3.2,Y-6.1,z_),bev=0) for i in range(5) for z_ in(4,8) if (i*z_)%3]
    stars(5200)
    # dải Ngân Hà
    mw=bpy.data.materials.new('star2');t=mw.node_tree;em=t.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=hexc('#cfd8ff');em.inputs[1].default_value=3.6;t.links.new(em.outputs[0],t.nodes['Material Output'].inputs[0]);v=[];f=[]
    for _ in range(16000):
        s=random.uniform(-1.25,1.25);w_=random.gauss(0,.085)*(1+.5*math.sin(s*5));c=Vector((math.sin(s)*.92+w_*.55,math.cos(s),.52+.34*s+w_)).normalized()*2400;r=random.choice([.45,.45,.6,.9]);x=c.cross(Vector((0,0,1))).normalized()*r;y=x.cross(c).normalized()*r;k=len(v);v+=[c-x,c-y,c+x,c+y];f.append((k,k+1,k+2,k+3))
    obj('nh',mesh('nh',v,f,mw));grad('#2a3b78','#101f58','#050a20',.55);light('AREA',(-6,-8,9),(3,4,1),900,'#7f98e0',5);haze('#16214a',420,('star','star2','cso','denlong','kinhd'));cam((-.7,-6.6,1.75),(.95,8,4.6),25)
def wollstonecraft():
    W=stone('tuong','#8fa9b4','#7a95a2',.4,.95,.2,.02);wt=mat('trang','#f2ecdf',.5);F=wood('san','#5a3c24','#a67c50',(.5,4,4),.45);box(24,18,.3,F,(0,-2,-.15),bev=0)
    x0,x1=1.0,5.2
    for a,b in((-12,x0),(x1,12)): box(b-a,.5,9,W,((a+b)/2,4,4.5),bev=.02)
    box(x1-x0,.5,1.5,W,((x0+x1)/2,4,.75),bev=0);box(x1-x0,.5,2,W,((x0+x1)/2,4,8),bev=0);box(24,.1,1.1,wt,(0,3.72,.55),bev=.02);box(24,.14,.09,wt,(0,3.68,1.13),bev=.02)
    for x in(x0,x1): box(.22,.62,5.6,wt,(x,3.95,4.25),bev=.03)
    for z in(1.5,7.0): box(x1-x0+.4,.75,.18,wt,((x0+x1)/2,3.9,z),bev=.03)
    # cửa sổ mở hai cánh
    def leaf(px,rot,s):
        e=obj('canh',None,(px,3.7,4.25),(0,0,rot));w=2.05
        for o in [box(.09,.08,5.3,wt,(0,0,0),bev=.01),box(.09,.08,5.3,wt,(s*w,0,0),bev=.01)]+[box(w,.08,.09,wt,(s*w/2,0,z),bev=.01) for z in(-2.6,2.6)]+[box(w,.05,.045,wt,(s*w/2,0,z),bev=0) for z in(-1.3,0,1.3)]+[box(.045,.05,5.3,wt,(s*w/2,0,0),bev=0),box(w,.01,5.2,mat('kn','#ffffff',0,Transmission_Weight=1,IOR=1.02),(s*w/2,0,0),bev=0)]: o.parent=e
    leaf(x0+.1,rad(-112),1);leaf(x1-.1,rad(108),-1)
    cu=mat('rem','#f4ead6',.9,Transmission_Weight=.25)
    for X_,s in((x0-.55,1),(x1+.55,-1)):
        V=[];Fq=[]
        for i in range(61):
            for j in range(31): u=i/60;t=j/30;V.append((X_+s*(u-.5)*1.15*(1-.35*math.sin(math.pi*min(1,t*1.5))*.8)-s*.0,3.45+.10*math.sin(u*34)*(.5+.5*t),7.5-6.6*t))
        for i in range(60):
            for j in range(30): k=i*31+j;Fq.append((k,k+31,k+32,k+1))
        obj('rem',mesh('rem',V,Fq,cu,True))
    tube([(x0-1.4,3.42,7.55),(x1+1.4,3.42,7.55)],.05,mat('dg','#b98a3c',.25,1))
    # bàn, sách, thư, lồng chim mở cửa
    wd=wood('go2','#3a2012','#8a552e');box(6.2,2.1,.14,wd,(3.1,.9,1.72),bev=.04)
    for x in(.25,5.95):
        for y in(.1,1.7): obj('ch',lathe('ch',[(.06,0),(.12,1.0),(.13,1.65)],wd,8),(x,y,0))
    B=mat('dong','#c8963c',.22,1);cx,cy,cz=3.35,1.1,1.8;R=.72;H=1.35;obj('de',lathe('de',[(.01,0),(R+.06,0),(R+.06,.1),(R,.12),(.01,.12)],wd,64),(cx,cy,cz));dr=(3.7,4.75)
    for z in(.14,.7,H): tube([(cx+R*math.cos(a),cy+R*math.sin(a),cz+z) for a in(np.linspace(dr[1],dr[0]+2*math.pi,60) if z<.9 and z>.2 else np.linspace(0,2*math.pi,72))],.018,B)
    n=30
    for i in range(n):
        a=i*2*math.pi/n;c,s=math.cos(a),math.sin(a);dome=[(cx+R*c*math.cos(t),cy+R*s*math.cos(t),cz+H+R*1.0*math.sin(t)) for t in np.linspace(0,1.5,14)];tube(([(cx+R*c,cy+R*s,cz+.12)] if not dr[0]<a<dr[1] else [(cx+R*c,cy+R*s,cz+1.02)])+dome,.0105,B)
    tube([(cx+R*math.cos(a),cy+R*math.sin(a),cz+1.02) for a in np.linspace(dr[0],dr[1],14)],.016,B)
    e=obj('cl',None,(cx+R*math.cos(dr[0]),cy+R*math.sin(dr[0]),cz),(0,0,rad(-140)));W2=.72
    for o in [tube([(0,0,.16),(W2,0,.16),(W2,0,1.0),(0,0,1.0),(0,0,.16)],.016,B)]+[tube([(W2*k/6,0,.16),(W2*k/6,0,1.0)],.0095,B) for k in range(1,6)]: o.parent=e
    tube([(cx,cy,cz+H+R),(cx,cy,cz+H+R+.14)],.02,B);tube([(cx+.13*math.cos(t),cy,cz+H+R+.25+.13*math.sin(t)) for t in np.linspace(0,2*math.pi,30)],.018,B);tube([(cx,cy-.35,cz+1.25),(cx,cy-.35,cz+.9),(cx,cy+.35,cz+.9),(cx,cy+.35,cz+1.25)],.016,B)
    def bird(loc,rot,s,col,flap=.5):
        m=mat('ch'+col,col,.7);e=obj('chim',None,loc,rot,s);os=[obj('th',lathe('th',smoothprof([(.01,-.30),(.07,-.18),(.1,0),(.075,.14),(.05,.18),(.065,.24),(.04,.3),(.01,.33)],6),m,20),(0,0,0),(0,rad(90),0)),obj('mo',lathe('mo',[(.02,0),(.001,.07)],mat('mo','#d9923a',.5),8),(.32,0,0),(0,rad(90),0)),obj('du',mesh('du',[(-.25,-.03,0),(-.25,.03,0),(-.6,.12,.02),(-.6,-.12,.02)],[(0,1,2,3)],m))]
        for q in(-1,1):
            V=[];Fq=[]
            for i in range(9):
                t=i/8;z=.34*math.sin(flap*1.6)*t+.14*t*t*math.sin(flap*4);y=q*(.06+.62*t);V+=[(.10-.04*t-.1*t*t,y,z),(-.10-.20*math.sin(t*2.6)*(1-t*.25)-.10*t,y,z-.02)]
                if i: k=2*i;Fq.append((k-2,k-1,k+1,k))
            os.append(obj('ca',mesh('ca',V,Fq,m)))
        for o in os: o.parent=e
    bird((2.15,1.9,4.15),(rad(18),rad(-24),rad(70)),1.05,'#c9502c',.62)
    for i,(x,y,z) in enumerate([(5,40,15),(9,46,18),(1.5,52,20),(12,60,16)]): bird((x,y,z),(0,rad(-8),rad(50+i*12)),3,'#40485a',.5+.1*i)
    codex((1.35,.75,1.79),.2,.85);books((5.35,1.1,1.79),4,.75,1.0,11);quillpen((4.45,.55,1.79),.2,.85);pp=mat('giay','#f2e8cf',.9);[box(.62,.85,.008,pp,(4.55+i*.05,1.3,1.795+i*.009),(0,0,-.2+i*.12),0) for i in range(4)]
    # phong cảnh ngoài cửa sổ
    G=stone('co','#86a050','#5c7a38',.05,.95,.4,.3);hf=lambda x,y:-3+np.clip((y-20)/160,0,1)*10+6*(fbm(x/45,y/45,5)-.5);grid('g',-120,160,8,260,260,240,hf,G);d=dropf(hf);O=olive(mat('la','#5d7a3a',.7),mat('th','#4a382a',.9),8000,2.4,'o')
    for i in range(75): x=random.uniform(-60,100);y=random.uniform(28,170);[obj('o',o,(x,y,d(x,y)-.2),(0,0,i),random.uniform(1.1,2)) for o in O]
    sky(30,-30,.30,1,1.3,clouds=(2.7,.4,0),cover=.47);sun(36,28,6,'#ffe6bd',.7);light('AREA',(3.1,3.2,4.6),(2.3,-1,1.6),260,'#fff4e0',3.6);light('AREA',(-5,-6,6),(2,0,2),240,'#ffe9cf',4);cam((-1.0,-6.3,3.1),(1.05,1,3.0),27,6,7.4)
X={'enlight':0,'voltaire':0,'hume':.35,'rousseau':0,'kant':.75,'wollstonecraft':.05}
if __name__=='__main__':
    for a in sys.argv[4:]:
        reset();t=time.time();globals()[a]();render(f'{HERE}/out/{a}.png',int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),X.get(a,0),bounces=8);print('DONE',a,round(time.time()-t),flush=True)
