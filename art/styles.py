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

if __name__=='__main__':
    for n,k in enumerate(sys.argv[2:]): globals()[sys.argv[1]](k,11+n*3)
