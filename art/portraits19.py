"""In thạch bản chân dung thế kỷ 19: thêm hạt phấn chì, viền giấy. python portraits19.py → img/pt-TÊN.webp và img/bust-TÊN.webp"""
import os
import numpy as np
from PIL import Image
from scipy import ndimage as nd
H=os.path.dirname(os.path.abspath(__file__));C={'hegel':(306,310,214),'schopenhauer':(330,300,222),'mill':(312,300,220),'kierkegaard':(312,290,226),'marx':(300,300,250),'nietzsche':(340,310,230)}
for n,(k,(cx,cy,r)) in enumerate(C.items()):
    im=np.asarray(Image.open(f'{H}/out/pt-{k}.png').convert('RGB')).astype(float);h,w=im.shape[:2];g=np.random.RandomState(n+5)
    sm=lambda s:(lambda a:(a-a.mean())/a.std())(nd.gaussian_filter(g.randn(h,w),s))
    L=im.mean(2)/255;gr=.6*sm(1.0)+.4*sm(2.4);yy,xx=np.mgrid[0:h,0:w]
    wob=(1.6*sm(9),1.6*sm(9));im=np.stack([nd.map_coordinates(im[...,c],[yy+wob[0],xx+wob[1]],order=1,mode='nearest') for c in range(3)],-1)
    dark=np.clip((gr-1.05)*1.6,0,1)*(.25-.1*L);light=np.clip((-gr-1.1)*1.6,0,1)*(.16+.22*(1-L))
    grad=np.clip((yy/h-.35),0,1)*.16+np.clip(xx/w-.6,0,1)*.12;st=np.clip(gr*1.2+grad*7-1.1,0,1)*.22
    im=im*(1-np.clip(dark+st,0,.6)[...,None])+np.array([27,24,26.])*np.clip(dark+st,0,.6)[...,None];im=im*(1-light[...,None])+np.array([244,236,218.])*light[...,None]
    o=Image.fromarray(np.clip(im,0,255).astype(np.uint8));o.resize((900,1200),3).save(f'{H}/../img/pt-{k}.webp',quality=82,method=5)
    z=w/600;o.crop([int(v*z) for v in(cx-r,cy-r,cx+r,cy+r)]).resize((640,640),3).save(f'{H}/../img/bust-{k}.webp',quality=82,method=5)
