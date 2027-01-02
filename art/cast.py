"""Nhân vật và đồ vật dùng chung cho các cảnh tư tưởng."""
import random
from ideas import *
from ideas import person,R,slab
from scenes import horse
from mathutils import Matrix
def robe(loc,rot=0,s=1,c='#e8dcc4',c2=None,hair='#3a2a20',beard=True,hat=None,arm=None,sit=False,skin='#c98f68'):
    """Người mặc áo dài. arm: điểm bàn tay phải (toạ độ riêng của người); hat: 'mu','khan','toc','mitre','nun'."""
    e=obj('rg',None,loc,(0,0,rot),s);m=mat('ro'+c,c,.9);m2=mat('ro'+(c2 or c),c2 or c,.9);sk=mat('da'+skin,skin,.6);h=mat('toc'+hair,hair,.95);z=-.42 if sit else 0;os=[]
    fold=lambda t,zz:1+(.06*math.sin(9*t)+.03*math.sin(5*t+1))*max(0,1-zz/1.25)
    if sit: os+=[obj('a',lathe('a',smoothprof([(.01,.0),(.36,.0),(.35,.4),(.28,.62)],6),m,48,fold),(0,.16,0),(0,0,0),(1,1.25,1)),obj('a',lathe('a',smoothprof([(.29,.40),(.25,.8),(.25,1.0),(.16,1.13),(.07,1.17)],8),m,48),(0,0,0),(0,0,0),(1,.74,1))]
    else: os.append(obj('a',lathe('a',smoothprof([(.01,.02),(.33,.02),(.30,.35),(.25,.85),(.25,1.1),(.25,1.4),(.16,1.54),(.07,1.58)],8),m,56,fold),(0,0,0),(0,0,0),(1,.76,1)))
    if c2: os.append(tube([(-.17,.13,1.50+z),(.02,.21,1.3+z),(.2,.17,1.0+z),(.25,.05,.8+z)],.075,m2));os.append(tube([(-.17,.1,1.52+z),(-.14,-.14,1.35+z),(.1,-.2,1.05+z),(.25,-.05,.82+z)],.085,m2))
    hd=(.30,.20,1.02+z) if arm is None else arm
    for sx,hh in((1,hd),(-1,(-.26,.2,1.0+z))):
        sh=(sx*.22,0,1.42+z);el=((sh[0]+hh[0])/2+sx*.08,(sh[1]+hh[1])/2-.03,(sh[2]+hh[2])/2-.07);os.append(tube([sh,el],.075,m));os.append(tube([el,hh],.05,m if arm is None else sk));os.append(obj('t',lathe('t',sphere(.055,10),sk,14),hh))
    Z=1.72+z;os+=[obj('h',lathe('h',sphere(.118,18,1.2),sk,28),(0,.03,Z)),obj('m',lathe('m',sphere(.022,8,1.4),sk,10),(0,.155,Z-.01))]+[obj('e',lathe('e',sphere(.013,8),mat('mat','#1b1512',.4),10),(q*.042,.143,Z+.025)) for q in(-1,1)]+[tube([(0,0,1.5+z),(0,0,1.64+z)],.05,sk)]
    if hat not in('khan','nun'): os.append(obj('tc',lathe('tc',sphere(.128,16,1.1),h,24),(0,-.022,Z+.032)))
    if beard: os.append(obj('r',lathe('r',sphere(.085,12,1.35),h,18),(0,.085,Z-.115)))
    if hat=='mu': os.append(obj('mu',lathe('mu',[(.01,.12),(.15,.10),(.17,.03),(.15,0),(.01,0)],m2,28),(0,-.01,Z+.09)))
    if hat=='khan': os.append(obj('kh',lathe('kh',[(.01,.2),(.10,.18),(.19,.10),(.20,.03),(.15,-.03),(.01,-.03)],m2,32,lambda t,zz:1+.05*math.sin(7*t+zz*30)),(0,0,Z+.07)))
    if hat=='mitre': os.append(obj('mi',lathe('mi',[(.01,.36),(.06,.28),(.14,.12),(.135,0),(.01,0)],m2,4,smooth=False),(0,0,Z+.08),(0,0,math.pi/4)))
    if hat=='tu': os.append(obj('tu',lathe('tu',sphere(.088,14,.7),sk,22),(0,-.015,Z+.128)))
    if hat=='be': os.append(obj('be',lathe('be',[(.01,.13),(.14,.12),(.2,.06),(.15,0),(.01,0)],m2,28),(.02,-.02,Z+.08),(0,rad(10),0)))
    if hat=='cao': os.append(obj('cao',lathe('cao',[(.01,.3),(.11,.3),(.125,.03),(.24,.02),(.24,0),(.01,0)],m2,32),(0,-.01,Z+.08)))
    if hat=='he': os+=[obj('he',lathe('he',[(.01,.16),(.09,.13),(.15,0)],m2,24),(0,-.02,Z+.06))]+[tube([(q*.06,-.02,Z+.14),(q*.2,-.02,Z+.26),(q*.27,-.02,Z+.12)],.045,m2) for q in(-1,1)]+[obj('ch',lathe('ch',sphere(.035,8),mat('vang','#e0a93c',.25,1),12),(q*.275,-.02,Z+.09)) for q in(-1,1)]
    if hat=='toc': os.append(obj('tt',lathe('tt',sphere(.17,14,1.25),h,22),(0,-.06,Z-.03)))
    if hat=='nun': os.append(obj('nn',lathe('nn',sphere(.165,16,1.25),m2,26),(0,-.05,Z-.01)))
    for o in os: o.parent=e
    return e
def tree(x,y,z,h,R_,c='#6d8a3c',n=5,leaf=.16,seed=1,tr='#5a3b26',dens=2400):
    """Cây tán tròn: thân, cành, lá rời."""
    r=R(seed);t=mat('than'+tr,tr,.95);w=.055*h;top=z+h*.5;tube([(x,y,z-.15),(x+.03*h,y,z+h*.28),(x,y,top)],w,t);pts=[]
    for i in range(n):
        a=i/n*2*math.pi+r.random();d=R_*.55*(0 if i==0 else 1);cx,cy,cz=x+d*math.cos(a),y+d*math.sin(a),z+h*.72+(R_*.45 if i==0 else r.uniform(-.1,.2)*R_);tube([(x,y,top-.1*h),((x+cx)/2,(y+cy)/2,(top+cz)/2+.05*h),(cx,cy,cz)],w*.45,t);u=np.random.normal(size=(dens,3));u/=np.linalg.norm(u,axis=1)[:,None];pts.append(np.array([cx,cy,cz])+u*R_*.56*np.random.uniform(.75,1,(dens,1))*np.array([1,1,.82]))
    P=np.concatenate(pts);k=len(P)//2;np.random.shuffle(P);b=hexc(c);dk='#%02x%02x%02x'%tuple(int(int(c[i:i+2],16)*.72) for i in(1,3,5));obj('la',leaves('la',P[:k],leaf,mat('la'+c,c,.75)));obj('la',leaves('la',P[k:],leaf,mat('la'+dk,dk,.8)))
def water(name='nuoc',col='#1d5f78',rough=.08,sc=.6,bm=.3):
    m=mat(name,col,rough);bump(m,noise(m,sc,8,.6),bm,.15);return m
def go(names,scenes,exp={}):
    for a in names:
        reset();t=time.time();scenes[a]();render(f'{HERE}/out/idea-{a}.png',int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),exp.get(a,0),bounces=8);print('DONE',a,round(time.time()-t),flush=True)
def day(elev=30,az=-55,warm='#ffdcae',p=5,cover=.5,st=.25,hz='#e6d8c0',k=260,tint='#fff0dc',skip=()):
    sky(elev,az,st,1,1.3,clouds=(2.6,2.2,0),cover=cover,ctint=tint,cst=1.3);sun(elev,az,p,warm,1);haze(hz,k,('haze1',)+tuple(skip))
def col(h,q,m,loc):
    for d in doric(h,q,m): obj('c',d,loc)
def house(x,y,z,w,d,h,wall='#efe3cc',roof='#b4563a',rot=0,door=True):
    """Nhà mái dốc nhỏ, cửa quay về phía máy quay."""
    e=obj('nha',None,(x,y,z),(0,0,rot));t=mat('tg'+wall,wall,.95);os=[box(w,d,h,t,(0,0,h/2),bev=.02),obj('mai',mesh('mai',[(-w*.58,-d*.6,0),(w*.58,-d*.6,0),(w*.58,d*.6,0),(-w*.58,d*.6,0),(-w*.58,0,d*.42),(w*.58,0,d*.42)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(3,2,1,0)],mat('mg'+roof,roof,.9)),(0,0,h-.02))]
    if door: os.append(box(w*.2,.05,h*.55,mat('cua','#3b2a20',.8),(0,-d/2,h*.275),bev=0))
    for o in os: o.parent=e
    return e
def rocks(pts,c1='#8e887c',c2='#5e594f',seed=1,sq=.62):
    st=stone('da'+c1,c1,c2,1,.9,.5,.05);r=R(seed)
    for x,y,z,q in pts: a,b=r.uniform(0,6),r.uniform(0,6);obj('d',lathe('d',sphere(q,14,sq),st,20,lambda t,zz:1+.11*math.sin(3*t+a)+.06*math.sin(5*t+b)),(x,y,z))
def ring(x,y,z,q,w,m,tilt=0,n=96,sq=1): return tube([(x+q*math.cos(t),y+q*math.sin(t)*math.cos(tilt)*sq,z+q*math.sin(t)*math.sin(tilt)) for t in np.linspace(0,2*math.pi,n+1)],w,m)
def crown(loc,s=1,m=None):
    m=m or mat('vang','#e0a93c',.25,1);e=obj('vm',None,loc,(0,0,0),s);o=[obj('v',lathe('v',[(.5,0),(.56,.4),(.52,.4),(.46,0)],m,48),(0,0,0))]
    for i in range(8): a=i/8*6.283;o+=[obj('v',lathe('v',[(.01,.42),(.13,0)],m,4,smooth=False),(.54*math.cos(a),.54*math.sin(a),.36)),obj('v',lathe('v',sphere(.06,8),mat('hon','#b3282d',.15),10),(.56*math.cos(a),.56*math.sin(a),.8))]
    for x in o: x.parent=e
    return e
def chest(x,y,z,rot=0,s=1,gold=True):
    e=obj('ruong',None,(x,y,z),(0,0,rot),s);w=mat('goru','#7a4a28',.7);g=mat('vang','#e0a93c',.25,1);o=[box(1.2,.7,.55,w,(0,0,.28)),box(.1,.74,.58,g,(-.4,0,.28)),box(.1,.74,.58,g,(.4,0,.28))]
    if gold:
        r=R(3);o+=[obj('xu',lathe('xu',[(.01,.03),(.09,.03),(.09,0),(.01,0)],g,16),(r.uniform(-.5,.5),r.uniform(-.26,.26),.56+r.uniform(0,.2)),(r.uniform(-.6,.6),r.uniform(-.6,.6),0)) for _ in range(60)];l=box(1.2,.7,.1,w,(0,.55,.85),(rad(70),0,0));o.append(l)
    for q in o: q.parent=e
    return e
def table(x,y,z,w,d,h,c='#7a4f2e',rot=0):
    e=obj('ban',None,(x,y,z),(0,0,rot));m=mat('b'+c,c,.65);o=[box(w,d,.1,m,(0,0,h))]+[box(.1,.1,h,m,(a*(w/2-.12),b*(d/2-.12),h/2)) for a in(-1,1) for b in(-1,1)]
    for q in o: q.parent=e
    return e
def jar(x,y,z,s=1,c='#b4562c'): obj('binh',lathe('binh',smoothprod(s),mat('g'+c,c,.45),36),(x,y,z))
def smoothprod(s): return smoothprof([(.01*s,0),(.14*s,.01*s),(.3*s,.35*s),(.3*s,.6*s),(.13*s,.82*s),(.11*s,.95*s),(.17*s,1.02*s)],6)
def lamp(x,y,z,p=120,c='#ffb458',s=.1): obj('lua',lathe('lua',smoothprof([(.01,0),(.6*s,.5*s),(.01,2*s)],6),emis('lua','#ffc870',14),14),(x,y,z));light('POINT',(x,y-.1,z+.25),(0,0,0),p,c,.15)
def cloudsea(z,seed=1,size=(-60,60,4,120),c='#f2e7e2',amp=2.4,n=(260,240)):
    grid('may',size[0],size[1],size[2],size[3],n[0],n[1],lambda x,y:z+amp*(fbm(x/9+seed,y/9,6)-.5)*2+.5*amp*fbm(x/2.6,y/2.6+seed,5),mat('may'+c,c,1,Subsurface_Weight=.3))

def book(x,y,z,s=1,c='#8c2318',rot=0,open_=True):
    e=obj('sach',None,(x,y,z),(0,0,rot),s);p=mat('giay','#f2e8d0',.9);m=mat('bia'+c,c,.7)
    o=[box(.5,.68,.04,m,(q*.26,0,.02),(0,rad(-6*q),0)) for q in(-1,1)]+[box(.46,.62,.08,p,(q*.25,0,.08),(0,rad(-8*q),0),bev=.02) for q in(-1,1)] if open_ else [box(.7,.5,.16,m,(0,0,.08)),box(.68,.46,.12,p,(.03,0,.08))]
    for q in o: q.parent=e
    return e
def mountain(x,y,z,r,h,m,seed=0,n=140):
    """Ngọn núi riêng: lưới tròn có gân."""
    g=np.linspace(-1,1,n);X,Y=np.meshgrid(g,g);d=np.sqrt(X**2+Y**2);ri=np.abs(fbm(X*2.2+seed,Y*2.2+seed*.7,7)-.5)*2;Z=h*np.clip(1-d,0,1)**1.25*(1.12-.55*ri)+h*.1*(fbm(X*6+seed,Y*6,5)-.5)*np.clip(1-d,0,1)
    v=[(x+r*a,y+r*b,z+c) for a,b,c in zip(X.ravel(),Y.ravel(),Z.ravel())];f=[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(n-1) for j in range(n-1)];o=obj('nui',mesh('nui',v,f,m))
    for p in o.data.polygons: p.use_smooth=True
    return o
def snowy(name,rock='#6d655f',snow='#f4f2ee',line=3.,k=.35):
    m=stone(name,rock,'#4b4541',.5,.95,.5,.08);L=m.node_tree.links;p=m.node_tree.nodes['Principled BSDF'];c=p.inputs['Base Color'].links[0].from_socket
    g=N(m,'ShaderNodeNewGeometry');s=N(m,'ShaderNodeSeparateXYZ');L.new(g.outputs['Position'],s.inputs[0]);a=N(m,'ShaderNodeMath',operation='SUBTRACT');a.inputs[1].default_value=line;L.new(s.outputs[2],a.inputs[0]);b=N(m,'ShaderNodeMath',operation='MULTIPLY');b.inputs[1].default_value=k;b.use_clamp=True;L.new(a.outputs[0],b.inputs[0])
    x=N(m,'ShaderNodeMix');x.data_type='RGBA';L.new(b.outputs[0],x.inputs[0]);L.new(c,x.inputs[6]);x.inputs[7].default_value=hexc(snow);L.new(x.outputs[2],p.inputs['Base Color']);return m
def toy(c,loc,s=1,rot=0,th=.13):
    o=horse(mat('ngua'+c,c,.6),(loc[0],loc[1],loc[2]+.6*s),s,rot,th);o.data.bevel_depth=.02;return o
