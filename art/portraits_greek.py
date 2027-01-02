"""Cho chân dung chất gốm: men loang, sạn đất, vết rạn. python portraits_greek.py → img/pt-TÊN.webp, img/bust-TÊN.webp"""
import os
import numpy as np
from PIL import Image
from scipy import ndimage as nd
H=os.path.dirname(os.path.abspath(__file__));C={'thales':(330,300,232),'pythagoras':(318,300,246),'heraclitus':(290,320,250),'parmenides':(292,300,240),'protagoras':(326,306,244),'socrates':(330,320,250),'democritus':(330,290,236),'plato':(330,320,250),'aristotle':(280,300,230)}
def vein(g,h,w,s):
    a=nd.zoom(g.randn(h//s+3,w//s+3),s,order=3)[:h,:w];return np.exp(-(a/.018)**2)
def clay(k,n):
    im=np.asarray(Image.open(f'{H}/out/pt-{k}.png').convert('RGB')).astype(float);h,w=im.shape[:2];g=np.random.RandomState(n+11)
    sm=lambda s:(lambda a:(a-a.mean())/a.std())(nd.zoom(g.randn(h//s+2,w//s+2),s,order=3)[:h,:w])
    yy,xx=np.mgrid[0:h,0:w];a,b=1.1*sm(26),1.1*sm(26);im=np.stack([nd.map_coordinates(im[...,c],[yy+a,xx+b],order=1,mode='nearest') for c in range(3)],-1)
    L=im.mean(2,keepdims=True)/255;cl=(sm(180)*.5+sm(60)*.3+sm(9)*.2)[...,None];gr=g.randn(h,w,1)
    im=im*(1+.055*cl+.03*gr)+(1-L)*7*np.maximum(cl,0)                      # men mỏng chỗ dày chỗ loãng
    sp=(nd.gaussian_filter(g.randn(h,w),1.3)>.62)[...,None];im=np.where(sp,im*.86+np.array([40,22,10])*.2,im)
    cr=(vein(g,h,w,190)*np.clip(sm(150)-.1,0,1))[...,None];im=im*(1-.28*cr)+np.array([120,70,40])*.18*cr     # rạn
    lite=np.exp(-(((xx/w-.24)/.16)**2+((yy/h-.3)/.55)**2))[...,None];im=im+lite*18*(1-L);ed=np.clip(np.abs(xx/w-.5)*2-.62,0,1)[...,None];im=im*(1-.42*ed)
    return Image.fromarray(np.clip(im,0,255).astype(np.uint8))
if __name__=='__main__':
    import sys
    for n,(k,(cx,cy,r)) in enumerate(C.items()):
        if sys.argv[1:] and k not in sys.argv[1:]: continue
        o=clay(k,n);z=o.width/600;o.resize((900,1200),3).save(f'{H}/../img/pt-{k}.webp',quality=82,method=5)
        o.crop([int(v*z) for v in(cx-r,cy-r,cx+r,cy+r)]).resize((640,640),3).save(f'{H}/../img/bust-{k}.webp',quality=82,method=5)
