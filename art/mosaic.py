"""Ghép tranh phẳng thành tranh khảm La Mã. Cách dùng: python mosaic.py VÀO.png RA.webp [hạt]"""
import sys,math,heapq,random
import numpy as np
from PIL import Image
from scipy import ndimage as nd
def mosaic(src,dst,seed=1):
    random.seed(seed);rng=np.random.RandomState(seed);im=np.asarray(Image.open(src).convert('RGB')).astype(float);H,W,_=im.shape
    q=(im//10).astype(int);lab=q[...,0]*10000+q[...,1]*100+q[...,2]
    e=np.zeros((H,W),bool);e[:,1:]|=np.abs(np.diff(im,axis=1)).sum(2)>26;e[1:]|=np.abs(np.diff(im,axis=0)).sum(2)>26
    L,n=nd.label(e,np.ones((3,3)));sz=nd.sum(e,L,range(1,n+1));e&=np.isin(L,1+np.nonzero(sz>12)[0])
    d=nd.distance_transform_edt(~e);ds=nd.gaussian_filter(d,2.2);gy,gx=np.gradient(ds)
    # mặt dùng viên nhỏ, nền dùng viên lớn
    yy,xx=np.mgrid[:H,:W];f=((xx-W*.5)/(W*.17))**2+((yy-H*.43)/(H*.2))**2;T=np.where(f<1,6.4,np.where(f<2.6,8,10.5))*W/720
    occ=np.zeros((H,W),bool);out=np.tile(np.array([92,78,64.]),(H,W,1))*(1+.05*rng.randn(H,W,1))
    def tile(x,y,t,lim,asp):
        a=math.atan2(gy[int(y),int(x)],gx[int(y),int(x)]);c,s=math.cos(a),math.sin(a);r=int(t)+2;x0,x1,y0,y1=max(0,int(x)-r),min(W,int(x)+r+1),max(0,int(y)-r),min(H,int(y)+r+1)
        X,Y=xx[y0:y1,x0:x1]-x,yy[y0:y1,x0:x1]-y;u=X*c+Y*s;v=-X*s+Y*c;m=(np.abs(u)<t*.46)&(np.abs(v)<t*.46*asp);k=m.sum()
        if k<4 or (occ[y0:y1,x0:x1]&m).sum()>lim*k: return None
        m&=~occ[y0:y1,x0:x1];core=m&(np.abs(u)<t*.3)&(np.abs(v)<t*.3);reg=im[y0:y1,x0:x1][core if core.any() else m];col=np.median(reg,0)
        col=col*(1+.075*rng.randn())+rng.randn(3)*3.5;sh=1+.13*(-(u+v)*(.7)/t)[...,None]
        o=out[y0:y1,x0:x1];o[m]=(col*sh)[m];g=(np.abs(u)<t*.5)&(np.abs(v)<t*.5*asp);occ[y0:y1,x0:x1]|=g;return c,s
    for scale,lim,N in((1,.1,26000),(.62,.16,60000)):
        h=[];cnt=0
        for _ in range(N):
            x,y=random.uniform(3,W-4),random.uniform(3,H-4)
            if occ[int(y),int(x)]: continue
            t=T[int(y),int(x)]*scale;heapq.heappush(h,(1+int(d[int(y),int(x)]/t),cnt,x,y));cnt+=1
        while h:
            b,_,x,y=heapq.heappop(h)
            if not(3<x<W-4 and 3<y<H-4) or occ[int(y),int(x)]: continue
            t=T[int(y),int(x)]*scale;k=int(d[int(y),int(x)]/t)
            for _ in range(2):
                g=math.hypot(gx[int(y),int(x)],gy[int(y),int(x)])+1e-6;dd=((k+.5)*t-d[int(y),int(x)]);x+=gx[int(y),int(x)]/g*dd*.8;y+=gy[int(y),int(x) if x<W else W-1]/g*dd*.8 if 3<x<W-4 and 3<y<H-4 else 0
                if not(3<x<W-4 and 3<y<H-4): break
            else:
                r=tile(x,y,t,lim,random.uniform(.9,1.12))
                if r:
                    c,s=r
                    for q in(-1,1): heapq.heappush(h,(k-.5,cnt,x-q*s*t*1.02,y+q*c*t*1.02));cnt+=1
    Image.fromarray(np.clip(out,0,255).astype('uint8')).resize((640,640),Image.LANCZOS).save(dst,quality=86,method=5)
if __name__=='__main__': mosaic(sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 1)
