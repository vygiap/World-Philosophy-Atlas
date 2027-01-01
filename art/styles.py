"""Chuyển chân dung phẳng của faces.js sang phong cách từng thời. Cách dùng: python styles.py PHONG_CÁCH tên... → ../img/bust-TÊN.webp"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.spatial import cKDTree
W=720;yy,xx=np.mgrid[:W,:W].astype(float);rr=np.hypot(xx-360,yy-360)
def load(k):
    im=np.asarray(Image.open(f'out/face-{k}.png').convert('RGBA')).astype(float);g=lambda n:np.asarray(Image.open(f'out/{n}-{k}.png').convert('L'))>128
    return im[...,:3],im[...,3:]/255,g('head'),g('body')
def hx(h): return np.array([int(h[i:i+2],16) for i in(1,3,5)],float)
def save(im,k): Image.fromarray(np.clip(im,0,255).astype('uint8')).resize((640,640),Image.LANCZOS).save(f'../img/bust-{k}.webp',quality=86,method=5)
def smooth(seed,s):
    n=nd.gaussian_filter(np.random.RandomState(seed).randn(W,W),s);return n/n.std()
def edge(lab): e=np.zeros(lab.shape,bool);e[:,1:]|=lab[:,1:]!=lab[:,:-1];e[1:]|=lab[1:]!=lab[:-1];return e

def glass(k,seed):
    """Kính màu Trung cổ: mảnh kính trong suốt, viền chì, sáng từ phía sau."""
    im,a,head,body=load(k);g=np.random.RandomState(seed);isl=k in('avicenna','ibnrushd')
    # nền: hoa văn vòng tròn (Gothic) hoặc sao tám cánh (Hồi giáo)
    if isl:
        u=np.abs(((xx-360)/96+.5)%1-.5)*2;v=np.abs(((yy-360)/96+.5)%1-.5)*2;s=np.minimum(np.maximum(u,v),(u+v)/1.414);zone=np.where(s<.34,0,np.where(s<.66,1,2));cell=(np.floor((xx-360)/96+.5)*31+np.floor((yy-360)/96+.5)*7)*3+zone
        pal=[['#e9b53a','#f2d27a'],['#1c7d8c','#2a9aa0'],['#17408f','#1f55ae']]
    else:
        ang=((np.arctan2(yy-360,xx-360)/(2*np.pi)+1)*24);r=rr/52;zone=(np.floor(r+.35*np.cos(ang*np.pi*2))%3).astype(int);cell=np.floor(ang)*40+np.floor(r+.35*np.cos(ang*np.pi*2))
        pal=[['#1d3fa8','#2a55c8','#17328a'],['#b4202e','#cf3340'],['#1f4bb4','#3b74d8']]
    ids,inv=np.unique(cell,return_inverse=True);inv=inv.reshape(W,W);zo=nd.maximum(zone,inv,range(len(ids))).astype(int)
    col=np.array([hx(pal[z][g.randint(len(pal[z]))])*(.8+.45*g.rand()) for z in zo]);bg=col[inv];lead=nd.binary_dilation(edge(inv),iterations=2)
    # áo: chia mảnh Voronoi
    cl=body&~head;P=g.rand(520,2)*W;t,i=cKDTree(P).query(np.stack([yy,xx],-1));i=i.reshape(W,W);out=np.where(a>.5,im*np.where(head,.8,.98)[...,None],bg)
    q=(im//14).astype(int);lab=q[...,0]*400+q[...,1]*20+q[...,2];tone=(.78+.5*g.rand(520))[i][...,None]
    out=np.where(cl[...,None],out*tone,out);lead=np.where(body,False,lead);lead|=nd.binary_dilation(edge(i)&cl,iterations=1)
    for m,w in((head,5),(body,6)): lead|=nd.binary_dilation(edge(m),iterations=w)
    # viền giữa các mảng màu lớn trên đầu (mũ, râu, tóc)
    L=nd.gaussian_filter(im,(2,2,0));gr=np.sqrt(sum(nd.sobel(L[...,c],0)**2+nd.sobel(L[...,c],1)**2 for c in range(3)));lead|=(gr>250)&head
    out*=(1+.07*smooth(seed,16)+.05*smooth(seed+1,2.2))[...,None];out*=(1.16-.42*(rr/360)**2)[...,None]
    ring=(rr>318)&(rr<352);rc=np.floor((np.arctan2(yy-360,xx-360)/(2*np.pi)+1)*36).astype(int)
    out[ring]=np.array([hx('#e9b53a'),hx('#b4202e'),hx('#f4e4b0'),hx('#1f7a50')])[rc%4][ring]*(1+.08*smooth(seed+2,6))[ring][:,None]
    lead|=ring&nd.binary_dilation(edge(rc),iterations=2);lead|=(np.abs(rr-318)<4)|(rr>352)
    ld=nd.gaussian_filter(lead.astype(float),.9)[...,None];glow=nd.gaussian_filter(out*(1-ld),(9,9,0))*.22
    save(out*(1-ld)+np.array([22,20,24.])*ld+glow,k)

def lum(im): return (im@np.array([.3,.59,.11]))/255
def hatch(tone,ang,step,amp=1.0,wob=None):
    """Nét gạch: tối thì nét dày. tone 0 (đen) tới 1 (trắng)."""
    c,s=np.cos(ang),np.sin(ang);u=(xx*c+yy*s)+(wob if wob is not None else 0);ph=np.abs((u/step)%1-.5)*2;th=np.clip((1-tone)*amp,0,1)
    return np.clip((th-ph)*step*.55+.5,0,1)*(th>.06)
def frame(out,paper,ink,w=6):
    for r,t in((338,w),(326,1.6)): out=out*(1-np.clip(t/2+.5-np.abs(rr-r),0,1))[...,None]+ink*np.clip(t/2+.5-np.abs(rr-r),0,1)[...,None]
    return np.where((rr>341)[...,None],paper,out)
def engrave(k,seed):
    """Khắc đồng và khắc gỗ thời Phục hưng: nét gạch nâu, tô màu nhẹ."""
    im,a,head,body=load(k);paper=np.array([240,226,196.])*(1+.02*smooth(seed,1.2)+.02*smooth(seed+1,40))[...,None];ink=np.array([52,32,22.])
    L=lum(im);ball=1.06-.34*np.clip((xx-330)/330,0,1)-.10*np.clip((yy-400)/320,0,1);tone=np.where(body,np.clip(L*ball,0,1),1.0)
    wob=10*np.sin((xx-360)/120)*np.sin(yy/90);wf=-((xx-360)/46)**2*3
    h1=hatch(tone**.9,np.pi/2-.10,5.4,1.05,np.where(head,wf,wob));h2=hatch(np.clip(tone+.22,0,1),.62,5.6,.95,wob);h3=hatch(np.clip(tone+.42,0,1),-.62,5.6,.9)
    line=np.maximum(np.maximum(h1,h2),h3)*body
    g=nd.gaussian_filter(im,(1.1,1.1,0));e=np.sqrt(sum(nd.sobel(g[...,c],0)**2+nd.sobel(g[...,c],1)**2 for c in range(3)));ed=np.clip((e-90)/170,0,1)*body
    sk=nd.binary_dilation(edge(body),iterations=2)|(nd.binary_dilation(edge(head),iterations=1));ed=np.maximum(ed,nd.gaussian_filter(sk.astype(float),.7)*1.2)
    # nền: trời gạch ngang thưa dần, hai cột và cung tròn phối cảnh
    bt=np.clip(.52+.5*np.abs(yy-200)/420+.05*smooth(seed+3,30),0,1);bg=hatch(bt,np.pi/2,7,.95,4*np.sin(xx/60));arch=np.zeros((W,W))
    for R_ in(292,276,262): arch=np.maximum(arch,np.clip(1.4-np.abs(np.hypot(xx-360,np.minimum(yy-330,0))-R_),0,1)*(np.abs(xx-360)<=R_+2))
    bg=np.where(np.hypot(xx-360,np.minimum(yy-330,0))>277,hatch(np.full((W,W),.55),.8,6),bg);bg=np.maximum(bg,arch)*~body
    ln=np.clip(np.maximum(np.maximum(line,ed),bg),0,1)*(1-.16*np.clip(smooth(seed+5,1.0),0,2))
    wash=np.where(body[...,None],im,np.array([168,192,176.]));m=.62 if k else .6;col=paper*(1-m*body[...,None]-.28*(~body)[...,None])+np.clip(wash*1.06+18,0,255)*(m*body[...,None]+.28*(~body)[...,None])
    save(frame(col*(1-ln[...,None])+ink*ln[...,None],np.array([240,226,196.]),ink),k)

def oil(k,seed):
    """Sơn dầu Baroque: nền tối, ánh sáng xiên, vết cọ, rạn sơn, khung vàng."""
    im,a,head,body=load(k);g=np.random.RandomState(seed)
    bgc=np.array([46,32,22.])*(1+.55*np.exp(-(((xx-250)/230)**2+((yy-300)/260)**2)))[...,None]*(1+.10*smooth(seed,14)+.05*smooth(seed+1,3))[...,None]
    L=nd.gaussian_filter(body.astype(float),1.2)[...,None]
    # ánh sáng từ trái phía trên, nửa phải chìm vào tối
    hd=nd.gaussian_filter(head.astype(float),26);gy,gx=np.gradient(hd);rel=np.clip(-(gx*-.8+gy*-.5)*60,-1,1)
    lit=np.clip(1.10-.0021*(xx-300)-.0007*np.maximum(yy-330,0)+.30*rel,.16,1.25);lit=np.where(head,lit,lit*.78)
    warm=np.array([1.04,.95,.80]);p=nd.gaussian_filter(im,(1.5,1.5,0))*lit[...,None]**1.25*warm*.92
    out=bgc*(1-L)+p*L
    # vết cọ: làm nhoè theo hướng rồi gợn
    u=smooth(seed+2,1.0);st=nd.gaussian_filter(u,(0.6,5));st/=st.std();s2=nd.gaussian_filter(smooth(seed+3,1.0),(4,.8));s2/=s2.std();ori=np.clip(.5+.5*smooth(seed+4,30),0,1);rel2=st*ori+s2*(1-ori);out*=(1+.045*rel2)[...,None]
    out=nd.median_filter(out,size=(4,4,1))*.6+out*.4;P=g.rand(1500,2)*W;t,i=cKDTree(P).query(np.stack([yy+4*smooth(seed+6,5),xx+4*smooth(seed+7,5)],-1));cr=nd.gaussian_filter(edge(i).astype(float),.6);out*=(1-.22*cr)[...,None]
    out=out*1.06+6;ang=np.arctan2(yy-360,xx-360);r=rr
    prof=np.interp(r,[300,306,314,322,330,338,344,352],[.25,.95,.55,1.1,.6,.9,.5,.2]);orn=1+.28*np.sin(ang*60)*(np.abs(r-322)<7)+.12*np.sin(ang*20)*(np.abs(r-338)<6);lg=1+.35*(-np.cos(ang)*.6-np.sin(ang)*.8);gold=np.array([214,164,74.])*(prof*orn*lg)[...,None]*(1+.06*smooth(seed+8,2))[...,None]
    fr=np.clip((r-299)/2,0,1)[...,None];out=out*(1-fr)+gold*fr;sh=np.clip(1-(r-272)/30,0.45,1);out=np.where((r<300)[...,None],out*sh[...,None],out);save(out,k)

def jasper(k,seed):
    """Gốm jasper kiểu Wedgwood: chân dung nổi màu trắng trên nền xanh."""
    im,a,head,body=load(k);L=lum(im);A=a[...,0]
    dt=nd.distance_transform_edt(body);dh=nd.distance_transform_edt(head)
    dome=lambda d,R:np.sqrt(np.clip(1-(1-np.clip(d/R,0,1))**2,0,1))*R
    neck=body&(np.abs(xx-360)<70)&(yy>470)&(yy<600);H=nd.gaussian_filter(dome(dt,55)*.5+dome(nd.distance_transform_edt(head|neck),110)*.62,7)+nd.gaussian_filter(L,1.3)*9+nd.gaussian_filter(L,4)*9
    # vòng hoa nguyệt quế và chuỗi hạt ở viền
    ang=np.arctan2(yy-360,xx-360);R=np.zeros((W,W));n=44
    for s in(-1,1):
        u=(ang/(2*np.pi)*n*1.0)%1-.5;v=(rr-(318+s*9))/9;d=(u*1.5+s*v*.28)**2/.16+(v)**2;R=np.maximum(R,np.sqrt(np.clip(1-d,0,1))*7)
    bu=((ang/(2*np.pi)*96)%1-.5)*(2*np.pi*286/96);R=np.maximum(R,np.sqrt(np.clip(1-(bu**2+(rr-286)**2)/36,0,1))*6);R=np.maximum(R,np.clip(5-np.abs(rr-343),0,4))
    inside=rr<276;H=np.where(inside,H*A,0)+R;cov=np.clip(np.where(inside,A,0)+np.clip(R/3,0,1),0,1)
    H=nd.gaussian_filter(H,1.1);gy,gx=np.gradient(H);nz=1/np.sqrt(gx**2+gy**2+1);sh=np.clip((gx*.55+gy*.65+.62)*nz/ .95,0,1.5)
    blue=np.array([84,124,166.])*(1+.02*smooth(seed,1)+.025*smooth(seed+1,24))[...,None]*(1.06-.16*(rr/360)**2)[...,None]
    ao=nd.gaussian_filter(cov,9);shd=np.roll(np.roll(nd.gaussian_filter(cov,5),7,0),5,1);blue*=(1-.33*np.clip(shd-cov,0,1))[...,None]
    thick=np.clip(H/16,0,1)[...,None];white=np.array([250,246,236.])*thick+np.array([196,212,226.])*(1-thick)
    rel=white*(.50+.56*sh)[...,None]*(1+.012*smooth(seed+2,1))[...,None]
    # mắt, môi, tóc vẫn đọc được: giữ một chút sắc độ gốc
    k2=np.clip(nd.gaussian_filter(L,.8)*1.5,0,1)[...,None];dm=(body&inside)[...,None];rel=np.where(dm,rel*(.45+.55*k2)+np.array([52,82,120.])*(1-k2)*.5,rel);G=nd.gaussian_filter(im,(1.5,1.5,0));ed=np.sqrt(sum(nd.sobel(G[...,c],0)**2+nd.sobel(G[...,c],1)**2 for c in range(3)));ed=nd.gaussian_filter(np.clip((ed-45)/240,0,1),.7)[...,None]*dm;rel=rel*(1-.55*ed)+np.array([60,92,130.])*.55*ed
    c=nd.gaussian_filter(cov,.8)[...,None];save(blue*(1-c)+rel*c,k)

def litho(k,seed):
    """In thạch bản thế kỷ 19: hạt phấn chì đen trên giấy xám, một màu than hồng."""
    im,a,head,body=load(k);g=np.random.RandomState(seed);paper=np.array([224,219,204.])*(1+.018*smooth(seed,1.1)+.02*smooth(seed+1,45))[...,None];ink=np.array([34,33,36.])
    L=lum(nd.gaussian_filter(im,(.9,.9,0)));ball=1.12-.50*np.clip((xx-340)/190,0,1)-.14*np.clip((yy-420)/300,0,1);tone=np.clip(L*np.where(head,ball,ball*.92),0,1)
    # nền: khói cuộn, mặt trời than hồng lệch một bên
    n=sum(smooth(seed+5+i,s)*w for i,(s,w) in enumerate([(60,.5),(26,.32),(11,.18)]));bg=np.clip(.62+.17*n-.28*np.clip((yy-300)/360,0,1)+.1*np.clip((260-xx)/260,0,1),.08,1)
    bg-=.25*np.exp(-nd.distance_transform_edt(~body)/16.)
    t=np.clip(np.where(body,np.where(head,np.clip(tone*1.12+.04,0,1),tone),bg),0,1);t=np.clip(t,0,1);gr=.5+(.15*smooth(seed+20,.8)+.10*smooth(seed+21,1.9))*np.where(head,.55,.9);crayon=np.clip((gr+.12-t**.82*.98)*6+.25,0,1)*np.clip((1.02-t)*3,0,1)
    st=hatch(np.clip(t+.28,0,1),.9,4.6,.8,3*smooth(seed+22,14));blk=np.maximum(crayon,st*.75)
    G=nd.gaussian_filter(im,(1.1,1.1,0));e=np.sqrt(sum(nd.sobel(G[...,c],0)**2+nd.sobel(G[...,c],1)**2 for c in range(3)));blk=np.maximum(blk,np.clip((e-110)/170,0,1)*body*.95)
    sun=(np.hypot(xx-212,yy-236)<118+2*smooth(seed+30,6))&~body;em=np.array([226,96,58.])
    base=paper.copy();fl=(head&(im[...,0]>im[...,2]*1.12)&(L>.42));base=np.where(fl[...,None],paper*np.array([1.0,.95,.88]),base)
    s=nd.gaussian_filter(sun.astype(float),1.2)[...,None]*(.9+.06*smooth(seed+31,1.2))[...,None];base=base*(1-s)+em*s
    out=base*(1-blk[...,None]*.93)+ink*blk[...,None]*.93;save(frame(out,paper,ink,7),k)

PO={'husserl':('#ffcf33','#2b5d8c',0),'russell':('#d8432a','#17324d',1),'wittgenstein':('#2f7f78','#1d1b1a',2),'heidegger':('#8a9a3c','#2b2a20',3),'sartre':('#d8432a','#1d1b1a',4),'arendt':('#ffcf33','#17324d',5),'beauvoir':('#2b5d8c','#7c1f2a',1),'rawls':('#2f7f78','#17324d',0),'foucault':('#ffcf33','#1d1b1a',3)}
def poster(k,seed):
    """Áp phích hiện đại thế kỷ 20: vài mảng màu phẳng, hình học, hạt chấm in lưới."""
    im,a,head,body=load(k);c1,dk,mode=PO[k];c1=hx(c1);dk=hx(dk);cream=np.array([247,240,222.]);x=xx-360;y=yy-360
    sk=(im[...,0]>im[...,2]*1.18)&(lum(im)>.45)&head;L=nd.gaussian_filter(lum(im),1.3);half=x>6+.0*y
    bg=np.broadcast_to(cream,(W,W,3)).copy();red=hx('#d8432a') if not np.allclose(c1,hx('#d8432a')) else hx('#ffcf33')
    def put(m,c): bg[m]=c
    if mode==0: put(np.hypot(x,y)<300,c1);put((np.hypot(x,y)<300)&(x+y>120),red);put(np.abs(np.hypot(x,y)-318)<7,dk)
    if mode==1: put(y<-.9*x-60,c1);put((np.abs(y+.9*x+20)<16)|(np.abs(y+.9*x-40)<7),dk);put(np.hypot(x-190,y+190)<74,red)
    if mode==2: put((np.abs(x)<262)&(np.abs(y+20)<262),c1);put((x>90)&(np.abs(x)<262)&(y<-90)&(y>-282),cream*.98);put((np.abs(x-90)<6)&(np.abs(y+20)<262)|((np.abs(y+90)<6)&(np.abs(x)<262)),dk)
    if mode==3: t=(np.floor((np.arctan2(y-60,x)/(2*np.pi)+1)*24)%2==0);put(t,c1);put(np.hypot(x,y+60)<205,red if k!='heidegger' else hx('#e6b84a'))
    if mode==4: put(x<0,c1);put((np.hypot(x-60,y+120)<110)&(x>0),hx('#ffcf33'));[put((np.abs(y-d)<7)&(x<0),cream) for d in range(-330,360,44)]
    if mode==5: [put(np.hypot(x+150,y-120)<r,c) for r,c in((520,c1),(430,red),(340,cream),(250,c1))]
    out=bg;B=body&~head
    # áo: hai mảng; tóc: màu đậm; da: hai sắc, phần bóng là chấm lưới
    q=im.copy();cl=lum(im);coat=np.where((cl>.72)[...,None],cream,np.where((im[...,0]>im[...,2]*1.9)[...,None]&(cl<.45)[...,None],red,np.where((cl<.17)[...,None],dk*.72,dk)))
    hair=np.where((cl>.60)[...,None],cream*.97,np.where((cl>.36)[...,None],dk*.55+cream*.45,dk));u=((xx+yy)/7.2)%1-.5;v=((xx-yy)/7.2)%1-.5;sh=np.clip((x+40)/150,0,1)*.62+np.clip(.72-L,0,1)*.9;dot=(u*u+v*v<sh*.30)
    skin=np.where(dot[...,None],np.array([222,128,92.]),np.array([250,214,180.]));dark=(cl<.34);skin=np.where(dark[...,None],dk,skin)
    r_=128 if k!='foucault' else 400;hue=(im[...,0]>im[...,2]*1.10);sk2=(head&hue&(np.hypot(x,(y-5)/1.30)<r_)&(cl>.40))|(hue&(np.abs(x)<62)&(y>95)&(y<260)&(cl>.36)&(im[...,1]>im[...,0]*.55)&(im[...,0]<im[...,2]*3)&(head|(cl<.80)))
    if k=='foucault': coat=np.where((cl<.72)[...,None],dk,hx('#d9cfb8'))
    sk2|=hue&(np.abs(np.abs(x)-138)<16)&(np.abs(y-10)<40)&(cl>.45)&(cl<.86)
    f=np.where(B[...,None],coat,np.where(sk2[...,None],skin,hair));f=np.where((head&(cl>.9))[...,None],cream,f)
    ol=nd.binary_dilation(body,iterations=5)&~body;out=np.where(body[...,None],f,out);out=np.where(ol[...,None],cream,out)
    out=nd.gaussian_filter(out,(.7,.7,0))*(1+.018*smooth(seed,1)+.014*smooth(seed+1,7))[...,None];save(out,k)

if __name__=='__main__':
    for n,k in enumerate(sys.argv[2:]): globals()[sys.argv[1]](k,11+n*3)
