"""Cảnh tư tưởng thế kỷ 20. python ideas_modern.py RỘNG CAO SỐ_MẪU tên ..."""
from ideas_enlight import *
def man(loc,rot=0,s=1,c='#3a3f4c',hair='#2a1c14',hat=False,skin=None):
    e=person(loc,rot,s,c,hat,False)
    if not hat: o=obj('tc',lathe('tc',sphere(.13,16,1.08),mat('toc'+hair,hair,.95),24),(0,-.03,1.79));o.parent=e
    return e
def see(name,c,a=.25,rough=.1):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=hexc(c);b.inputs['Alpha'].default_value=a;b.inputs['Roughness'].default_value=rough;return m
def text(t,loc,size,m,rot=(rad(90),0,0),ex=.02):
    cu=bpy.data.curves.new('c','FONT');cu.body=t;cu.size=size;cu.extrude=ex;cu.align_x='CENTER';cu.align_y='CENTER';cu.materials.append(m);return obj('chu',cu,loc,rot)
def husserl():
    W=water('den','#0c1428',.06,.35,.12);box(200,200,.2,W,(0,60,-.1),bev=0);n=15;P=lambda t:(-15+t*30,13+5.5*math.sin((t-.1)*2.5)*.9,3.1+1.5*math.sin(t*5.2+.6))
    now=8
    for k in range(5): tube([tuple(a+b for a,b in zip(P(t),(0,0,(k-2)*.5))) for t in np.linspace(-.05,now/(n-1),70)],.022,emis('k1','#ffc27a',1.1));tube([tuple(a+b for a,b in zip(P(t),(0,0,(k-2)*.5))) for t in np.linspace(now/(n-1),1.05,60)],.014,emis('k2','#7fa8e0',.5))
    for i in range(n):
        t=i/(n-1);x,y,z=P(t);z+=[-.5,0,.5,1.0,.5,0,-.5,.25,.5,1.0,.75,.25,-.25,0,.5][i]
        if i<now: f=(i+1)/now;m=emis('q%d'%i,'#%02x%02x%02x'%(255,int(110+90*f),int(50+60*f)),.25+2.0*f**2);obj('n',lathe('n',sphere(.38,20,.85),m,28),(x,y,z));tube([(x+.34,y,z),(x+.34,y,z+1.5)],.05,m)
        elif i==now:
            obj('n',lathe('n',sphere(.72,28,.9),emis('nay','#fff2cc',9),40),(x,y,z));light('POINT',(x,y-1.2,z),(0,0,0),900,'#ffe2a8',.6);NX,NY,NZ=x,y,z
            for k in range(26): a=k/25;X,Y,Z=P(t-a*.30);tube([(X,Y,z+(Z-P(t)[2])*.5),(X-.35,Y+.1,z+(Z-P(t)[2])*.5)],.62*(1-a)**1.3+.02,see('duoi%d'%k,'#ffcf80',.16*(1-a)+.01))
        else:
            m=emis('sau','#8fb8f0',1.3);ring(x,y,z,.38,.03,m,rad(90));tube([(x+.38,y,z),(x+.38,y,z+1.5)],.025,m)
    box(2.0,2.0,.3,mat('bn','#3a4258',.6),(NX-1.2,NY-4.2,.15),bev=.05);man((NX-1.2,NY-4.2,.3),rad(150),1.25,'#a8502f','#b9b0a4')
    stars(1300);grad('#3a4a86','#16204a','#070b20',.8);light('AREA',(-8,2,9),(-2,11,2),520,'#8fa0ff',5);light('SPOT',(NX-3,1,8),(NX-1.2,NY-4,1.5),1500,'#ffd8a0',.4,spot_size=rad(26),spot_blend=.7);cam((-.3,-5.0,4.0),(.4,12.5,3.15),25)
def _cat(x,y,z,c='#e08a3a',s=1,rot=0):
    m=mat('me'+c,c,.8);e=obj('me',None,(x,y,z),(0,0,rot),s);o=[obj('b',lathe('b',smoothprof([(.01,0),(.34,.02),(.32,.3),(.2,.62),(.14,.72)],8),m,28),(0,0,0),(0,0,0),(1,1.2,1)),obj('h',lathe('h',sphere(.2,16,.9),m,24),(0,-.1,.86)),tube([(.2,.2,.1),(.55,.1,.08),(.68,-.1,.2),(.6,-.15,.4)],.06,m)]+[obj('t',lathe('t',[(.08,0),(.01,.17)],m,10),(q*.11,-.1,.99)) for q in(-1,1)]+[obj('e',lathe('e',sphere(.028,8),mat('den','#1b1512',.4),10),(q*.075,-.28,.9)) for q in(-1,1)]
    for q in o: q.parent=e
def russell():
    F=mat('san','#d9a860',.9);box(120,120,.2,F,(0,40,-.1),bev=0);r=R(3)
    def crate(x,y,z,w,d,h,c,t=.1,rot=0):
        e=obj('hop',None,(x,y,z),(0,0,rot));m=mat('h'+c,c,.65);o=[box(w,d,t,m,(0,0,t/2)),box(w,t,h,m,(0,d/2,h/2)),box(t,d,h,m,(-w/2,0,h/2)),box(t,d,h,m,(w/2,0,h/2)),box(w,t,h*.3,m,(0,-d/2,h*.15))]
        for q in o: q.parent=e
        return e
    crate(-6.0,11.5,0,3.3,2.4,1.9,'#3f8f8a',rot=rad(8));[_cat(-6.9+i*.9,11.2+(i%2)*.5,.12,c,.95,rad(-10+12*i)) for i,c in enumerate(('#e08a3a','#5a5660','#efe2cc'))]
    X,Y=1.1,13.6;crate(X,Y,0,8.2,4.6,4.4,'#c8452f',.16)
    L=[(-2.9,.5,1.7,'#e0a93c'),(-.9,.8,1.5,'#3f6fa8'),(1.1,.5,1.7,'#5a9a5a'),(3.0,.8,1.4,'#8a5a9a')]
    for i,(a,b,w,c) in enumerate(L):
        crate(X+a,Y+b-.6,.17,w,1.3,1.25,c,.07)
        for k in range(3):
            q=(X+a-w*.27+k*w*.27,Y+b-.7,.26)
            if i==0: obj('q',lathe('q',sphere(.2,14),mat('bo','#d8331f',.3),20),(q[0],q[1],q[2]+.2))
            if i==1: box(.3,.3,.3,mat('tr','#f4ead2',.6),(q[0],q[1],q[2]+.15),(0,0,k))
            if i==2: obj('q',lathe('q',[(.22,0),(.01,.55)],mat('va','#f0c23a',.5),4,smooth=False),q)
            if i==3: box(.1,.34,.55+.1*k,mat('sa%d'%k,('#c8553a','#e8d8b4','#3f7f8a')[k],.7),(q[0],q[1],q[2]+.3))
    for i in range(3): crate(X-2.7+i*2.2,Y+.9,1.75,1.5,1.2,1.1,('#8fb0c8','#d88a4a','#c87a9a')[i],.07)
    box(8.1,1.3,.1,mat('ke','#a8351f',.7),(X,Y+.9,1.68))
    x,y=-1.9,8.4;man((x,y,0),rad(-15),1.3,'#3a4258','#e6e0d4');crate(x+1.5,y+.1,1.2,1.5,1.0,.95,'#c8452f',.07,rad(6));table(x+1.5,y+.1,0,1.7,1.1,1.12,'#7a4a28');[crate(x+1.15+i*.68,y+.15,1.28,.5,.5,.42,('#e0a93c','#5a9a5a')[i],.04) for i in(0,1)]
    text('?',(x+1.5,y+.1,3.0),1.5,mat('hoi','#c8452f',.4),ex=.09)
    sn=mat('ran','#3f7a4a',.35);s2=mat('ran2','#e0b84a',.4);cx,cy,cz,q=1.1,17.5,5.6,3.9;Pt=[(cx+q*1.25*math.cos(a),cy,cz+q*.82*math.sin(a)) for a in np.linspace(rad(100),rad(100)+rad(343),120)]
    for i in range(0,119):
        w=.44*min(1,.18+(i/50)) ;tube(Pt[i:i+2],w,sn if (i//5)%2 else s2)
    hx_,hy,hz=Pt[-1];obj('dr',lathe('dr',sphere(.66,22,.85),sn,30),(hx_,hy-.05,hz),(0,0,0),(1.35,1,1));[obj('mt',lathe('mt',sphere(.14,10),mat('mtr','#fff6e0',.3),14),(hx_+.1+q_*.0,hy-.55,hz+.3)) for q_ in(1,)];obj('mt2',lathe('mt2',sphere(.07,8),mat('den','#1b1512',.4),10),(hx_+.1,hy-.68,hz+.31));tube([(hx_+.35,hy-.5,hz-.12),(hx_+.85,hy-.3,hz-.05)],.05,mat('den','#1b1512',.4))
    day(36,-50,'#ffdca4',3.6,.5,.25,'#e8d0a8',240);cam((-.3,-5.2,4.7),(.2,12.5,3.0),27)
def wittgenstein():
    Gm=stone('nen','#c98f5a','#a8703f',.5,.95,.3,.03);box(160,160,.2,Gm,(0,50,-.1),bev=0);rd=mat('hopdo','#c23a28',.4);X,Y=.6,16.2;st=mat('thep','#c8d0d6',.25,1);wd=mat('go','#b0743e',.55);bk=mat('den2','#2a2c34',.5)
    box(13,.3,2.5,rd,(X,Y-2.2,1.25),bev=.08);box(13,.3,2.5,rd,(X,Y+2.2,1.25),bev=.08);[box(.3,4.6,2.5,rd,(X+q*6.4,Y,1.25),bev=.08) for q in(-1,1)];tube([(X-6.3,Y,2.3),(X-6.0,Y,6.6),(X+6.0,Y,6.6),(X+6.3,Y,2.3)],.24,bk);box(3.4,.1,.8,mat('nhan','#f2e6cc',.8),(X,Y-2.38,1.3))
    obj('b',lathe('b',smoothprof([(.3,0),(.26,1.5),(.32,4)],6),wd,20),(X-4.6,Y-.4,.8),(0,rad(-9),0));bb=obj('bua',None,(X-5.22,Y-.4,4.75),(0,rad(-9),0));o=[box(1.0,.7,.75,st,(0,0,0),bev=.08),obj('d',lathe('d',[(.01,.5),(.46,.5),(.42,.1),(.25,0)],st,24),(-.45,0,0),(0,rad(-90),0)),tube([(.4,0,.05),(1.0,0,.05),(1.5,0,-.25)],.17,st)]
    for q in o: q.parent=bb
    cut([(0,0),(3.9,.35),(3.9,1.35),(0,1.7)]+[],'#d4dade',(X-2.55,Y+.3,2.0),0,1,.07,st).rotation_euler=(rad(90),rad(-84),0);e=box(1.5,.3,1.3,wd,(X-1.55,Y+.3,6.25),(0,rad(4),0),.15)
    for q in(-1,1): tube([(X+.6+q*.55,Y-.5,.6),(X+.6+q*.62,Y-.5,2.6),(X+.6+q*.1,Y-.5,3.9),(X+.6-q*.28,Y-.5,4.4),(X+.6-q*.08,Y-.5,5.3)],.17,mat('kim%d'%q,'#2f6fa8',.5) if 1 else st)
    obj('ch',lathe('ch',sphere(.24,14),st,20),(X+.6,Y-.6,4.0));box(.75,.12,5.2,mat('thuoc','#f0c23a',.6),(X+2.7,Y,3.1),(0,rad(7),0),.01);[box(.3 if i%5 else .5,.02,.05,bk,(X+2.7-.15+(.7+i*.24-3.1+ .0)*math.sin(rad(7)),Y-.075,.9+i*.24),(0,rad(7),0),bev=0) for i in range(20)]
    obj('keo',lathe('keo',smoothprof([(.55,0),(.55,2.2),(.4,2.5),(.12,2.9),(.07,3.6),(.01,3.65)],6),mat('keo','#3f9a8a',.35),30),(X+4.7,Y-.2,1.6));box(.9,.05,.9,mat('nhan','#f2e6cc',.8),(X+4.7,Y-.76,2.8),bev=.01)
    # trò chơi ngôn ngữ
    x,y=-6.6,10.2;man((x,y,0),rad(-60+0),1.1,'#a8502f');tube([(x+.25,y,1.55),(x+.8,y+.1,1.7)],.07,mat('ao#a8502f','#a8502f',.85));man((x+2.1,y+.5,0),rad(70),1.05,'#4f6f9a');bl=stone('kh','#d8ccb4','#b0a488',.7,.9);[box(.9,.5,.4,bl,(x+2.0+(i%2)*.12,y+1.5,.2+i*.42)) for i in range(4)];box(.8,.45,.38,bl,(x+1.6,y+.1,1.15))
    cs=['#d9a441','#8a5a8a','#3f7f6a','#c8553a','#e8d8b4'];cx,cy=-1.2,10.6
    for i in range(5): a=rad(-20+i*55);robe((cx+1.35*math.cos(a),cy+1.2*math.sin(a),0),a+math.pi/2,.8,cs[i],None,'#4a3020',False,'tu' if i%2 else None,sit=True)
    robe((cx-.2,cy-1.3,0),rad(0),1.02,'#2f5a6a','#f0e2c4','#b9b0a4',True,arm=(.5,.3,1.55))
    x,y=3.0,9.4;man((x,y,0),rad(-75),1.1,'#3f5a4a');lady((x+1.3,y+.1,0),rad(80),1.05,'#c8607a',arm=(.1,.55,1.25));box(.34,.28,.28,mat('qua','#f0c23a',.5),(x+.68,y,1.35));box(.36,.3,.06,mat('do','#c8331f',.6),(x+.68,y,1.35))
    x,y=6.4,10.6;robe((x,y,0),rad(0),1.0,'#6a5a7a',None,'#4a3020',True,sit=True,arm=(.05,.4,1.45));lamp(x+.1,y+1.0,.5,40,'#ffb458',.1);box(.5,.4,.5,bl,(x+.1,y+1.05,.25))
    m=mat('su','#d8a050',.8);h=mat('bom','#8a4f22',.95);lx,ly=8.9,10.0;obj('th',lathe('th',smoothprof([(.01,0),(.5,.05),(.5,.5),(.32,1.1),(.2,1.3)],8),m,30),(lx,ly,0),(0,0,0),(1,1.25,1));obj('bm',lathe('bm',sphere(.5,18),h,30,lambda t,z:1+.09*math.sin(13*t)),(lx,ly-.15,1.5));obj('dd',lathe('dd',sphere(.31,18),m,26),(lx,ly-.45,1.5));obj('mo',lathe('mo',sphere(.15,12,.8),mat('su2','#f2dcb0',.8),16),(lx,ly-.74,1.42));[obj('e',lathe('e',sphere(.035,8),bk,10),(lx+q*.12,ly-.72,1.6)) for q in(-1,1)];[tube([(lx+q*.25,ly-.5,.6),(lx+q*.25,ly-.6,.08)],.12,m) for q in(-1,1)];tube([(lx+.4,ly+.3,.15),(lx+.9,ly,.12),(lx+1.1,ly-.3,.4)],.06,m);obj('mui',lathe('mui',sphere(.05,8),bk,10),(lx,ly-.89,1.47))
    day(34,-52,'#ffdfae',4.5,.5,.28,'#dccfb4',260);cam((.2,-5.2,4.8),(.9,13,2.75),27)
def heidegger():
    Gm=mat('co','#6f8a48',1);hf=lambda x,y:.5*(fbm(x/7,y/7,5)-.5)*np.clip((np.abs(x-.5)+np.abs(y-12)*.8-7)/4,0,1)+np.clip((y-24)/12,0,1)*7*fbm(x/9+1,y/12,5);grid('dat',-45,45,-5,60,220,180,hf,Gm);z=dropf(hf);r=R(6)
    for i in range(46): x=r.choice([-1,1])*r.uniform(7,20);y=r.uniform(14,34);h=r.uniform(3.5,6);zz=z(x,y);m=mat('th%d'%(i%2),('#3f6044','#4f7050')[i%2],.95);[obj('t',lathe('t',[(h*(.25-.055*k),h*(.15+.2*k)),(.02,h*(.45+.2*k))],m,12,lambda t,q:1+.09*math.sin(6*t)),(x,y,zz)) for k in range(4)];tube([(x,y,zz),(x,y,zz+h*.2)],.12,mat('than','#4a3226',.9))
    wd=mat('go','#b57f4a',.7);w2=mat('go2','#7f5230',.75);X,Y=2.6,13.2
    for a in(-1,0,1):
        for b in(-1,1): box(.24,.24,3.0,w2,(X+a*2.6,Y+b*1.7,1.5))
    for b in(-1,1): box(5.6,.22,.22,w2,(X,Y+b*1.7,3.0))
    for i in range(6): x=X-2.6+i*1.04;[tube([(x,Y+b*2.2,2.75),(x,Y,4.7)],.09,w2) for b in(-1,1)]
    tube([(X-2.9,Y,4.72),(X+2.9,Y,4.72)],.1,w2)
    for i in range(6):
        for k in range(5):
            if i>=4 and k<(i-3)*2: continue
            t=(k+.5)/5;box(1.02,.09,.62,mat('ng%d'%((i+k)%3),('#8a4a34','#9a5840','#7c4230')[(i+k)%3],.9),(X-2.1+i*1.04-.52,Y-2.25*(1-t),2.85+1.95*t),(rad(-49),0,0),.02)
    for k in range(9):
        if k<7: box(3.2,.1,.26,wd,(X+1.3,Y+1.7,.2+k*.3))
        if k<4: box(2.5,.1,.26,wd,(X+1.35,Y-1.72,.2+k*.3))
    box(5.5,3.5,.12,wd,(X,Y,.08))
    lady((X-1.1,Y-.1,.14),rad(165),1.1,'#a8503f');robe((X-.35,Y-.5,.14),rad(190),.72,'#e0a93c',None,'#6a4528',False);flame(X+.9,Y+.4,.14,.5,90)
    table(-3.4,9.3,0,2.9,1.2,.95,'#8a5a34');man((-3.2,10.3,0),rad(180),1.25,'#4a5a3f','#2a1c14');hm=obj('bua',None,(-2.55,9.35,1.75),(0,rad(28),0),1.25);o=[tube([(0,0,-.5),(0,0,.35)],.045,wd),box(.46,.2,.2,mat('thep','#aab2ba',.3,1),(0,0,.4),bev=.02)]
    for q in o: q.parent=hm
    box(1.7,.42,.1,wd,(-3.0,9.2,1.05));st=mat('thep','#aab2ba',.3,1);tube([(-2.2,9.15,1.1),(-2.2,9.15,1.42)],.025,st);obj('d',lathe('d',[(.01,0),(.06,0),(.06,.02)],st,12),(-2.2,9.15,1.42));[tube([(-4.3+.13*i,9.0+.05*(i%2),1.02),(-4.2+.13*i,9.15,1.03)],.02,st) for i in range(5)];[box(2.4,.3,.1,wd,(-6.2+.05*i,10.7,.1+.13*i),(0,0,rad(3*i))) for i in range(6)];box(.5,.5,.55,w2,(-5.1,8.9,.27));tree(-7.4,12.8,z(-7.4,12.8),3.4,1.1,'#7d9a3a',5,.16,2,dens=900);obj('goc',lathe('g',[(.01,.5),(.45,.5),(.5,0)],w2,24),(-5.7,12.3,0));rv=mat('rui','#aab2ba',.3,1)
    gl=emis('soi','#ffd777',5);N_=[(-2.35,9.3,2.05),(-2.2,9.1,1.5),(-3.6,9.1,1.2),(-5.3,10.6,.95),(X-2.5,Y-1.7,3.1),(X-.3,Y-1.1,3.95),(X-.9,Y-.3,2.15)]
    for p in N_: obj('nut',lathe('nut',sphere(.085,10),gl,14),p)
    for p,q in zip(N_,N_[1:]): d=math.dist(p,q);tube([tuple(p[i]+(q[i]-p[i])*t+((.18*d*math.sin(math.pi*t)) if i==2 else 0) for i in range(3)) for t in np.linspace(0,1,24)],.022,gl)
    rn=see('mua','#d8e6f0',.3);[tube([(x,y,zz),(x+.05,y,zz+.55)],.008,rn) for x,y,zz in((r.uniform(-9,10),r.uniform(6,22),r.uniform(.2,9)) for _ in range(420))]
    sky(12,-55,.17,1,2,clouds=(1.8,2.8,0),cover=.34,ctint='#a8b0c0',cst=.9);sun(18,-58,2.6,'#ffcf98',2);light('POINT',(X-.2,Y-.3,2.4),(0,0,0),260,'#ffb060',.4);light('AREA',(-4,1,7),(-3,10,1),420,'#ffe0b0',4);haze('#a8b4b8',110,('haze1','soi'));cam((-.3,-4.6,4.4),(-.2,12,2.35),29)
def sartre():
    F=marble('san','#4a4448','#6a6064',.5,.3);box(90,60,.3,F,(0,20,-.15),bev=0);W=mat('tg','#b5533a',.95);box(60,.4,20,W,(0,19,10),bev=0);r=R(13);wd=mat('go','#7a4a28',.6);st=mat('thep','#e0e6ea',.15,1);br=mat('dg','#c9963c',.3,1)
    bp=box(4.6,.12,3.3,mat('bv','#2f5f9a',.8),(-6.0,15.6,4.4));wl=mat('net','#eef4fa',.8);c_=[(-1.6,0),(-1.5,.22),(.2,.2),(1.5,.06),(1.75,-.06),(.2,-.2),(-1.5,-.22),(-1.6,0)];tube([(-6.0+a,15.5,4.7+b*1.3) for a,b in c_],.03,wl);tube([(-7.6,15.5,3.7),(-4.3,15.5,3.7)],.018,wl);[tube([(x,15.5,3.55),(x,15.5,3.85)],.018,wl) for x in(-7.6,-6.0,-4.3)];[tube([(-8.1+.5*i,15.52,2.95),(-8.1+.5*i,15.52,5.85)],.006,wl) for i in range(9)];[box(.14,.14,4.6,wd,(-6.0+q*1.9,15.8,2.0)) for q in(-1,1)]
    table(-5.8,11.0,0,5.0,1.5,1.05,'#8a5a34')
    for i in range(6): x=-7.7+i*.78;cut([(-.02,0),(.08,.06),(1.0,.07),(1.25,0),(1.0,-.05),(.08,-.06)],'#e0e6ea',(x,10.75,1.62),0,.9,.03,st).rotation_euler=(rad(90),rad(-90),0);obj('c',lathe('c',[(.06,0),(.07,.2),(.06,.42)],mat('can','#c8331f',.5),12),(x,10.75,1.14))
    man((-5.9,12.3,0),rad(180),1.2,'#5a6a4a','#8d8378')
    X,Y=2.4,12.0;M=marble('dacam','#f0e6d4','#c8b49a',.8,.55);obj('be',lathe('be',[(1.9,0),(1.9,.35),(1.7,.5),(.01,.5)],stone('bes','#8d8378','#6a6058',.5,.9),40),(X,Y,0));S2=1.9;z0=.5
    bl=stone('tho','#e6dac4','#b8a488',.8,.9,1,.25);obj('kh',lathe('kh',smoothprof([(1.15,0),(1.05,.8),(.95,1.5),(.72,2.0),(.45,2.25)],6),bl,26,lambda t,q:1+.10*math.sin(3*t+q*4)+.07*math.sin(7*t-q*6)),(X,Y,z0))
    k=3.2/1.0;f=lambda a,b,c:(X+a*S2,Y+b*S2,z0+c*S2)
    obj('ng',lathe('ng',smoothprof([(.24,.95),(.25,1.3),(.25,1.4),(.16,1.54),(.07,1.6)],8),M,48),(X,Y,z0),(0,0,0),(S2,S2*.76,S2));obj('co',lathe('co',[(.055,1.5),(.055,1.66)],M,20),(X,Y,z0),(0,0,0),S2);obj('dau',lathe('dau',sphere(.125,22,1.2),M,32),f(0,-.03,1.74),(0,0,0),S2);obj('toc',lathe('toc',sphere(.135,18,1.08),M,28),f(0,.03,1.79),(0,0,0),S2);obj('mui',lathe('mui',sphere(.024,10,1.5),M,12),f(0,-.155,1.73),(0,0,0),S2);[ring(f(q*.05,-.155,1.765)[0],f(0,-.155,0)[1],f(0,0,1.765)[2],.075,.012,mat('den','#2a2430',.4),rad(90)) for q in(-1,1)]
    tube([f(-.22,0,1.42),f(-.32,-.1,1.15),f(-.18,-.24,1.0)],.15,M);tube([f(.22,0,1.42),f(.42,-.12,1.35),f(.5,-.3,1.62)],.14,M);obj('ta',lathe('ta',sphere(.11,12),M,18),f(.5,-.32,1.66))
    hm=obj('bua',None,f(.5,-.34,1.72),(0,rad(-35),0),1.7);[setattr(q,'parent',hm) for q in(tube([(0,0,-.25),(0,0,.4)],.035,wd),box(.36,.18,.18,br,(0,0,.45),bev=.02))];ds=f(-.18,-.28,1.0);tube([ds,(ds[0]+.25,ds[1]-.1,ds[2]-.55)],.05,mat('thep2','#3a3f4a',.3,1))
    for i in range(46): a=r.uniform(0,6.28);q=r.uniform(1.9,3.4);obj('m',lathe('m',sphere(r.uniform(.06,.2),8,.7),bl,8),(X+q*math.cos(a),Y+q*.8*math.sin(a),.06))
    for i,(x,y,t,c) in enumerate(((6.5,10.0,65,'#3f5f7c'),(7.5,11.4,80,'#8a3f4a'),(6.9,13.2,110,'#4f6a4a'),(8.6,12.8,95,'#c9963c'),(8.4,9.6,62,'#5a4a6a'))): (lady if i in(1,3) else man)((x,y,0),rad(t),1.15,c)
    man((-1.1,9.0,0),rad(-35),1.15,'#2a2c34','#3a2a20');tube([(-.85,8.95,1.55),(-1.0,9.3,1.72)],.06,mat('ao#2a2c34','#2a2c34',.85))
    light('SPOT',(-2,1,11),(X,Y,2.4),3600,'#fff0d4',.5,spot_size=rad(30),spot_blend=.6);light('SPOT',(-7,3,9),(-5.9,11.5,2),1300,'#ffe0b0',.4,spot_size=rad(40),spot_blend=.7);light('AREA',(8,3,8),(7.5,12,1),620,'#ffd0a0',4);light('AREA',(0,6,14),(0,18,6),900,'#ffb48a',8);flat('#c8bab0',.7);cam((.1,-4.9,4.0),(.2,12,2.9),28)
def arendt():
    F=mat('san','#3a4a78',.5);box(120,120,.2,F,(0,40,-.1),bev=0);r=R(17)
    def disc(x,y,q,c): obj('d',lathe('d',[(.01,.3),(q,.3),(q,0)],mat('dia'+c,c,.8),72),(x,y,0))
    A,B,C=(-6.6,12.2),(-.5,13.0),(6.2,12.0);disc(*A,2.9,'#c8703f');disc(*B,2.7,'#d9b04a');disc(*C,3.2,'#f2e6cc')
    x,y=A;ring(x,y,.34,2.5,.035,mat('tr','#f6e0c0',.6));[obj('m',lathe('m',[(.17,0),(.01,.4)],mat('tr','#f6e0c0',.6),4,smooth=False),(x+2.5*math.cos(a),y+2.5*math.sin(a),.34),(rad(90),0,a+math.pi)) for a in(.3,1.87,3.44,5.0)]
    flame(x-.5,y+.1,.3,.7,90);st=mat('noi','#3a4048',.35,.8);obj('n',lathe('n',smoothprof([(.01,0),(.4,.05),(.5,.35),(.42,.65),(.5,.72)],6),st,30),(x-.5,y+.1,.95));[tube([(x-.5+.6*math.cos(a),y+.1+.6*math.sin(a),.3),(x-.5,y+.1,2.4)],.03,st) for a in(0,2.1,4.2)]
    lady((x-1.5,y-.3,.3),rad(-80),1.1,'#7a3f3a');tb=table(x+1.3,y+.5,.3,1.2,.8,.8,'#8a5a34');[obj('b',lathe('b',sphere(.14,10,.7),mat('banh','#d8a050',.8),16),(x+1.0+i*.3,y+.4,1.28)) for i in range(3)];lady((x+.9,y-.9,.3),rad(200),1.05,'#4f6a5a');obj('xo',lathe('xo',[(.16,0),(.24,.35),(.01,.34)],mat('xo','#4f8fa8',.5),20),(x+.35,y-1.35,.3));tube([(x+1.25,y-1.15,1.5),(x+.7,y-1.6,.35)],.03,mat('go','#7a4a28',.7));
    x,y=B;wd=mat('go3','#a8703c',.6);table(x-.5,y-.2,.3,1.9,1.0,.9,'#a8703c');man((x-.6,y+.7,.3),rad(180),1.12,'#3f5f8c');box(.9,.2,.2,mat('bao','#5a3a24',.6),(x-.3,y-.2,1.4),(0,0,.3));house(x+1.5,y+.8,.3,1.3,1.1,1.3,'#f2e6cc','#a8402c',rad(-10));box(.6,.6,.06,wd,(x+1.4,y-1.2,.8));box(.6,.06,.75,wd,(x+1.4,y-.92,1.2));[box(.06,.06,.5,wd,(x+1.4+a*.26,y-1.2+b*.26,.55)) for a in(-1,1) for b in(-1,1)];[box(.7,.1,.34-.0,mat('s%d'%i,c,.7),(x-1.9,y+1.2,.45+i*.34)) for i,c in enumerate(('#8c2318','#3f5f8c','#4f7a4a'))];jar(x-1.7,y-.9,.3,.8,'#3f8f8a')
    x,y=C;L=[(0,'#c8452f',0),(50,'#3f7fa8',1),(100,'#e0a93c',0),(150,'#5a8a4a',1),(205,'#8a5a9a',0),(335,'#e07a5a',1)]
    for i,(a,c,w) in enumerate(L):
        p=(x+2.1*math.cos(rad(a)),y+1.9*math.sin(rad(a)),.3);(lady if w else man)(p,rad(a+90),1.15,c,('#2a1c14','#c9954a','#6a4528','#8d8378')[i%4])
    lady((x-.1,y-.2,.3),rad(175),1.3,'#a8242c','#2a1a14',arm=(.5,.4,1.65));bb=emis('bb','#fff2d0',1.4)
    for p in((x-1.7,y+1.2,3.3),(x+.6,y+1.6,3.75),(x+2.0,y+.8,3.15)): obj('bb',lathe('bb',sphere(.42,18,.68),bb,26),p);obj('b2',lathe('b2',[(.13,0),(.01,.34)],bb,10),(p[0]-.1,p[1],p[2]-.2),(rad(180),rad(18),0))
    light('SPOT',(x-3,1,11),(x,y,1),3300,'#fff0cc',.5,spot_size=rad(36),spot_blend=.5);light('SPOT',(-3,2,10),(B[0],B[1],1),1100,'#ffe0b0',.5,spot_size=rad(32),spot_blend=.5);light('SPOT',(-9,2,10),(A[0],A[1],1),650,'#ffc898',.5,spot_size=rad(34),spot_blend=.5)
    for i in range(60): a=r.uniform(-16,16);b=r.uniform(20,34);h=r.uniform(3,10);box(r.uniform(1.2,2.2),1.2,h,mat('nha','#33406c',.9),(a,b,h/2),bev=0);[box(.16,.05,.22,emis('cs','#ffcf80',1.6),(a+u*.35,b-.62,v),bev=0) for u in(-1,0,1) for v in np.arange(.8,h-.4,.7) if r.random()<.25]
    grad('#e08a5a','#5a4a7a','#1a2048',.5);light('AREA',(0,-2,9),(0,12,1),700,'#ffe0c0',6);light('AREA',(-4,3,8),(-4,13,1),900,'#ffe0c0',4);flat('#6a7090',.0) if 0 else None;cam((-.1,-5.2,4.7),(-.1,13,2.1),28)
def beauvoir():
    Gm=mat('nen','#e0b878',.95);box(160,160,.2,Gm,(0,60,-.1),bev=0);r=R(23);sky_=mat('xa','#7fb4c8',.9)
    lb,lp=mat('duongx','#3f8fa8',.85),mat('duongh','#d8788a',.85)
    for q,m in((-1,lb),(1,lp)):
        V=[];n=40
        for i in range(n+1): t=i/n;y=8.2+13*t;x=.1+q*(.55+5.0*t**1.1);w=(.5+(1.9*t if q<0 else .25*t));V+=[(x-w,y,.02),(x+w,y,.02)]
        obj('dg',mesh('dg',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],m))
    for q,c in((-1,'#3f7fa0'),(1,'#d86a80')): robe((.1+q*.62,8.1,.02),rad(0 if q<0 else 0),.72,c,None,'#6a4528',False,'tu' if q>0 else None,arm=(.28,.35,1.1))
    wd=mat('go','#a8703c',.7)
    lx,ly=-5.2,15.4;[tube([(lx+a*.45,ly-.8,0),(lx+a*.45,ly+.4,5.4)],.07,wd) for a in(-1,1)];[tube([(lx-.45,ly-.8+i*.1,.45+i*.45),(lx+.45,ly-.8+i*.1,.45+i*.45)],.05,wd) for i in range(11)];tree(-7.4,16.4,0,5.4,1.9,'#6d9a40',7,.18,4,dens=1100);robe((lx,ly-.45,2.3),rad(0),.85,'#3f7fa0',None,'#6a4528',False,arm=(.2,.3,1.7))
    obj('bg',lathe('bg',sphere(.42,18),mat('bong','#e8862c',.5),26),(-3.0,11.5,.42));kt=mat('dieu','#e0402c',.8);tube([(-3.9,13.4,1.5),(-3.4,13.9,3.6),(-2.6,14.6,5.4)],.014,wd);o=obj('di',mesh('di',[(0,0,1.0),(.65,0,0),(0,0,-1.1),(-.65,0,0)],[(0,1,3),(1,2,3)],kt),(-2.5,14.6,6.1),(.3,.35,.3));robe((-4.0,13.2,.02),rad(-20),.8,'#3f7fa0',None,'#6a4528',False,arm=(.25,.35,1.5));[box(.5,.5,.5,mat('k%d'%i,c,.6),(-2.2+.1*i-(i==2)*.0,10.3,.25+.5*i),(0,0,.3*i)) for i,c in enumerate(('#d9a441','#4f8a5a','#c8452f'))]
    pk=mat('hong','#f0b0bc',.8);g=mat('vg','#e0a93c',.2,1)
    for i in range(6):
        t=.22+i*.135;y=8.2+13*t;x=.1+.55+5.0*t**1.1;w=1.15-.03*i;h=2.5-.06*i
        for q in(-1,1): tube([(x+q*w,y,0),(x+q*w,y,h*.62)],.05,g)
        tube([(x+w*math.cos(a),y,h*.62+w*.8*math.sin(a)) for a in np.linspace(0,math.pi,24)],.05,g)
    for q in(-1,1):
        for z_ in(.5,1.0): tube([(.1+.55+5.0*t**1.1+q*1.15,8.2+13*t,z_) for t in np.linspace(.2,.9,14)],.03,g)
    t=.33;x=.65+5*t**1.1;robe((x,8.2+13*t,.02),rad(0),.85,'#d86a80',None,'#6a4528',False,'tu',arm=(.15,.3,1.0));t=.62;x=.65+5*t**1.1;robe((x,8.2+13*t,.02),rad(0),.98,'#d86a80',None,'#6a4528',False,'tu',arm=(.12,.28,1.05))
    x,y=3.9,10.3;obj('bb',lathe('bb',smoothprof([(.3,0),(.1,.45),(.1,.6)],6),pk,20),(x,y,.5));obj('bd',lathe('bd',sphere(.13,12),mat('dabb','#f0cdb0',.6),16),(x,y,1.22));box(1.0,.8,.5,mat('hq','#8a5a9a',.7),(x,y,.25));tube([(x-.5,y-.41,.25),(x+.5,y-.41,.25)],.04,pk)
    x,y=7.6,15.2;ring(0,0,0,1.0,.09,g).matrix_world=Matrix.Translation((x,y,2.6))@Matrix.Rotation(rad(-25),4,'Z')@Matrix.Rotation(rad(90),4,'X');obj('gg',lathe('gg',[(.01,0),(.97,0)],mat('guong','#eef6fa',.03,1),50)).matrix_world=Matrix.Translation((x,y,2.6))@Matrix.Rotation(rad(-25),4,'Z')@Matrix.Rotation(rad(90),4,'X');tube([(x,y,0),(x,y,1.6)],.08,g);obj('dd',lathe('dd',[(.6,0),(.1,.2)],g,30),(x,y,0))
    man((-1.9,8.9,0),rad(-95),1.25,'#5a5248');lady((2.1,8.8,0),rad(95),1.2,'#7a6a5a');tube([(1.85,8.75,1.6),(1.35,8.5,1.5)],.07,mat('ro#7a6a5a','#7a6a5a',.9))
    x,y=-7.0,23.0;robe((-5.4,21.6,.02),rad(178),1.55,'#2f6f90','#f0e2c4','#4a3020',False,arm=(.6,.3,1.9));px=5.6;obj('be',lathe('be',[(.9,0),(.8,1.0),(.95,1.15),(.01,1.15)],marble('mb','#f6ece0','#d8c4b8',.7,.4),40),(px,21.6,0));robe((px,21.6,1.15),rad(180),1.45,'#d86a80','#f6dce0','#4a3020',False,'tu')
    for i in range(6): sx=r.choice([-1,1]);x=sx*r.uniform(8,15);y=r.uniform(18,30);tree(x,y,0,4,1.4,'#7d9a50',5,.17,i+9,dens=500)
    day(34,-50,'#ffdca8',3.6,.5,.24,'#e8d0ac',260);cam((.1,-4.6,5.2),(.2,13.2,2.0),27)
def rawls():
    F=marble('san','#a8876a','#7a5c44',.6,.3);r=R(19);box(120,120,.3,F,(0,40,-.15),bev=0);wd=mat('go','#7a4a28',.35);X,Y=.2,11.2
    obj('b',lathe('b',[(.01,1.05),(3.3,1.05),(3.35,.95),(.6,.9),(.45,.4),(1.0,0)],wd,80),(X,Y,0),(0,0,0),(1,.72,1));bk=mat('giay','#fbf4e4',.9);box(1.3,.9,.03,bk,(X,Y-.3,1.07),(0,0,.08));[tube([(X-.45,Y-.5+i*.13,1.095),(X+.4-.2*(i==3),Y-.44+i*.13,1.095)],.011,mat('muc','#2a2a3a',.7)) for i in range(4)];tube([(X+.75,Y-.5,1.1),(X+1.05,Y-.1,1.14)],.03,mat('but','#1b1512',.4))
    n=9
    for i in range(n):
        a=rad(-32+i*(244/(n-1)));x,y=X+4.0*math.cos(a),Y+3.05*math.sin(a);robe((x,y,0),a+math.pi/2,1.15,'#eef0f4',None,'#d8dce4',False,'tu' if 0 else None,sit=True,skin='#dfe3ea');box(.8,.75,.7,mat('gh','#c8ccd6',.7),(x+.0,y,.34),(0,0,a),.06)
    m=see('man','#cfd8ff',.2,.5);m.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=hexc('#dfe6ff');m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.06
    V=[];nx,nz=260,6
    for i in range(nx+1):
        for j in range(nz+1): u=i/nx;t=-13+26*u;V.append((t,16.6+.28*math.sin(t*3.1)+.12*math.sin(t*7+1),.05+8.2*j/nz))
    Fc=[(i*(nz+1)+j,(i+1)*(nz+1)+j,(i+1)*(nz+1)+j+1,i*(nz+1)+j+1) for i in range(nx) for j in range(nz)];o=obj('mn',mesh('mn',V,Fc,m))
    for p in o.data.polygons: p.use_smooth=True
    g=mat('vg','#d9a44a',.25,1);tube([(-13,16.6,8.35),(13,16.6,8.35)],.11,g);[ring(-12.6+i*1.05,16.6,8.35,.2,.03,g,rad(0)).rotation_euler.__setitem__(1,0) for i in range(25)]
    gs=mat('co','#7f9a50',1);box(40,16,.1,gs,(0,26.5,.0),bev=0)
    hip(-7.8,23,0,5,4,4.4,mat('bt','#f2e0bc',.9),mat('mb','#a8402c',.8));[box(.6,.1,.9,mat('kv','#3a4a5a',.3),(-7.8+q*1.4,20.95,2.0+w*1.7),bev=0) for q in(-1,0,1) for w in(0,1)];tree(-4.0,22.0,0,4.2,1.5,'#6d9a40',5,.18,3,dens=800);house(5.6,21.5,0,1.5,1.3,1.1,'#a89478','#6a5648');house(7.7,22.4,0,1.4,1.2,1.0,'#9a8870','#5a4a40');
    P=[(-6.0,18.8,'#8a2f5a','m'),(-4.9,19.0,'#e0a93c','l'),(-2.9,18.6,'#3f7fa8','m'),(-1.6,19.0,'#c8452f','l'),(.0,18.7,'#5a8a4a','m'),(1.4,19.0,'#8a5a9a','l'),(3.0,18.7,'#d8788a','l'),(4.5,18.8,'#6a5a48','m'),(6.3,18.9,'#54504a','l'),(7.6,18.7,'#4a5a6a','m')]
    for i,(x,y,c,k) in enumerate(P):
        h=('#2a1c14','#c9954a','#b9b0a4','#6a4528')[i%4];(lady if k=='l' else man)((x,y,.05),rad(180+r.uniform(-20,20)),r.uniform(1.35,1.65),c,h)
    crown((-6.0,18.8,2.62),.2);tube([(4.95,18.5,.05),(4.95,18.5,1.5)],.035,wd)
    day(38,-46,'#ffdfae',3.8,.5,.24,'#dfd8cc',340);light('SPOT',(-1,2,12),(X,Y,1),1700,'#fff4dc',.6,spot_size=rad(42),spot_blend=.6);light('AREA',(0,19,11),(0,20,1),900,'#fff0d8',8);cam((.1,-5.0,5.0),(.1,13,2.3),30)
def foucault():
    C=stone('bt','#b9ae9c','#8d8374',.5,.9,.4,.04);F=stone('san','#a89c88','#857a68',.6,.9,.3,.03);X,Y,q=0.,15.,11.5;obj('s',lathe('s',[(.01,0),(q+4,0)],F,90),(X,Y,0));dk=mat('tt','#2a2724',.8);lt=emis('sang','#fff0c8',3.2);r=R(29);ir=mat('sat','#2a2c32',.4,.7);n=26;H=3.0
    for k in range(3):
        for i in range(n):
            a=i/n*2*math.pi
            if math.sin(a)<-.55: continue
            x,y=X+q*math.cos(a),Y+q*math.sin(a);w=2*math.pi*q/n
            e=obj('o',None,(x,y,k*H),(0,0,a-math.pi/2));o=[box(.34,2.4,H,C,(-w/2,1.0,H/2),bev=.02),box(w+.3,2.6,.3,C,(0,1.0,H-.15),bev=.02),box(w*.66,.1,1.7,lt,(0,2.1,1.5),bev=0),box(w+.2,.2,H,C,(0,2.2,H/2),bev=0)]+[tube([(b,-.15,0),(b,-.15,H-.3)],.022,ir) for b in np.linspace(-w*.4,w*.4,7)]+[box(w+.3,.9,.14,C,(0,-.5,.0),bev=.02),tube([(-w/2,-.9,.8),(w/2,-.9,.8)],.03,ir)]
            if r.random()<.86: c=r.choice(['#e0862c','#d8702a','#e89a40']);m=(man((r.uniform(-.4,.4),.9,.1),rad(r.choice([180,160,200,90])),.98,c));o.append(m)
            for s in o: s.parent=e
            if i%2==0: light('POINT',(X+(q+1.1)*math.cos(a),Y+(q+1.1)*math.sin(a),k*H+2.2),(0,0,0),34,'#ffe6b0',.3)
    T=stone('thap','#8d8378','#6a6058',.5,.9,.4,.04);obj('t',lathe('t',[(1.35,0),(1.15,3.9),(1.75,4.2),(1.75,4.5)],T,40),(X,Y-1,0));obj('k',lathe('k',[(1.6,4.5),(1.6,6.0)],mat('kden','#0e0d10',.08),12,smooth=False),(X,Y-1,0));[box(.1,.1,1.5,T,(X+1.62*math.cos(a),Y-1+1.62*math.sin(a),5.25)) for a in np.linspace(0,6.283,13)[:-1]];obj('m',lathe('m',[(2.1,6.0),(2.0,6.2),(.01,7.6)],mat('mx','#3a4048',.6),40),(X,Y-1,0));tube([(X,Y-1,7.5),(X,Y-1,8.6)],.05,ir);box(.7,.1,1.6,dk,(X,Y-2.3,.8),bev=.02)
    for i in range(9): a=rad(200+i*17.5);d=5.6;man((X+d*math.cos(a)*1.15,Y-1+d*math.sin(a),0),a+math.pi/2+math.pi/2,1.0,'#e0862c')
    for i in range(4): pass
    light('AREA',(0,13,17),(0,15,0),1500,'#dfe8ff',8);flat('#6a7488',.35);cam((.0,-5.8,7.2),(0,15,3.7),25)
if __name__=='__main__': go(sys.argv[4:],globals())
