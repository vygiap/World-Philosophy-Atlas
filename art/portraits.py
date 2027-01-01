"""Chuyển chân dung phẳng (portraits_*.js) sang lối mỹ thuật từng thời. python portraits.py LOI ten ...
LOI: kham (tranh khảm), kinh (kính màu), mocban (khắc gỗ), sondau (sơn dầu), khacdong (khắc đồng tô màu), catkhoi (áp phích cắt khối)
Đọc out/pt-TÊN.png, ghi img/pt-TÊN.webp (900x1200) và img/bust-TÊN.webp (640x640, cắt quanh mặt)."""
import os,sys,zlib
import numpy as np
from PIL import Image
from scipy import ndimage as nd
H=os.path.dirname(os.path.abspath(__file__))
def load(k,w=900): return np.asarray(Image.open(f'{H}/out/pt-{k}.png').convert('RGB').resize((w,w*4//3),Image.LANCZOS)).astype(float)
def nz(g,h,w,s): a=nd.zoom(g.randn(int(h/s)+3,int(w/s)+3),s,order=3)[:h,:w];return (a-a.mean())/a.std()
def lum(a): return (a@np.array([.3,.59,.11]))/255
def warp(im,g,amp,s):
    h,w=im.shape[:2];yy,xx=np.mgrid[0:h,0:w];a,b=amp*nz(g,h,w,s),amp*nz(g,h,w,s);return np.stack([nd.map_coordinates(im[...,c],[yy+a,xx+b],order=1,mode='nearest') for c in range(3)],-1)
def kham(k,g):
    from mosaic import tiles
    return tiles(Image.fromarray(load(k).astype(np.uint8)),zlib.crc32(k.encode())%999)
def grad(im,s=1.2):
    L=nd.gaussian_filter(im,(s,s,0));return np.sqrt(sum(nd.sobel(L[...,c],0)**2+nd.sobel(L[...,c],1)**2 for c in range(3)))
def kinh(k,g):
    """Kính màu: mảnh kính chia theo Voronoi, viền chì quanh mảng lớn, sáng từ phía sau."""
    from scipy.spatial import cKDTree
    im=load(k);h,w=im.shape[:2];yy,xx=np.mgrid[0:h,0:w];f=((xx-.52*w)/(.19*w))**2+((yy-.40*h)/(.19*h))**2
    P=g.rand(330,2)*[h,w];_,i=cKDTree(P).query(np.stack([yy,xx],-1),workers=2);e=np.zeros((h,w),bool);e[:,1:]|=i[:,1:]!=i[:,:-1];e[1:]|=i[1:]!=i[:-1];e&=f>1.25
    big=nd.gaussian_filter(im,(5,5,0));G=grad(im,2.2);edge=(G>(95+120*np.exp(-f*.8)));L,n=nd.label(edge);sz=nd.sum(edge,L,range(1,n+1));edge&=np.isin(L,1+np.nonzero(sz>900)[0]);edge=nd.binary_dilation(edge,iterations=1)
    lead=np.maximum(nd.gaussian_filter(nd.binary_dilation(e,iterations=2).astype(float),1.1),nd.gaussian_filter((edge&(f>.9)).astype(float),1.3)*1.1)
    tone=(.72+.6*g.rand(330))[i][...,None];tone=np.where((f<1.25)[...,None],.8,tone);hsv=im.mean(2,keepdims=True);sat=hsv+(im-hsv)*1.32
    out=sat*tone*(1+.06*nz(g,h,w,22)+.04*nz(g,h,w,4))[...,None];r=np.hypot((xx-.5*w)/w,(yy-.36*h)/h);out*=(1.22-.62*r)[...,None]
    dark=lum(im)<.13;ld=np.clip(lead,0,1)[...,None];bulb=nd.gaussian_filter(out*(1-ld)*(~dark)[...,None],(16,16,0))*.26
    return out*(1-ld)+np.array([20,18,24.])*ld+bulb
def hat(t,xx,yy,ang,step,wob=0):
    u=xx*np.cos(ang)+yy*np.sin(ang)+wob;ph=np.abs((u/step)%1-.5)*2;th=np.clip(1-t,0,1);return np.clip((th-ph)*step*.5+.5,0,1)*(th>.05)
def mocban(k,g):
    """Khắc gỗ nhiều bản: mảng màu phẳng lệch bản nhẹ, nét gạch mực nâu, thớ gỗ."""
    im=warp(load(k),g,1.1,18);h,w=im.shape[:2];yy,xx=np.mgrid[0:h,0:w];paper=np.array([240,226,194.]);ink=np.array([44,26,20.])
    L=nd.gaussian_filter(lum(im),2);sh=np.roll(im,(3,4),(0,1));col=paper*(sh/255)**.82;grain=nz(g,h,w,2)+.8*np.sin((yy+14*nz(g,h,w,120))/5.5);miss=np.clip((grain-1.55)*.7,0,1)*.5;col=col*(1-miss[...,None])+paper*miss[...,None]
    f=((xx-.52*w)/(.24*w))**2+((yy-.40*h)/(.24*h))**2;side=1.10-.36*np.clip((.5*w-xx)/(.5*w),0,1)-.16*np.clip((yy-.6*h)/(.4*h),0,1);t=np.clip(L*side*1.12+.10,0,1);wob=5*nz(g,h,w,70)
    a=hat(t,xx,yy,np.pi/2-.25,8.2,wob-((xx-.5*w)/60)**2*.6);b=hat(np.clip(t+.24,0,1),xx,yy,.7,8.6,wob)
    ln=np.clip(np.maximum(a*np.where(f<.5,.42,.8),b*.8),0,1);ln*=.62*np.clip(1-(nz(g,h,w,2)-1.1),0,1)
    ed=np.clip((grad(im,1.4)-120)/260,0,1)*.85;ln=np.maximum(ln,ed)[...,None];out=col*(1-ln)+ink*ln
    bd=np.minimum.reduce([xx,w-1-xx,yy,h-1-yy])+3*nz(g,h,w,14);out=np.where((bd<26)[...,None],paper,out);return np.where(((bd>=26)&(bd<32))[...,None],ink,out)
BUST={}
def save(k,im):
    o=Image.fromarray(np.clip(im,0,255).astype(np.uint8)).convert('RGB').resize((900,1200),Image.LANCZOS);o.save(f'{H}/../img/pt-{k}.webp',quality=82,method=5)
    cx,cy,r=BUST.get(k,(300,310,240));cx,cy,r=[v*1.5 for v in(cx,cy,r)];o.crop((int(cx-r),int(cy-r),int(cx+r),int(cy+r))).resize((640,640),Image.LANCZOS).save(f'{H}/../img/bust-{k}.webp',quality=82,method=5)
if __name__=='__main__':
    for k in sys.argv[2:]: save(k,globals()[sys.argv[1]](k,np.random.RandomState(zlib.crc32(k.encode())%2**31)));print(k,flush=True)
