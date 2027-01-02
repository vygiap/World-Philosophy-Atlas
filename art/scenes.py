"""Dựng các cảnh minh hoạ. Cách dùng: python scenes.py RỘNG CAO SỐ_MẪU tên_cảnh ..."""
import sys,time,os
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
from lib import *
def hero():
    global vase
    M=stone('marble','#f0dfc4','#c9a983',.5,.6,.25,.03);T=stone('tile','#c98a5e','#9a5a3a',.8,.8,.3)
    temple(M,(16,40,19.3),rad(-58),inner=stone('in','#a98462','#6d4d38',.5),tile=T)
    temple(M,(44,66,17),rad(-30),nx=4,ny=7,sp=1.9,h=4.2,r=.4,tile=T,inner=stone('in2','#a98462','#6d4d38',.5))
    rock=stone('rock','#c2a17a','#6f5842',.35,.9,.6,.25)
    def hf(x,y):
        d=np.hypot((x-24)/1.45,(y-48))+10*(fbm(x/14,y/14)-.5)
        cliff=1/(1+np.exp((d-27)/1.3));base=1/(1+np.exp((d-47)/7))
        z=-6+13*base+11.6*cliff+5*(fbm(x/7,y/7,6,True)-.5)*(base*(1-cliff)+.12)*1.6
        z=z+np.where(cliff>.9,0,(fbm(x/2.2,y/2.2,5,True)-.5)*1.6*cliff)
        land=1/(1+np.exp((np.hypot(x-60,y-10)-62)/9));return np.maximum(z,-6+10*land+4*(fbm(x/18,y/18)-.5))
    grid('hill',-70,150,-45,140,760,640,hf,rock)
    isl=stone('isl','#8d7a66','#5d5044',.02,.95,.2,1)
    grid('far',-900,900,500,1100,420,140,lambda x,y:-20+170*np.maximum(fbm(x/260+3,y/260,7,True)-.5,0)*np.exp(-((y-800)/190)**2)*2,isl)
    sea(scale=.16,strength=.25,col='#0e4256')
    ml=mat('leaf','#2e3d1d',.6,Transmission_Weight=.0);mo=mat('oleaf','#74804f',.55);mt=mat('trunk','#4a3a2c',.9)
    cy=cypress(ml);ol=[olive(mo,mt,name='o%d'%i) for i in range(3)]
    def drop(x,y): return float(hf(np.array([[x]],float),np.array([[y]],float))[0,0])
    for x,y,s in [(-9,20,1.15),(-6.5,23,.9),(-12,25,.8),(36,24,1.0),(39,27,1.2),(41,22,.85),(3,47,.8),(33,52,.7),(56,20,1.1),(-1,60,.6)]: obj('cy',cy,(x,y,drop(x,y)-.3),(0,0,random.random()*6),s)
    k=0
    while k<130:
        x=random.uniform(-25,75);y=random.uniform(-22,45);z=drop(x,y);d=math.hypot((x-24)/1.45,y-48)
        if z>1.2 and d>32:
            for p in ol[k%3]: obj('ol',p,(x,y,z-.15),(0,0,k),random.uniform(.5,1))
            k+=1
    sky(7,-62,.24,1,2.2,clouds=(3.1,1.2,0),cover=.5);sun(9,-62,7.5,'#ffa35c',1)
    haze('#e9b797',900);c=cam((-36,-52,10.5),(1,30,18.5),33)
    bpy.context.view_layer.update();mw=c.matrix_world
    p=mw@Vector((2.75,-1.72,-6.2));V=stone('mar2','#f3e2c8','#cdb08c',1.2,.5,.25,.02)
    for o in vase(h=1.75): obj('v',o,p,(0,0,rad(-62)))
    a=c.rotation_euler.z;box(3.4,1.5,.3,V,(p.x,p.y,p.z-.15),(0,0,a),.03);box(3.0,1.2,2,V,(p.x,p.y,p.z-1.3),(0,0,a),.03)
def vase(tex=HERE+'/vase.png',h=1.9,handles=True):
    img=bpy.data.images.load(tex);m=mat('vase','#16100d',.22,Coat_Weight=.5,Coat_Roughness=.12);t=N(m,'ShaderNodeTexImage');t.image=img
    u=N(m,'ShaderNodeUVMap');m.node_tree.links.new(u.outputs[0],t.inputs[0]);p=m.node_tree.nodes['Principled BSDF'];m.node_tree.links.new(t.outputs[0],p.inputs['Base Color'])
    prof=smoothprof([(.2,0),(.25,.02),(.24,.06),(.15,.12),(.28,.4),(.47,.8),(.56,1.15),(.5,1.42),(.3,1.58),(.2,1.68),(.19,1.85),(.22,1.97),(.3,2.04),(.3,2.1)],10)
    prof=[(r*h/2.1,z*h/2.1) for r,z in prof]+[(.24*h/2.1,h),(.15*h/2.1,1.85*h/2.1),(.14*h/2.1,1.6*h/2.1)];n=len(prof)-3
    seg=128;d=lathe('vase',prof,m,seg);uv=d.uv_layers.new(name='UVMap');
    for poly in d.polygons:
        i=poly.index//seg;j=poly.index%seg
        for li,(a,b) in zip(poly.loop_indices,[(j,i),(j+1,i),(j+1,i+1),(j,i+1)]):
            z=prof[min(b,n-1)][1]/h if b<n else 1;uv.data[li].uv=(a/seg,z)
    o=[d]
    if handles:
        cu=bpy.data.curves.new('h','CURVE');cu.dimensions='3D';cu.bevel_depth=.034*h/2.1;cu.bevel_resolution=6;k=h/2.1
        for s in(-1,1):
            sp=cu.splines.new('BEZIER');sp.bezier_points.add(2)
            for bp,co in zip(sp.bezier_points,[(s*.2*k,0,1.9*k),(s*.47*k,0,1.8*k),(s*.44*k,0,1.48*k)]): bp.co=co;bp.handle_left_type=bp.handle_right_type='AUTO'
        cu.materials.append(mat('glaze','#16100d',.2,Coat_Weight=.5));o.append(cu)
    return o
def glowvol(loc,h,r,strength,seed=0):
    m=bpy.data.materials.new('flame');t=m.node_tree;L=t.links
    for l in list(L): L.remove(l)
    out=t.nodes['Material Output']
    def M(op,a,b=None,c=None,clamp=False):
        n=t.nodes.new('ShaderNodeMath');n.operation=op;n.use_clamp=clamp
        for k,v in enumerate((a,b,c)):
            if v is None: continue
            if isinstance(v,(int,float)): n.inputs[k].default_value=v
            else: L.new(v,n.inputs[k])
        return n.outputs[0]
    tc=t.nodes.new('ShaderNodeTexCoord');sp=t.nodes.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],sp.inputs[0]);x,y,z=sp.outputs
    def nz(sx,sz,off,det):
        mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sx/r,sx/r,sz/h);mp.inputs['Location'].default_value=(off,off*.7+seed,-off);L.new(tc.outputs['Object'],mp.inputs[0])
        n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1;n.inputs['Detail'].default_value=det;L.new(mp.outputs[0],n.inputs['Vector']);return M('SUBTRACT',n.outputs[0],.5)
    zz=M('DIVIDE',z,h);sw=M('MULTIPLY',M('POWER',M('MAXIMUM',zz,0),.8),r*3.4)
    X=M('ADD',x,M('MULTIPLY',nz(.55,2.2,3.1,2),sw));Y=M('ADD',y,M('MULTIPLY',nz(.55,2.2,8.7,2),sw))
    rr=M('SQRT',M('ADD',M('MULTIPLY',X,X),M('MULTIPLY',Y,Y)))
    w=M('MULTIPLY',M('MULTIPLY',M('SQRT',M('ADD',M('MAXIMUM',zz,0),.12)),M('SUBTRACT',1,zz,None,True)),r*1.75)
    f=M('SUBTRACT',1,M('DIVIDE',rr,M('MAXIMUM',w,.001)),None,True);f=M('MULTIPLY',f,M('ADD',1,M('MULTIPLY',nz(2.2,2.6,1.3,4),2.6)),None,True)
    ra=t.nodes.new('ShaderNodeValToRGB');e=ra.color_ramp.elements;e[0].color=hexc('#ff5200');e[1].color=hexc('#ffc23a');e[1].position=.75;e.new(.3).color=hexc('#ff8400');L.new(f,ra.inputs[0])
    em=t.nodes.new('ShaderNodeEmission');L.new(ra.outputs[0],em.inputs[0]);L.new(M('MULTIPLY',M('POWER',f,1.5),strength*.42/r),em.inputs[1]);L.new(em.outputs[0],out.inputs['Volume'])
    o=lathe('fl',[(.01,0),(r*1.7,0),(r*1.7,h),(.01,h)],m,24);obj('fl',o,loc)
def fog(dens,size,loc=(0,0,0),col='#ffffff',an=.5):
    m=bpy.data.materials.new('fog');t=m.node_tree;v=t.nodes.new('ShaderNodeVolumeScatter');v.inputs['Color'].default_value=hexc(col);v.inputs['Density'].default_value=dens;v.inputs['Anisotropy'].default_value=an
    out=t.nodes['Material Output'];
    for l in list(t.links): t.links.remove(l)
    t.links.new(v.outputs[0],out.inputs['Volume']);box(*size,m,loc,bev=0,name='fog')
def card(loc,h,rot=0):
    img=bpy.data.images.load(HERE+'/sil.png');m=mat('sil','#050302',1);t=N(m,'ShaderNodeTexImage');t.image=img;m.node_tree.links.new(t.outputs[1],m.node_tree.nodes['Principled BSDF'].inputs['Alpha'])
    w=h*824/1312;d=mesh('c',[(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)],[(0,1,2,3)],m);uv=d.uv_layers.new(name='U')
    for li,c in zip(range(4),[(0,0),(1,0),(1,1),(0,1)]): uv.data[li].uv=c
    return obj('c',d,loc,(0,0,rot))
def stars(n=1500,R=2500):
    m=bpy.data.materials.new('star');t=m.node_tree;e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=hexc('#dfe8ff');e.inputs[1].default_value=9;t.links.new(e.outputs[0],t.nodes['Material Output'].inputs[0])
    v=[];f=[]
    for _ in range(n):
        a=random.uniform(-1.3,1.3);el=math.asin(random.uniform(.03,.95));c=Vector((math.sin(a)*math.cos(el),math.cos(a)*math.cos(el),math.sin(el)))*R;s=random.choice([.7,.7,.7,1.1,1.1,2.2])
        x=c.cross(Vector((0,0,1))).normalized()*s;y=x.cross(c).normalized()*s;k=len(v);v+=[c-x,c-y,c+x,c+y];f.append((k,k+1,k+2,k+3))
    obj('stars',mesh('s',v,f,m))
def grad(a,b,c,st):
    flat(a,st);t=bpy.context.scene.world.node_tree;tc=t.nodes.new('ShaderNodeTexCoord');sp=t.nodes.new('ShaderNodeSeparateXYZ');t.links.new(tc.outputs['Generated'],sp.inputs[0]);q=t.nodes.new('ShaderNodeValToRGB');e=q.color_ramp.elements
    e[0].color=hexc(a);e[1].color=hexc(c);q.color_ramp.interpolation='EASE';e[1].position=.8;e.new(.26).color=hexc(b);t.links.new(sp.outputs[2],q.inputs[0]);t.links.new(q.outputs[0],t.nodes['Background'].inputs[0])
def ship(loc,rot,s=1):
    w=mat('wood','#3a2415',.7);sl=mat('sail','#e8cfa4',.8);g=mat('glz','#16100d',.4);v=[];f=[];n=40;q=14
    for i in range(n+1):
        t=i/n*2-1;wd=1.35*(1-abs(t)**2.6)+.03;kz=1.5*abs(t)**3.2+(1.6*max(0,t-.6)*2 if t>.6 else 0)
        for j in range(q+1):
            a=math.pi*(j/q);v.append((t*7,-math.cos(a)*wd,kz+1.5-1.7*math.sin(a)**.7))
    for i in range(n):
        for j in range(q): a=i*(q+1)+j;f.append((a,a+1,a+q+2,a+q+1))
    e=obj('ship',None,loc,(0,0,rot),s)
    hull=obj('hull',mesh('hull',v,f,w,True));box(10.5,1.9,.1,w,(0,0,1.25)).parent=e;hull.parent=e
    obj('mast',lathe('mast',[(.11,0),(.07,8.4)],w,16)).parent=e
    V=[];F=[]
    for i in range(21):
        for j in range(15):
            u=i/20*2-1;z=j/14;V.append((1.3*math.sin(math.pi*(1-z)*.9+.1)*(1-u*u*.55)+.12,u*3.3*(1-.08*z),2.6+5.4*z))
    for i in range(20):
        for j in range(14): a=i*15+j;F.append((a,a+1,a+16,a+15))
    obj('sail',mesh('sail',V,F,sl,True)).parent=e;y=obj('yard',lathe('y',[(.07,-3.5),(.07,3.5)],w,12),(.1,0,8),(rad(90),0,0));y.parent=e
    for i in range(9):
        for sd in(-1,1): o=obj('oar',lathe('o',[(.035,0),(.035,4.2),(.12,4.3),(.12,5)],w,8),(-4+i,sd*1.1,1.1),(sd*-rad(118),0,0));o.parent=e
def kylix(m,loc,s=1):
    d=lathe('ky',smoothprof([(.62,0),(.6,.05),(.16,.1),(.1,.3),(.18,.42),(.7,.56),(1.05,.78),(1.14,.95)],10)+[(1.08,.94),(.98,.78),(.65,.62),(.01,.53)],m,96);obj('ky',d,loc,(0,0,0),s)
    cu=bpy.data.curves.new('kh','CURVE');cu.dimensions='3D';cu.bevel_depth=.045;cu.bevel_resolution=5
    for q in(-1,1):
        sp=cu.splines.new('BEZIER');sp.bezier_points.add(2)
        for bp,co in zip(sp.bezier_points,[(q*.95,-.28,.74),(q*1.55,0,.98),(q*.95,.28,.74)]): bp.co=co;bp.handle_left_type=bp.handle_right_type='AUTO'
    cu.materials.append(m);obj('kh',cu,loc,(0,0,0),s)
def scrollroll(loc,rot,L=.9,r=.085):
    p=mat('pap','#dcc79c',.85);w=mat('rod','#3a2415',.5);o=obj('sc',lathe('sc',[(.01,-L/2),(r*.96,-L/2),(r,-L/2+.01),(r,L/2-.01),(r*.96,L/2),(.01,L/2)],p,48),loc,rot);k=obj('rd',lathe('rd',[(.01,-L/2-.1),(.03,-L/2-.1),(.03,L/2+.1),(.01,L/2+.1)],w,16),loc,rot)
# ====================== cảnh ======================
def thales():
    M=stone('marble','#d9d3c6','#9c958a',.6,.55,.25,.03)
    sea(scale=.42,strength=1.0,col='#06202e');stars(1800)
    em=bpy.data.materials.new('moon');t=em.node_tree;e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=hexc('#fff1d6');e.inputs[1].default_value=5;t.links.new(e.outputs[0],t.nodes['Material Output'].inputs[0])
    obj('moon',lathe('mo',[(62*math.sin(math.pi*i/24)+.01,-62*math.cos(math.pi*i/24)) for i in range(25)],em,48),(520,2000,420))
    light('SUN',(13,50,11),(0,0,0),2.2,'#bcd0ff',1.5);grad('#4f7fa8','#16365e','#050d1f',.95)
    isl=stone('isl','#1c2a3a','#101a26',.02,.95,.2,1)
    grid('far',-1400,1400,900,1500,420,120,lambda x,y:-15+150*np.maximum(fbm(x/330+1,y/330,7,True)-.5,0)*2*np.exp(-((y-1200)/190)**2),isl)
    for i in range(5): box(70,1.5,.5,M,(-4,10.5+i*1.35-5,1.7-.5*i),bev=.05)
    box(70,12,1,M,(-4,-.8,1.6),bev=.05)
    for x,b in [(-7.5,None),(-3.9,None),(6.8,.3)]: 
        put_col(doric(7,.62,M,b),(x,1.6,2.1),7,.62,M)
    box(7.2,1.25,.9,M,(-5.7,1.6,9.6),bev=.06);box(1.5,1.3,1.15,M,(9.2,-.1,2.6),(0,.25,.7),.08)
    ship((8.6,52,-.35),rad(200),1.35);ship((-12,150,-.4),rad(165),1.4)
    b=mat('br','#8a5a2a',.3,1);obj('bowl',lathe('bw',smoothprof([(.3,0),(.1,.15),(.1,.9),(.55,1.15),(.72,1.45)],8)+[(.6,1.38),(.01,1.2)],b,64),(1.4,.9,2.1));glowvol((1.4,.9,3.4),1.7,.42,9);light('POINT',(1.4,.7,4.2),(0,0,0),700,'#ff9a48',.3)
    haze('#3a6288',1500,('moon','star'));cam((1.4,-12.5,4.6),(2.6,10,5.6),27)
def pythagoras():
    M=marble('floor','#e9dcc6','#a08a72',.55,.22);S=stone('wall','#e2c49a','#b98e62',.5,.8)
    box(40,40,1,M,(0,0,-.5),bev=0)
    for i in range(-4,5):
        box(40,.03,.02,mat('j','#6a5642',.9),(0,i*2.4+.9,.001),bev=0);box(.03,40,.02,bpy.data.materials['j'],(i*2.4+.5,0,.001),bev=0)
    B=mat('bronze','#c98a3a',.16,1);r=.52;z=[]
    for row in range(4):
        for k in range(row+1):
            s=[(r*math.sin(math.pi*i/32)+.0001,r-r*math.cos(math.pi*i/32)) for i in range(33)];x=(k-row/2)*1.36;y=1.9-row*1.18
            obj('b',lathe('b',s,B,64),(x+1.5,y,0))
    C=doric(9,.75,S)
    for i in range(7): put_col(C,(-13+i*3.5,10.5,0),9,.75,S)
    box(40,1.6,1.3,S,(0,10.5,9.5))
    for i in range(6): put_col(C,(12.5+i*.6,7-i*3.5,0),9,.75,S)
    w=mat('wood','#4a2a14',.35,Coat_Weight=.4);G=mat('gold','#ffcf7a',.2,1)
    box(6.4,1.3,.34,w,(-4.4,-1.2,.17),(0,0,rad(24)),.06)
    for k,f in enumerate([1,3/4,2/3,1/2]):
        a=rad(24);o=(-.42+.28*k);L=5.6*f;cx=-2.8+L/2
        def P(u,v,z): return(-4.4+u*math.cos(a)-v*math.sin(a),-1.2+u*math.sin(a)+v*math.cos(a),z)
        obj('s',lathe('s',[(.018,-L/2),(.018,L/2)],G,10),P(cx,o,.5),(0,rad(90),a));box(.07,.2,.16,M,P(-2.8,o,.42),(0,0,a),.01);box(.07,.2,.16,M,P(-2.8+L,o,.42),(0,0,a),.01)
    sky(18,0,.28,1,1.5);sun(23,28,7,'#ffc88a',.7);G=stone('grass','#9a8c58','#6f6138',.2,.95,.5,.1);grid('g',-300,300,16,420,200,160,lambda x,y:-1.2+np.maximum(0,y-60)*.05+9*(fbm(x/60,y/60)-.45)*np.clip((y-20)/60,0,1),G)
    isl=stone('isl','#8f8492','#5d5668',.02,.95,.2,1);grid('far',-900,900,500,1000,360,110,lambda x,y:-10+230*np.maximum(fbm(x/260+1,y/260,7,True)-.45,0)*1.6*np.exp(-((y-760)/170)**2),isl)
    cy=cypress(mat('leaf','#2e3d1d',.6))
    for i in range(14): obj('cy',cy,(-34+i*5.3+random.random()*3,34+random.random()*22,-1),(0,0,i),random.uniform(1,1.5))
    haze('#f0cda6',700,('bronze','gold'));cam((-.4,-10.2,4.1),(-.1,2,1.75),30)
def heraclitus():
    R=stone('rock','#6d6258','#2f2a27',.7,.65,.5,.15);sea(scale=1.1,strength=.9,size=900,z=.0,col='#0a2530')
    def hf(x,y):
        b=np.abs(x-2.5-5*np.sin(y/17))-(5.5+.04*y);return np.clip(b*.5,-1.5,3+.06*y)+(fbm(x/5,y/5,6,True)-.5)*3.2*np.clip(b/3+.5,0,1)+np.maximum(0,np.abs(x)-14)*.35*fbm(x/16,y/16)
    grid('bank',-60,65,-12,170,520,640,hf,R)
    for i in range(70):
        y=random.uniform(-4,70);x=2.5+5*math.sin(y/17)+random.uniform(-6,6);s=random.uniform(.25,1.0)
        d=lathe('st',[(math.sin(math.pi*k/14)+.001,-.55*math.cos(math.pi*k/14)) for k in range(15)],R,24)
        for v in d.vertices: v.co*=.75+.5*float(vnoise(np.array(v.co.x*1.7+i*3.1),np.array(v.co.y*1.7+v.co.z*2)))
        if abs(x-2.1)>1.7 or y>5: obj('st',d,(x,y,-.05),(0,0,i),s)
    b=mat('br','#a8692c',.28,1);M=stone('mar','#b5a896','#6e6358',.8,.6)
    obj('ped',lathe('ped',[(1.5,-1),(1.45,.25),(1.1,.3),(1.05,.6),(.01,.62)],M,80),(2.1,3.2,0))
    obj('bowl',lathe('bw',smoothprof([(.5,0),(.42,.08),(.14,.22),(.13,.8),(.6,1.05),(1.0,1.45),(1.08,1.62)],8)+[(.98,1.58),(.8,1.35),(.01,1.25)],b,80),(2.1,3.2,.6))
    glowvol((2.1,3.2,2.0),3.1,.78,8);light('POINT',(2.1,2.9,3.4),(0,0,0),1500,'#ff8a3a',.5)
    ml=mat('leaf','#1d2a18',.6);cy=cypress(ml)
    for x,y,s in [(-16,45,1.5),(-19,52,1.8),(-13,62,1.3),(24,58,1.7),(27,66,2),(21,80,1.5),(-24,38,1.4),(31,50,1.5)]: obj('cy',cy,(x,y,1.5),(0,0,x),s)
    isl=stone('isl','#4b4a5c','#2f3040',.02,.95,.2,1)
    grid('far',-700,700,350,800,300,100,lambda x,y:-10+260*np.maximum(fbm(x/210+5,y/210,7,True)-.45,0)*np.exp(-((y-580)/140)**2)*1.6,isl)
    sky(-1.5,8,.8,1,2.5,clouds=(1.3,4.2,0),cover=.47,ctint='#ff9a78',cst=.55);haze('#7c5a68',420,('flame',));cam((2.2,-8.5,2.35),(.2,8,2.5),27)
def parmenides():
    M=stone('marble','#cfc6ba','#8d8378',.6,.45,.2,.03);F=marble('floor','#57504b','#9a8f84',.5,.12)
    obj('fl',lathe('fl',[(.01,0),(26,0)],F,96));
    for i in range(3): obj('st',lathe('st',[(4.6-i*.7,i*.3),(4.6-i*.7,.3+i*.3),(.01,.3+i*.3)],M,128,smooth=False))
    C=doric(11,.85,M)
    for i in range(22):
        a=2*math.pi*(i+.5)/22
        if math.sin(a)<-.72: continue
        put_col(C,(13*math.cos(a),13*math.sin(a),0),11,.85,M)
    obj('ring',lathe('ring',[(12,11),(14.2,11),(14.2,12.3),(14.6,12.35),(14.6,12.8),(11.6,12.8),(11.6,12.35),(12,12.3),(12,11)],M,160,smooth=False))
    g=bpy.data.materials.new('orb');t=g.node_tree;p=t.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=hexc('#ffe2b0');p.inputs['Roughness'].default_value=.25;p.inputs['Emission Color'].default_value=hexc('#ffc77a');p.inputs['Emission Strength'].default_value=2.1
    n=ramp(g,noise(g,1.1,10,.6),[(.35,'#e08a3c'),(.65,'#ffe0a8')]);t.links.new(n,p.inputs['Emission Color']);t.links.new(n,p.inputs['Base Color'])
    obj('orb',lathe('orb',[(2.35*math.sin(math.pi*i/64)+.0001,-2.35*math.cos(math.pi*i/64)) for i in range(65)],g,128),(0,0,4.15))
    light('POINT',(0,0,4.15),(0,0,0),2600,'#ffb765',2.5);stars(1600);grad('#33507c','#16294d','#070d1e',1.1);light('SUN',(-20,30,40),(0,0,0),.5,'#9db8ff',1)
    fog(.006,(40,50,18),(0,0,8.9),'#ffd9b0',.3);cam((-2.6,-21.5,2.5),(-2.7,0,5.0),30)
def socrates():
    W=stone('wall','#a88a6c','#5f4a3a',.6,.9,.6,.08)
    def wall(w,h,loc,rot):
        for r in range(int(h/.8)):
            x=-w/2-random.random()
            while x<w/2:
                l=random.uniform(1.2,2.2);o=box(l-.03,.5+random.random()*.05,.77,W,(0,0,0),(0,0,rot),.04);o.location=(loc[0]+math.cos(rot)*(x+l/2),loc[1]+math.sin(rot)*(x+l/2),.4+r*.8);x+=l
                if rot and 2.2<r*.8<4.4 and abs(o.location[1]-2.2)<1.0: bpy.data.objects.remove(o)
    wall(16,7,(0,6,0),0);wall(16,7,(7,0,0),rad(90));box(18,18,.4,stone('fl','#8a7058','#4d3c30',.5,.7),(0,0,-.2),bev=0);box(18,18,.5,W,(0,0,6.7),bev=0);box(.4,16,7,W,(-9,0,3.4),bev=0)
    box(4.6,1.5,.3,W,(1.8,3.0,1.15),bev=.06);box(.5,1.3,1.0,W,(.1,3,.5),bev=.05);box(.5,1.3,1.0,W,(3.5,3,.5),bev=.05)
    K=stone('ky','#c4602c','#a84a1e',2,.3,.05);kylix(K,(1.9,2.6,1.3),.62)
    cl=mat('cloth','#d8c6a8',.9);cl2=cl
    def cf(x,y): return np.where(y>-.72,1.34+.05*np.sin(x*17+y*3)*fbm(x*3,y*3)*2,1.34-np.maximum(0,-.72-y)*6)+.04*np.sin(x*26)*np.clip(-.6-y,0,.2)*5
    o=grid('cloth',-.45,.6,-.9,.5,120,120,cf,cl);o.location=(3.35,3.0,0)
    ch=mat('iron','#2b2622',.45,1)
    for i in range(9):
        d=bpy.data.curves.new('l','CURVE');d.dimensions='3D';d.bevel_depth=.028;s=d.splines.new('BEZIER');s.bezier_points.add(3);s.use_cyclic_u=True
        for bp,co in zip(s.bezier_points,[(-.13,0,0),(0,.075,0),(.13,0,0),(0,-.075,0)]): bp.co=co;bp.handle_left_type=bp.handle_right_type='AUTO'
        d.materials.append(ch);obj('l',d,(-.9+i*.2,2.0+.12*math.sin(i),.05),(rad(90*(i%2)),0,.3*math.sin(i*2)))
    flat('#3a4a66',.5);light('SPOT',(17,2.2,11.2),(1.35,2.5,1.25),95000,'#ffd6a0',.25,spot_size=rad(24),spot_blend=.1);light('AREA',(-5,-6,5),(1.5,3,1),420,'#8fa6cf',5)
    fog(.035,(15.5,17,6.3),(-.8,-1,3.2),'#ffe6c8',.35);cam((-.9,-5.6,2.5),(.55,3,1.85),31)
def democritus():
    flat('#2a1210',.55);cols=['#d8402a','#e0662e','#b3242a','#f0a040','#7c1a24','#e9d9c0','#3a1512'];ms=[mat('a%d'%i,c,.28,0,Coat_Weight=.5) for i,c in enumerate(cols)];gm=[mat('g%d'%i,c,.3,0,Coat_Weight=.5) for i,c in enumerate(['#4f6a2a','#7c8a3a'])];wd=mat('wd','#3a2415',.6)
    def sph(m): return lathe('s',[(math.sin(math.pi*i/14)+.001,-math.cos(math.pi*i/14)) for i in range(15)],m,20)
    def cub(m):
        d=mesh('q',[(a,b,c) for c in(-.8,.8) for a,b in((-.8,-.8),(.8,-.8),(.8,.8),(-.8,.8))],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m);return d
    def tet(m): return mesh('t',[(1,1,1),(-1,-1,1),(-1,1,-1),(1,-1,-1)],[(0,2,1),(0,1,3),(0,3,2),(1,2,3)],m)
    def octa(m): return mesh('o',[(1.2,0,0),(-1.2,0,0),(0,1.2,0),(0,-1.2,0),(0,0,1.2),(0,0,-1.2)],[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)],m)
    def hook(m):
        d=bpy.data.curves.new('k','CURVE');d.dimensions='3D';d.bevel_depth=.3;d.bevel_resolution=3;s=d.splines.new('BEZIER');s.bezier_points.add(3);d.use_fill_caps=True
        for bp,co in zip(s.bezier_points,[(0,0,-1.3),(0,0,.3),(.6,0,1),(1.1,0,.3)]): bp.co=co;bp.handle_left_type=bp.handle_right_type='AUTO'
        d.materials.append(m);return d
    lib=[[f(m) for f in(sph,sph,cub,tet,octa,hook)] for m in ms];lg=[[f(m) for f in(sph,octa,tet)] for m in gm];lw=[sph(wd),cub(wd)]
    def R(z): # nửa mặt cắt quả táo
        t=math.acos(max(-1,min(1,z)));return 1.02*math.sin(t)**.8*(1+.13*z)
    n=0
    while n<5200:
        z=random.uniform(-1,1);a=random.uniform(0,6.283);r=R(z)*random.choice([1,1,1,.92]);x=r*math.cos(a)*2.05;y=r*math.sin(a)*2.05;zz=z*2.1-(.55*math.exp(-(r/.33)**2) if z>0 else -.3*math.exp(-(r/.3)**2))
        k=max(0,(x+.1)/2.3+.25*math.sin(zz*2.1)+.15*math.cos(y*3));
        if random.random()<k*.95:
            u=random.random()**1.9;x+=u*7.5*(.4+k);zz+=u*random.uniform(-1.2,3.4);y+=u*random.uniform(-2.5,2.5)
            if random.random()<.45: n+=1;continue
        w=.35+.65*random.random();c=random.choices(range(7),[6,4,5,1.5,3,.35,.8])[0]
        if z>.55 and random.random()<.35: c=3
        obj('a',random.choice(lib[c]),(x,y,zz),(random.random()*6,random.random()*6,random.random()*6),.115*w+.02);n+=1
    for i in range(70): t=i/70;obj('s',random.choice(lw),(.45*t*t+random.uniform(-.05,.05),random.uniform(-.05,.05),1.35+1.5*t),(i,i*2,i),.075)
    for i in range(520):
        u=random.random();v=random.uniform(-1,1)*math.sin(math.pi*u)*.42;obj('lf',random.choice(random.choice(lg)),(.4+1.9*u,v*.25,2.35+.55*math.sin(u*2.2)+v*1.25),(i,i*2,i),.06)
    light('AREA',(-6,-5,7),(0,0,0),1100,'#ffdfb8',3);light('AREA',(8,5,3),(1,0,0),900,'#ff7a3a',3);light('AREA',(-4,6,-3),(0,0,0),300,'#5f86d8',4);cam((-.6,-13.2,1.6),(-.35,0,.55),42,2.0,13.0)
def plato():
    R=stone('rock','#8a6a50','#3a2a22',.5,.85,.8,.25);n=260;q=200;v=[];f=[]
    A=np.linspace(0,2*np.pi,q,endpoint=False);Y=np.linspace(-14,26,n)
    for y in Y:
        k=(y+14)/40;rx=8.6-4.4*k**1.3;rz=5.6-2.1*k;cx=2.2*math.sin(k*2.6);cz=2.2+2.3*k
        d=.72+.62*fbm(np.cos(A)*2.2+20+y*.05,np.sin(A)*2.2+y*.34+20,6,True)
        x=cx+rx*np.cos(A)*d;z=cz+rz*np.sin(A)*d;fl=-.9+2.9*k**1.2;z=np.maximum(z,fl+.55*(fbm(x/1.6+9,np.full_like(x,y/1.6),5)-.5));v+=list(zip(x,np.full_like(x,y),z))
    for i in range(n-1):
        for j in range(q): f.append((i*q+j,i*q+(j+1)%q,(i+1)*q+(j+1)%q,(i+1)*q+j))
    obj('cave',mesh('cave',v,f,R,True));box(40,.5,30,mat('blk','#050302',1),(0,-14.5,2),bev=0)
    sea(z=-3,scale=.2,strength=.3,col='#1a5a72');cam((-1.3,-6.2,1.55),(-.75,10,3.15),25)
    isl=stone('isl','#9a8a80','#6d6058',.02,.95,.2,1);grid('far',-700,700,500,900,260,90,lambda x,y:-15+170*np.maximum(fbm(x/220+2,y/220,7,True)-.5,0)*2*np.exp(-((y-700)/120)**2),isl)
    ml=mat('leaf','#2e3d1d',.6);card((.75,13.2,.95),2.0);sky(13,6,.13,1,2,clouds=(.3,2,0),cover=.5,cst=.5);sun(17,5,6,'#ffcf96',1)
    haze('#d9a676',1100,('sil','rock','blk'));fog(.007,(16,39,13),(0,5.5,4),'#ffdcb0',.7);light('POINT',(-4.6,-2.5,.6),(0,0,0),220,'#ff7a2a',.4)
def aristotle():
    M=stone('marble','#f1e0c5','#cdb08c',.5,.5,.2,.03);F=marble('floor','#e6d3b6','#a98e70',.5,.25);W=stone('wall','#c26a3e','#94472a',.35,.85,.2);C=doric(6.4,.52,M)
    box(6.6,70,.6,F,(.6,24,-.3),bev=.04)
    for i in range(2): box(1,70,.3,M,(-3.1-i*.55,24,-.35-.3*i),bev=.03)
    for i in range(18): put_col(C,(-2.2,-4+i*3.1,0),6.4,.52,M)
    box(.5,70,7.9,W,(3.3,24,3.95),bev=0);box(.56,70,1.0,mat('dado','#3a1a14',.5),(3.3,24,.5),bev=0);box(1.3,70,.9,M,(-2.2,24,6.85),bev=.03);box(6.4,70,.25,M,(.4,24,7.75),bev=0);w=mat('wood','#5a3820',.6)
    for i in range(36): box(5.8,.3,.34,w,(.5,-5+i*1.55,7.4),bev=.02)
    box(.95,3.6,.16,M,(2.1,2.6,.72),bev=.04);box(.75,.3,.68,M,(2.1,1.3,.34),bev=.03);box(.75,.3,.68,M,(2.1,3.9,.34),bev=.03)
    for p in [(1.95,2.0,.9),(2.14,2.05,.9),(2.05,2.03,1.05)]: scrollroll(p,(rad(90),0,rad(6)))
    for o in vase(h=1.15): obj('v',o,(2.1,3.55,.8),(0,0,rad(200)))
    for o in vase(h=1.5): obj('v',o,(2.35,6.2,0),(0,0,rad(120)))
    G=stone('grass','#8a8450','#6b5a36',.3,.95,.5,.1);grid('g',-120,-3.9,-20,160,240,300,lambda x,y:-1.1+1.4*(fbm(x/20,y/20)-.5)+np.maximum(0,-x-30)*.1,G)
    mo=mat('oleaf','#7c8a55',.55);mt=mat('trunk','#4a3a2c',.9);ol=[olive(mo,mt,12000,name='o%d'%i) for i in range(3)];cy=cypress(mat('leaf','#2e3d1d',.6))
    for k in range(38):
        x=random.uniform(-45,-8);y=random.uniform(0,90)
        for p in ol[k%3]: obj('ol',p,(x,y,-1.1),(0,0,k),random.uniform(.9,1.4))
    for i in range(7): obj('cy',cy,(-15-i*2.5,62+i*6,-.5),(0,0,i),1.6)
    sky(24,-75,.3,1,1.8,clouds=(2,2,0),cover=.52);sun(27,-62,7.5,'#ffd29a',.6);haze('#f0d2a8',420);cam((.35,-7.2,1.75),(-.55,10,2.35),26)
def horse(m,loc,s,rot=0,th=.06):
    import json
    c=bpy.data.curves.new('h','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=th;sp=c.splines.new('POLY');P=json.load(open(HERE+'/horse.json'));sp.points.add(len(P)-1)
    for a,(x,y) in zip(sp.points,P): a.co=(x/50,y/50,0,1)
    sp.use_cyclic_u=True;c.materials.append(m);return obj('h',c,loc,(rad(90),0,rot),s)
def cavebox(R):
    box(90,.2,70,mat('blk','#020101',1),(0,13,0),bev=0)
    f=lambda x,y:(fbm(x/3.2+4,y/3.2+2,6,True)-.5)*1.5
    w=grid('w',-14,14,-3,11,420,240,lambda x,y:f(x,y)*.45-np.maximum(0,np.abs(x)-7)**1.6*.35-np.maximum(0,y-6.5)**1.6*.4,R);w.rotation_euler=(rad(90),0,0);w.location=(0,9,0)
    grid('fl',-14,14,-14,10,300,260,lambda x,y:f(x+9,y)*.28-.05,R)
def cave1():
    R=stone('rock','#a87e5a','#5a3f2e',.5,.9,.6,.15);cavebox(R);flat('#3a2418',.5)
    B=mat('body','#2e1812',.9)
    for x,k in [(-3.3,1),(-.2,1.06),(2.9,.97)]:
        obj('p',lathe('p',smoothprof([(.78,0),(.72,.5),(.62,1.0),(.5,1.32),(.2,1.5),(.15,1.62)],8)+[(.01,1.63)],B,48),(x,1.4,-.1),(0,0,0),(k*.86,k*.72,k))
        obj('hd',lathe('hd',[(.27*math.sin(math.pi*i/24)+.001,-.34*math.cos(math.pi*i/24)) for i in range(25)],B,40),(x,1.4,1.86*k))
    h=horse(mat('pup','#111111',1),(-.02,-4.6,3.42),.62);h.visible_camera=False;light('SPOT',(0,-9,3.3),(0,9,3.6),9000,'#ff9a45',.07,spot_size=rad(62),spot_blend=.5)
    light('AREA',(-5,-3,6),(0,3,1),45,'#ff7a35',3);cam((.0,-6.6,2.5),(0,8,3.05),27)
def cave2():
    R=stone('rock','#a87e5a','#4f3628',.5,.9,.6,.15);cavebox(R);flat('#4a3020',.9)
    b=mat('br','#a8692c',.3,1);obj('bowl',lathe('bw',smoothprof([(.5,0),(.42,.08),(.14,.22),(.13,.5),(.6,.75),(1.0,1.1),(1.08,1.25)],8)+[(.95,1.2),(.01,.9)],b,80),(2.5,4.2,0))
    glowvol((2.5,4.2,1.1),3.1,.85,8);light('POINT',(2.5,3.9,2.3),(0,0,0),1700,'#ff8a3a',.4)
    for i in range(9): box(1.45,.7,.55,R,(-6+i*1.5,.4,.2),(0,0,random.uniform(-.03,.03)),.06);box(1.45,.66,.5,R,(-6.7+i*1.5,.4,.72),(0,0,random.uniform(-.03,.03)),.06)
    w=mat('pup','#7a4a28',.6);horse(w,(-2.1,1.0,2.75),.95,rad(-14),.05);obj('st',lathe('s',[(.045,0),(.045,2.2)],w,12),(-2.1,1.0,.2))
    light('AREA',(-5,-5,6),(-1,2,1),260,'#ff9a5a',3)
    cam((-.3,-6.9,3.0),(.2,4,2.15),27)
EXP={'cave1':.3,'cave2':.5,'thales':.5,'parmenides':.5,'socrates':.75,'heraclitus':.85,'democritus':.45,'plato':.45,'hero':.1}
S={k:v for k,v in globals().items() if callable(v) and getattr(v,'__module__','')=='__main__'}
if __name__=='__main__':
    for a in sys.argv[4:]:
        reset();t=time.time();S[a]();render(f'{HERE}/out/{a}.png',int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),EXP.get(a,0) if 'EXP' in globals() else 0);print('DONE',a,round(time.time()-t))
