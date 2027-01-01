import bpy, math, random, sys
import numpy as np
from mathutils import Vector
rad=math.radians
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    random.seed(4); np.random.seed(4)
    s=bpy.context.scene; s.world=bpy.data.worlds.new('w'); return s
def hexc(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)+(1,)
# ---------- noise ----------
_P=np.random.RandomState(7).rand(256,256)
def vnoise(x,y):
    xi=np.floor(x).astype(int);yi=np.floor(y).astype(int);fx=x-xi;fy=y-yi
    fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy);g=lambda a,b:_P[a%256,b%256]
    return (g(xi,yi)*(1-fx)+g(xi+1,yi)*fx)*(1-fy)+(g(xi,yi+1)*(1-fx)+g(xi+1,yi+1)*fx)*fy
def fbm(x,y,o=6,ridge=False):
    t=0;a=.5
    for i in range(o):
        n=vnoise(x*2**i+i*17.3,y*2**i+i*9.1)
        t=t+a*(1-abs(2*n-1) if ridge else n);a*=.5
    return t
# ---------- materials ----------
def mat(name,col,rough=.7,metal=0,**kw):
    m=bpy.data.materials.new(name);b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=hexc(col) if isinstance(col,str) else col
    b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    for k,v in kw.items(): b.inputs[k.replace('_',' ')].default_value=v
    return m
def N(m,t,**kw):
    n=m.node_tree.nodes.new(t)
    for k,v in kw.items(): setattr(n,k,v)
    return n
def noise(m,scale,detail=8,rough=.6,coord='Object',stretch=None):
    tc=N(m,'ShaderNodeTexCoord');n=N(m,'ShaderNodeTexNoise')
    n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=detail;n.inputs['Roughness'].default_value=rough
    src=tc.outputs[coord]
    if stretch:
        mp=N(m,'ShaderNodeMapping');mp.inputs['Scale'].default_value=stretch;m.node_tree.links.new(src,mp.inputs[0]);src=mp.outputs[0]
    m.node_tree.links.new(src,n.inputs['Vector']);return n.outputs[0]
def ramp(m,src,stops):
    r=N(m,'ShaderNodeValToRGB');e=r.color_ramp.elements
    while len(e)<len(stops): e.new(.5)
    for el,(p,c) in zip(e,stops): el.position=p;el.color=hexc(c)
    m.node_tree.links.new(src,r.inputs[0]);return r.outputs[0]
def bump(m,src,strength=.3,dist=.1):
    b=N(m,'ShaderNodeBump');b.inputs['Strength'].default_value=strength;b.inputs['Distance'].default_value=dist
    m.node_tree.links.new(src,b.inputs['Height']);p=m.node_tree.nodes['Principled BSDF']
    m.node_tree.links.new(b.outputs[0],p.inputs['Normal'])
def stone(name,a,b,scale=1.2,rough=.75,bm=.35,dist=.05):
    m=mat(name,a,rough);o=noise(m,scale,12,.68);p=m.node_tree.nodes['Principled BSDF']
    m.node_tree.links.new(ramp(m,o,[(.32,b),(.62,a)]),p.inputs['Base Color'])
    bump(m,noise(m,scale*6,12,.7),bm,dist);return m
def marble(name='marble',base='#efe6d8',vein='#a99a8c',scale=1.1,rough=.28):
    m=mat(name,base,rough);p=m.node_tree.nodes['Principled BSDF']
    o=noise(m,scale,14,.72);L=m.node_tree.links
    a=N(m,'ShaderNodeMath',operation='SUBTRACT');a.inputs[1].default_value=.5;L.new(o,a.inputs[0])
    c=N(m,'ShaderNodeMath',operation='ABSOLUTE');L.new(a.outputs[0],c.inputs[0])
    L.new(ramp(m,c.outputs[0],[(0,vein),(.03,base),(.3,base)]),p.inputs['Base Color'])
    p.inputs['Subsurface Weight'].default_value=.08;return m
def haze(col,k,skip=()):
    for m in bpy.data.materials:
        if m.name in skip or m.name.split('.')[0] in skip or not m.node_tree: continue
        t=m.node_tree;out=t.nodes.get('Material Output')
        if not out or not out.inputs[0].links: continue
        src=out.inputs[0].links[0].from_socket
        cd=t.nodes.new('ShaderNodeCameraData');d=t.nodes.new('ShaderNodeMath');d.operation='DIVIDE';d.inputs[1].default_value=-k
        e=t.nodes.new('ShaderNodeMath');e.operation='EXPONENT';f=t.nodes.new('ShaderNodeMath');f.operation='SUBTRACT';f.inputs[0].default_value=1
        em=t.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=hexc(col);mx=t.nodes.new('ShaderNodeMixShader')
        lp=t.nodes.new('ShaderNodeLightPath');g=t.nodes.new('ShaderNodeMath');g.operation='MULTIPLY'
        L=t.links;L.new(cd.outputs['View Distance'],d.inputs[0]);L.new(d.outputs[0],e.inputs[0]);L.new(e.outputs[0],f.inputs[1])
        L.new(f.outputs[0],g.inputs[0]);L.new(lp.outputs['Is Camera Ray'],g.inputs[1]);L.new(g.outputs[0],mx.inputs[0])
        L.new(src,mx.inputs[1]);L.new(em.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],out.inputs[0])
# ---------- geometry ----------
def obj(name,data,loc=(0,0,0),rot=(0,0,0),sc=(1,1,1)):
    o=bpy.data.objects.new(name,data);o.location=loc;o.rotation_euler=rot;o.scale=sc if not isinstance(sc,(int,float)) else (sc,)*3
    bpy.context.scene.collection.objects.link(o);return o
def mesh(name,v,f,m=None,smooth=False):
    d=bpy.data.meshes.new(name);d.from_pydata([tuple(map(float,x)) for x in v],[],[tuple(map(int,x)) for x in f]);d.update()
    if m: d.materials.append(m)
    if smooth: d.polygons.foreach_set('use_smooth',[True]*len(d.polygons))
    return d
def box(sx,sy,sz,m,loc=(0,0,0),rot=(0,0,0),bev=.02,name='box'):
    x,y,z=sx/2,sy/2,sz/2
    v=[(a,b,c) for c in(-z,z) for a,b in((-x,-y),(x,-y),(x,y),(-x,y))]
    o=obj(name,mesh(name,v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m),loc,rot)
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3
    return o
def lathe(name,prof,m,seg=96,rf=None,smooth=True):
    """prof: [(r,z)], rf(theta,z)->radius factor"""
    v=[];f=[];uv=[]
    for r,z in prof:
        for j in range(seg):
            t=2*math.pi*j/seg;q=r*(rf(t,z) if rf else 1);v.append((q*math.cos(t),q*math.sin(t),z))
    for i in range(len(prof)-1):
        for j in range(seg): f.append((i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j))
    return mesh(name,v,f,m,smooth)
def smoothprof(pts,n=12):
    out=[];P=[pts[0]]+list(pts)+[pts[-1]]
    for i in range(1,len(P)-2):
        for k in range(n):
            t=k/n;a,b,c,d=P[i-1:i+3]
            out.append(tuple(.5*((2*b[q])+(-a[q]+c[q])*t+(2*a[q]-5*b[q]+4*c[q]-d[q])*t*t+(-a[q]+3*b[q]-3*c[q]+d[q])*t**3) for q in(0,1)))
    return out+[pts[-1]]
def doric(h,r,m,broken=None):
    fl=lambda t,z:1-.075*abs(math.sin(10*t))
    n=24;hh=(broken or 1)*h*.92
    prof=[(r*(1-.22*(z/(h*.92))**1.5),z) for z in [hh*i/n for i in range(n+1)]]
    if broken:
        d=lathe('shaft',prof+[(0.01,hh)],m,160,fl)
        for v in d.vertices:
            if v.co.z>hh*.97: v.co.z+=.35*r*(vnoise(np.array(v.co.x*3/r+5),np.array(v.co.y*3/r+5))-.5)*2
        return [d]
    shaft=lathe('shaft',prof,m,160,fl);rt=prof[-1][0]
    cap=lathe('cap',[(rt,hh),(rt*1.04,hh+.01*h),(rt*1.3,hh+.03*h),(rt*1.42,hh+.045*h),(rt*1.38,hh+.05*h),(0.01,hh+.05*h)],m,64)
    return [shaft,cap]
def put_col(parts,loc,h,r,m,sc=1,cap=True):
    for d in parts: obj('col',d,loc,(0,0,random.random()*.3),sc)
    if cap and len(parts)>1: box(2.35*r*sc,2.35*r*sc,.035*h*sc,m,(loc[0],loc[1],loc[2]+h*.985*sc),bev=.01*sc,name='abacus')
def temple(m,loc=(0,0,0),rot=0,nx=6,ny=11,sp=2.5,h=6,r=.55,roof=True,inner=None,tile=None):
    before=set(bpy.data.objects)
    W=(nx-1)*sp;D=(ny-1)*sp;parts=doric(h,r,m)
    for i in range(3): box(W+2.4+1.1*(2-i),D+2.4+1.1*(2-i),.42,m,(0,0,-.21-.42*(2-i)),bev=.03)
    for i in range(nx):
        for j in range(ny):
            if i in(0,nx-1) or j in(0,ny-1): put_col(parts,(i*sp-W/2,j*sp-D/2,0),h,r,m)
    for s in(-1,1):
        box(W+1.3,1.1,.8,m,(0,s*D/2,h+.4));box(1.1,D+1.3,.8,m,(s*W/2,0,h+.4))
        box(W+1.2,1.0,.85,m,(0,s*D/2,h+1.23));box(1.0,D+1.2,.85,m,(s*W/2,0,h+1.23))
        box(W+1.35,1.15,.09,m,(0,s*D/2,h+.83));box(1.15,D+1.35,.09,m,(s*W/2,0,h+.83))
        for i in range(2*nx-1): 
            for q in(-.17,0,.17): box(.12,.1,.8,m,(i*sp/2-W/2+q,s*(D/2+.53),h+1.24),bev=.02)
        for j in range(2*ny-1):
            for q in(-.17,0,.17): box(.1,.12,.8,m,(s*(W/2+.53),j*sp/2-D/2+q,h+1.24),bev=.02)
    box(W+2.1,D+2.1,.28,m,(0,0,h+1.8),bev=.04)
    if inner: box(W-2*sp+.6,D-2*sp,h+.4,inner,(0,0,h/2),bev=0)
    if roof:
        w=W/2+1.15;d=D/2+1.1;z0=h+1.94;p=w*.27
        for s in(-1,1):
            y=s*(d-.45);yy=s*(d-.1)
            obj('tymp',mesh('t',[(-w,y,z0),(w,y,z0),(0,y,z0+p)],[(0,1,2)],m))
        for s in(-1,1):
            L=math.hypot(w+.2,p);a=math.atan2(p,w)
            box(L+.15,2*d+.3,.22,tile or m,(s*w/2,0,z0+p/2+.16),(0,s*a,0),bev=.03)
            n=int(2*d/.55)
            for k in range(n): box(L+.1,.1,.1,tile or m,(s*w/2,-d+(k+.5)*2*d/n,z0+p/2+.3),(0,s*a,0),bev=.02)
    e=obj('temple',None,loc,(0,0,rot))
    for o in set(bpy.data.objects)-before-{e}: o.parent=e
    return e
def grid(name,x0,x1,y0,y1,nx,ny,hf,m):
    X,Y=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(y0,y1,ny));Z=hf(X,Y)
    v=np.stack([X.ravel(),Y.ravel(),Z.ravel()],1);i=np.arange((ny-1)*nx).reshape(ny-1,nx)[:,:-1].ravel()
    return obj(name,mesh(name,v,np.stack([i,i+1,i+nx+1,i+nx],1),m,True))
def leaves(name,pts,size,m,up=.3):
    v=[];f=[]
    for p in pts:
        a=Vector(np.random.normal(size=3)).normalized();b=a.cross(Vector(np.random.normal(size=3))).normalized();s=size*random.uniform(.6,1.3)
        p=Vector(p);k=len(v);v+=[p-a*s,p+b*s*.38,p+a*s,p-b*s*.38];f.append((k,k+1,k+2,k+3))
    return mesh(name,v,f,m)
def cypress(m,n=9000,h=7,w=.85):
    z=np.random.rand(n)**.85;r=w*np.sin(np.pi*np.clip(z,.02,1)**.62)**.8*(.72+.35*np.random.rand(n));t=np.random.rand(n)*6.283
    r*=1+.18*np.sin(t*5+z*19);return leaves('cyp',np.stack([r*np.cos(t),r*np.sin(t),z*h+.2],1),.16,m)
def olive(ml,mt,n=9000,R=2.1,name='ol'):
    c=[(random.uniform(-1,1)*R*.75,random.uniform(-1,1)*R*.75,random.uniform(2.2,3.9),random.uniform(.55,1.0)*R*.5) for _ in range(13)]
    p=[]
    for i in range(n):
        a=random.choice(c);d=np.random.normal(size=3);d/=np.linalg.norm(d);p.append((a[0]+d[0]*a[3],a[1]+d[1]*a[3],a[2]+d[2]*a[3]*.75))
    L=leaves(name,p,.15,ml)
    cu=bpy.data.curves.new('tr','CURVE');cu.dimensions='3D';cu.bevel_depth=1;cu.bevel_resolution=3
    for a in c[:8]:
        s=cu.splines.new('BEZIER');s.bezier_points.add(2)
        for bp,(co,r) in zip(s.bezier_points,[((0,0,-.2),.26),((a[0]*.25+random.uniform(-.2,.2),a[1]*.25,1.3),.17),((a[0]*.9,a[1]*.9,a[2]),.04)]):
            bp.co=co;bp.radius=r;bp.handle_left_type=bp.handle_right_type='AUTO'
    cu.materials.append(mt);return [L,cu]
def sea(m=None,size=3000,z=0,scale=.35,strength=.35,col='#0c3a4d'):
    m=m or mat('sea',col,.06,Specular_IOR_Level=.6);L=m.node_tree.links
    a=noise(m,scale,10,.62,'Object',(1,2.2,1));bump(m,a,strength,.6)
    return obj('sea',mesh('sea',[(-size,-size,z),(size,-size,z),(size,size,z),(-size,size,z)],[(0,1,2,3)],m))
# ---------- light, camera, render ----------
def sky(elev,rot,strength=.25,air=1,dust=1.5,clouds=None,cover=.52,disc=False,ctint='#ffd9b8',cst=1.4):
    w=bpy.context.scene.world;t=w.node_tree;bg=t.nodes.get('Background') or t.nodes.new('ShaderNodeBackground');out=t.nodes.get('World Output') or t.nodes.new('ShaderNodeOutputWorld')
    t.links.new(bg.outputs[0],out.inputs[0])
    s=t.nodes.new('ShaderNodeTexSky');s.sky_type='MULTIPLE_SCATTERING';s.sun_elevation=rad(elev);s.sun_rotation=rad(rot);s.sun_disc=disc;s.air_density=air;s.aerosol_density=dust
    bg.inputs[1].default_value=strength;c=s.outputs[0]
    if clouds:
        tc=t.nodes.new('ShaderNodeTexCoord');sp=t.nodes.new('ShaderNodeSeparateXYZ');t.links.new(tc.outputs['Generated'],sp.inputs[0])
        ad=t.nodes.new('ShaderNodeMath');ad.operation='ADD';ad.inputs[1].default_value=.12;t.links.new(sp.outputs[2],ad.inputs[0])
        dv=t.nodes.new('ShaderNodeVectorMath');dv.operation='DIVIDE';cb=t.nodes.new('ShaderNodeCombineXYZ')
        for i in range(3): t.links.new(ad.outputs[0],cb.inputs[i])
        t.links.new(tc.outputs['Generated'],dv.inputs[0]);t.links.new(cb.outputs[0],dv.inputs[1])
        mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,0);mp.inputs['Location'].default_value=clouds;t.links.new(dv.outputs[0],mp.inputs[0])
        n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.9;n.inputs['Detail'].default_value=12;n.inputs['Roughness'].default_value=.58;n.inputs['Distortion'].default_value=.4;t.links.new(mp.outputs[0],n.inputs['Vector'])
        r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=cover;r.color_ramp.elements[1].position=cover+.25;t.links.new(n.outputs[0],r.inputs[0])
        mx=t.nodes.new('ShaderNodeMix');mx.data_type='RGBA';t.links.new(r.outputs[0],mx.inputs[0]);t.links.new(c,mx.inputs[6]);mx.inputs[7].default_value=tuple(q*cst/strength for q in hexc(ctint)[:3])+(1,);c=mx.outputs[2]
    t.links.new(c,bg.inputs[0]);return bg
def flat(col,st=1):
    t=bpy.context.scene.world.node_tree;bg=t.nodes.get('Background') or t.nodes.new('ShaderNodeBackground');out=t.nodes.get('World Output') or t.nodes.new('ShaderNodeOutputWorld')
    t.links.new(bg.outputs[0],out.inputs[0]);bg.inputs[0].default_value=hexc(col);bg.inputs[1].default_value=st
def light(kind,loc,target,power,col='#ffffff',size=1,**kw):
    l=bpy.data.lights.new('l',kind);l.energy=power;l.color=hexc(col)[:3]
    if kind=='SUN': l.angle=rad(size)
    elif kind=='AREA': l.size=size
    else: l.shadow_soft_size=size
    for k,v in kw.items(): setattr(l,k,v)
    d=Vector(target)-Vector(loc);return obj('l',l,loc,d.to_track_quat('-Z','Y').to_euler())
def sun(elev,az,power,col,size=.8):
    """az: compass direction the light comes FROM, 0=+Y, 90=+X"""
    d=Vector((math.sin(rad(az))*math.cos(rad(elev)),math.cos(rad(az))*math.cos(rad(elev)),math.sin(rad(elev))))
    return light('SUN',d*50,(0,0,0),power,col,size)
def cam(loc,tgt,lens=35,fstop=None,focus=None):
    c=bpy.data.cameras.new('c');c.lens=lens;c.clip_end=9000
    if fstop: c.dof.use_dof=True;c.dof.aperture_fstop=fstop;c.dof.focus_distance=focus or (Vector(tgt)-Vector(loc)).length
    o=obj('cam',c,loc,(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler());bpy.context.scene.camera=o;return o
def render(path,w,h,samples,exposure=0,look='AgX - Medium High Contrast',bounces=6):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=samples;s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE'
    s.cycles.max_bounces=bounces;s.cycles.adaptive_threshold=.03;s.cycles.sample_clamp_indirect=4
    s.view_settings.view_transform='AgX'
    try: s.view_settings.look=look
    except Exception as e: print('look',e)
    s.view_settings.exposure=exposure
    s.render.resolution_x=w;s.render.resolution_y=h;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.filepath=path
    bpy.ops.render.render(write_still=True)
