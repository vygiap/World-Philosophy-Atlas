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

if __name__=='__main__':
    for n,k in enumerate(sys.argv[2:]): globals()[sys.argv[1]](k,11+n*3)
