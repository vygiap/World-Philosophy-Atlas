"""Chuyển chân dung phẳng (portraits_*.js) sang lối mỹ thuật từng thời. python portraits.py LOI ten ...
LOI: kham (tranh khảm), kinh (kính màu), mocban (khắc gỗ), sondau (sơn dầu), khacdong (khắc đồng tô màu), catkhoi (áp phích cắt khối), lua (tranh lụa nước Sở), phudieu (phù điêu sa thạch tô màu), bichhoa (bích hoạ hang Ajanta), donhoang (bích hoạ hang Đôn Hoàng), dong (phù điêu đồng đúc thời Chola), thuymac (thuỷ mặc điểm màu trên lụa), diem (nhãn diêm in vài màu)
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
def chai(im,ang,n,L):
    """Kéo nhiễu dọc theo hướng nét (LIC) để ra vệt cọ."""
    h,w=ang.shape;yy,xx=np.mgrid[0:h,0:w].astype(float);c,s=np.cos(ang),np.sin(ang);a=np.zeros((h,w));k=0
    for d in range(-L,L+1,3): a+=nd.map_coordinates(n,[yy+s*d,xx+c*d],order=1,mode='reflect');k+=1
    return a/k
def huong(im,s=7):
    G=nd.gaussian_filter(im.mean(2),2);gx,gy=nd.sobel(G,1),nd.sobel(G,0);a,b,c=[nd.gaussian_filter(v,s) for v in(gx*gx-gy*gy,2*gx*gy,gx*gx+gy*gy)];return .5*np.arctan2(b,a)+np.pi/2,a,b
def sondau(k,g):
    """Sơn dầu: lau mềm theo nét cọ, sáng tối mạnh, vân vải, rạn men nhẹ."""
    im=load(k);h,w=im.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype(float);f=((xx-.5*w)/(.2*w))**2+((yy-.38*h)/(.2*h))**2
    ang,_,_=huong(im,9);ang=ang+.35*nz(g,h,w,90);sm=np.stack([chai(None,ang,nd.gaussian_filter(im[...,c],1.1),10) for c in range(3)],-1);kk=np.clip(1.25-f*.5,0,.72)[...,None];im=im*kk+sm*(1-kk)
    st=chai(None,ang,g.randn(h,w),16);st=(st-st.mean())/st.std();st2=nz(g,h,w,26)
    L=lum(im);key=np.exp(-(((xx-.60*w)/(.46*w))**2+((yy-.36*h)/(.42*h))**2));v=.50+.72*key;im=255*(np.clip(im/255,0,1)**1.12)*v[...,None];im=im*np.array([1.05,.985,.88])+np.array([7,4,0])
    relief=np.clip(1-f*.35,.35,1)*0+.045;im*=(1+relief*st+.035*st2)[...,None];em=np.roll(st,2,0)-np.roll(st,-2,0);im+=(em*2.6)[...,None]
    cv=np.sin(xx*2*np.pi/3.4)*np.sin(yy*2*np.pi/3.4);im+=(cv*2.2)[...,None]
    from scipy.spatial import cKDTree
    d,_=cKDTree(g.rand(2600,2)*[h,w]).query(np.stack([yy+4*nz(g,h,w,10),xx+4*nz(g,h,w,10)],-1),k=2,workers=2);cr=np.clip(1-(d[...,1]-d[...,0])/1.3,0,1)*np.clip(nz(g,h,w,140)*.5+.3,0,1);return im*(1-.15*cr[...,None])
def khacdong(k,g):
    """Khắc đồng tô màu tay: nét song song mảnh theo khối, màu nước loãng trên giấy ngà."""
    im=warp(load(k,1350),g,1.2,24);h,w=im.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype(float);paper=np.array([246,238,218.]);ink=np.array([52,38,40.])
    L=nd.gaussian_filter(lum(im),3);f=((xx-.5*w)/(.2*w))**2+((yy-.38*h)/(.2*h))**2;side=1.10-.30*np.clip((.5*w-xx)/(.5*w),0,1);t=np.clip(L*side*.98+.12,0,1)
    bl=nd.gaussian_filter(im,(3,3,0));m=bl.mean(2,keepdims=True);bl=np.clip(m+(bl-m)*1.5,0,255);wash=paper*(bl/255)**.66;wash=wash*(1+.016*nz(g,h,w,60)[...,None]+.01*nz(g,h,w,9)[...,None])
    cur=10*nz(g,h,w,130)*.5-((xx-.5*w)/70)**2*1.0+26*(1-L);a=hat(t,xx,yy,np.pi/2-.12,7.0,cur);b_=hat(np.clip(t+.24,0,1),xx,yy,.62,7.0,-cur*.6);c=hat(np.clip(t+.46,0,1),xx,yy,2.3,7.0,cur*.5)
    ln=np.clip(a*.78+b_*.6+c*.5,0,1)*np.where(f<.8,.55,.85);ed=np.clip((grad(im,1.5)-90)/230,0,1)*.85;ln=np.maximum(ln,ed)*np.clip(1.05-.1*nz(g,h,w,3),.6,1);out=wash*(1-ln[...,None])+ink*ln[...,None]
    bd=np.minimum.reduce([xx,w-1-xx,yy,h-1-yy]);out=np.where((bd<44)[...,None],paper*(1+.012*nz(g,h,w,5)[...,None]),out);rl=((bd>=44)&(bd<49))|((bd>=32)&(bd<34));return np.where(rl[...,None],ink,out)
def catkhoi(k,g):
    """Áp phích cắt khối: ít màu, mép sắc, bóng chấm in, lệch bản."""
    im=load(k,1350);h,w=im.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype(float)
    bl=nd.median_filter(im,(7,7,1));q=Image.fromarray(bl.astype(np.uint8)).quantize(22,Image.MEDIANCUT,dither=Image.NONE);flat=np.asarray(q.convert('RGB')).astype(float);flat=np.stack([nd.gaussian_filter(nd.median_filter(flat[...,c],5),.7) for c in range(3)],-1)
    m=flat.mean(2,keepdims=True);flat=np.clip(m+(flat-m)*1.16,0,255);f=((xx-.5*w)/(.3*w))**2+((yy-.52*h)/(.5*h))**2
    s=9.0;u,v=(xx+yy)/s/1.414,(xx-yy)/s/1.414;dot=np.hypot(u%1-.5,v%1-.5);ton=np.clip((.52*w-xx)/(.5*w),0,1)*.55+np.clip((yy-.62*h)/(.4*h),0,1)*.35;rad_=.62*np.sqrt(np.clip(ton,0,1));dt=np.clip((rad_-dot)*s*.8+.5,0,1)*(ton>.03)
    out=flat*(1-.20*dt[...,None]);gr=nz(g,h,w,2);out=out*(1+.018*gr[...,None]);miss=np.clip((gr*.6+nz(g,h,w,30)*.7-1.9),0,1)*.5;out=out*(1-miss[...,None])+np.array([246,238,220.])*miss[...,None];bd=np.minimum.reduce([xx,w-1-xx,yy,h-1-yy])+2*nz(g,h,w,20);return np.where((bd<30)[...,None],np.array([246,238,220.]),out)
def lua(k,g):
    """Tranh lụa nước Sở: màu khoáng loãng, nét bút nâu đen, sợi lụa, vết ố và chỗ sờn theo năm tháng."""
    im=warp(load(k,1350),g,1.5,40);h,w=im.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype(float);silk_=np.array([214,176,120.]);ink=np.array([38,24,18.])
    bl=nd.median_filter(im,(5,5,1));m=bl.mean(2,keepdims=True);bl=np.clip(m+(bl-m)*1.12,0,255);f=((xx-.5*w)/(.24*w))**2+((yy-.38*h)/(.22*h))**2;wet=np.clip(.78+.06*nz(g,h,w,70)+.05*nz(g,h,w,14)+.14*np.exp(-f),.5,1)[...,None]
    out=silk_*(bl/255)**.8*(1-wet)+bl*wet;out=out*.90+silk_*.10
    G=grad(im,1.5);ln=np.clip((G-95)/190,0,1)*np.clip(1.0+.16*nz(g,h,w,26),.5,1.1);ln=nd.gaussian_filter(ln,.7)[...,None];ln=np.clip(ln*.85,0,.9);out=out*(1-ln)+ink*ln
    we=np.sin(yy*2*np.pi/3.2)*(.7+.3*np.sin(xx/2.1+nz(g,h,w,50)))+.55*np.sin(xx*2*np.pi/3.6);th=nd.gaussian_filter1d(g.randn(h,w),14,axis=1);th/=th.std();tv=nd.gaussian_filter1d(g.randn(h,w),18,axis=0);tv/=tv.std();k_=np.where(f<1,.55,1);out=out*(1+(.022*we+.028*th+.018*tv)*k_)[...,None]
    st=np.clip(nz(g,h,w,170)*.5+.32*nz(g,h,w,45)-.45,0,1)*np.clip(f*.35-.35,0,1);out=out*(1-.34*st[...,None])+np.array([120,78,40.])*.16*st[...,None]
    bd=np.minimum.reduce([xx,w-1-xx,yy,h-1-yy])+7*nz(g,h,w,40)+3*nz(g,h,w,7);fr=np.clip((bd-20)/3,0,1)[...,None];out=out*fr+np.array([232,212,168.])*(1+.02*th[...,None])*(1-fr)
    ho=(nz(g,h,w,60)*.7+nz(g,h,w,9)*.5-2.0);ho=np.clip(ho*3,0,1)*(f>2.4);return out*(1-ho[...,None])+np.array([226,202,154.])*ho[...,None]
def phudieu(k,g):
    """Phù điêu sa thạch Sanchi: đá đỏ, màu tô còn sót, mép đục bắt sáng từ bên trái."""
    im=load(k,1350);h,w=im.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype(float);da=np.array([206,142,98.])*(1+.05*nz(g,h,w,120)+.035*nz(g,h,w,18))[...,None]
    bl=nd.median_filter(im,(5,5,1));m=bl.mean(2,keepdims=True);bl=m+(bl-m)*1.06;son=np.clip(.60+.10*nz(g,h,w,60)+.07*nz(g,h,w,11),.34,.8)[...,None];L=lum(bl)[...,None];tone=da*(.46+.80*L);out=tone*(1-son)+bl*son
    H=sum(a*nd.gaussian_filter(lum(im),s) for a,s in((16,1.6),(34,4.5),(60,13)));H+=.10*nz(g,h,w,2.2)+.35*nz(g,h,w,8);dx=nd.sobel(H,1)/8;dy=nd.sobel(H,0)/8;n=1/np.sqrt(dx*dx+dy*dy+1);sh=(-dx*.62-dy*.5+.62)*n/.62;sh=np.clip(sh,.38,1.55);out=out*(1-.62*(1-sh[...,None]))
    G=grad(im,1.5);ln=np.clip((G-110)/240,0,1);ln=nd.gaussian_filter(ln,.9)[...,None]*.55;out=out*(1-ln)+np.array([62,30,20.])*ln
    pt=np.clip(nz(g,h,w,3)*.7+nz(g,h,w,7)*.5-1.75,0,1)[...,None];out=out*(1-.38*pt);f=((xx-.5*w)/(.24*w))**2+((yy-.40*h)/(.22*h))**2
    vo=np.clip((nz(g,h,w,48)*.8+nz(g,h,w,11)*.4-1.55)*4,0,1)*(f>2);out=out*(1-vo[...,None])+da*.86*vo[...,None]
    bd=np.minimum.reduce([xx,w-1-xx,yy,h-1-yy])+2.5*nz(g,h,w,16);e=np.where(bd<46,1.06,1)*np.where((bd>=46)&(bd<56),.52,1)*np.where(bd<7,.7,1);out=np.where((bd<46)[...,None],da*(.9+.04*nz(g,h,w,5)[...,None]),out)*e[...,None];return out
def bichhoa(k,g):
    """Bích hoạ Ajanta: màu đất trên vữa, khối mềm sáng giữa mảng, nét son nâu uốn, vữa rạn và bong."""
    im=warp(load(k,1350),g,1.8,60);h,w=im.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype(float);vua=np.array([206,170,122.])*(1+.05*nz(g,h,w,130)+.03*nz(g,h,w,14))[...,None];ink=np.array([72,28,18.]);f=((xx-.5*w)/(.24*w))**2+((yy-.39*h)/(.22*h))**2
    bl=nd.median_filter(im,(7,7,1));bl=np.stack([nd.gaussian_filter(bl[...,c],2.0) for c in range(3)],-1);m=bl.mean(2,keepdims=True);bl=np.clip(m+(bl-m)*1.02,0,255)*np.array([1.04,.97,.86])
    a=lum(im);khoi=nd.gaussian_filter(a,10)-nd.gaussian_filter(a,60);phu=np.clip(.80+.07*nz(g,h,w,55)+.05*nz(g,h,w,9)+.10*np.exp(-f),.45,.96)[...,None];out=vua*(.35+.75*a[...,None])*(1-phu)+bl*phu;out*=(1+.55*khoi)[...,None]
    sp=nd.gaussian_filter(g.randn(h,w),1.1);sp/=sp.std();out*=(1+.035*sp+.03*nz(g,h,w,4))[...,None]
    G=grad(im,1.6);ln=np.clip((G-85)/170,0,1)*np.clip(1+.22*nz(g,h,w,34),.45,1.2);ln=nd.gaussian_filter(ln,.9)[...,None]*.78;out=out*(1-ln)+ink*ln
    from scipy.spatial import cKDTree
    d,_=cKDTree(g.rand(230,2)*[h,w]).query(np.stack([yy+16*nz(g,h,w,38)+4*nz(g,h,w,7),xx+16*nz(g,h,w,38)+4*nz(g,h,w,7)],-1),k=2,workers=2);ran=np.clip(1-(d[...,1]-d[...,0])/1.9,0,1)*np.clip(nz(g,h,w,110)*.7+.35,0,1)*np.where(f<1.1,.35,1);out*=(1-.5*ran)[...,None]
    bd=np.minimum.reduce([xx,w-1-xx,yy,h-1-yy]);bong=nz(g,h,w,64)*.9+nz(g,h,w,13)*.35-1.55+1.5*np.exp(-bd/42);ho=np.clip(bong*5,0,1)*(f>1.9);vien=np.clip(1-np.abs(bong-.02)*9,0,1)*(f>1.9);out=out*(1-ho[...,None])+vua*(.93+.05*nz(g,h,w,3)[...,None])*ho[...,None];return out*(1-.3*vien[...,None])
def donhoang(k,g):
    """Bích hoạ Đôn Hoàng: vữa vàng nhạt, màu khoáng xỉn đặt thành mảng, nét sắt đều tay, son đỏ đã ngả đen, vữa bong từng vảy."""
    im=warp(load(k,1350),g,1.4,55);h,w=im.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype(float);vua=np.array([226,204,162.])*(1+.04*nz(g,h,w,120)+.03*nz(g,h,w,12))[...,None];ink=np.array([58,34,26.]);f=((xx-.5*w)/(.24*w))**2+((yy-.39*h)/(.22*h))**2
    bl=nd.median_filter(im,(9,9,1));m=bl.mean(2,keepdims=True);bl=np.clip(m+(bl-m)*.96,0,255);bl=bl*.9+np.array([26,20,12.]);phu=np.clip(.80+.10*nz(g,h,w,48)+.08*nz(g,h,w,8)+.10*np.exp(-f),.35,.97)[...,None];out=vua*(1-phu)+bl*phu
    a=lum(im);vien_=nd.gaussian_filter(a,4)-nd.gaussian_filter(a,26);out*=(1+.42*vien_)[...,None]
    G=grad(im,1.3);ln=np.clip((G-80)/110,0,1)*np.clip(1+.12*nz(g,h,w,30),.6,1.1);ln=nd.gaussian_filter(ln,.7)[...,None]*.86;out=out*(1-ln)+ink*ln
    th=nd.gaussian_filter1d(g.randn(h,w),9,axis=1);th/=th.std();out*=(1+.022*th+.03*nz(g,h,w,2.2))[...,None]
    bd=np.minimum.reduce([xx,w-1-xx,yy,h-1-yy]);v=nz(g,h,w,22)*.75+nz(g,h,w,6)*.45+nz(g,h,w,120)*.5-2.05+1.3*np.exp(-bd/30);ho=np.clip(v*6,0,1)*(f>1.7);out=out*(1-ho[...,None])+vua*(.96+.04*nz(g,h,w,3)[...,None])*ho[...,None]
    den=np.clip(nz(g,h,w,90)*.5-.3,0,1)*np.clip(f*.3-.4,0,1);return out*(1-.30*den[...,None])
def dong(k,g):
    """Phù điêu đồng đúc sáp: đồng nâu vàng có khối, chỗ nổi được tay người chạm sáng lên, rãnh sâu đọng gỉ xanh, men màu còn sót."""
    im=load(k,1350);h,w=im.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype(float);bl=nd.median_filter(im,(7,7,1));a=lum(bl);G=grad(im,1.4)
    net=nd.gaussian_filter(np.clip((G-70)/150,0,1),1.2);H=10*nd.gaussian_filter(a,2)+26*nd.gaussian_filter(a,9)+46*nd.gaussian_filter(a,30)-13*nd.gaussian_filter(net,1.6)+.05*nz(g,h,w,2.5)+.5*nz(g,h,w,10)
    f=((xx-.5*w)/(.24*w))**2+((yy-.39*h)/(.22*h))**2;dx=nd.gaussian_filter(nd.sobel(H,1)/8,.8);dy=nd.gaussian_filter(nd.sobel(H,0)/8,.8);n=1/np.sqrt(dx*dx+dy*dy+1);dif=np.clip((-dx*.55-dy*.55+.63)*n,0,1);sp=np.clip((-dx*.42-dy*.42+.80)*n,0,1)**16
    t=np.clip(.30+.62*a,0,1)[...,None];c0,c1,c2=np.array([58,34,22.]),np.array([168,108,58.]),np.array([236,184,112.]);met=np.where(t<.55,c0+(c1-c0)*(t/.55),c1+(c2-c1)*((t-.55)/.45))
    m=bl.mean(2,keepdims=True);mau=np.clip(m+(bl-m)*1.15,0,255);men=np.clip(.40+.10*nz(g,h,w,60)+.06*nz(g,h,w,9),.2,.6)[...,None]*np.where(f<1,.8,1)[...,None];out=met*(1-men)+mau*men
    out=out*(.42+.92*dif[...,None])+np.array([255,226,168.])*(.20*sp)[...,None]
    gi=np.clip(nd.gaussian_filter(net,2.2)*1.1+.35*nz(g,h,w,40)*.5+.18*nz(g,h,w,8)-.34,0,1)*np.clip(f*.5+.15,.12,1);out=out*(1-.62*gi[...,None])+np.array([92,150,128.])*.62*gi[...,None];out*=(1-.50*net)[...,None]
    ro=np.clip(nz(g,h,w,3)*.6+nz(g,h,w,7)*.5-1.9,0,1)[...,None];out*=1-.4*ro
    bd=np.minimum.reduce([xx,w-1-xx,yy,h-1-yy]);kh=np.array([150,98,54.])*(1+.05*nz(g,h,w,20)+.03*nz(g,h,w,3))[...,None];hat_=np.hypot(((np.where((xx<44)|(xx>w-44),yy,xx))%38)-19,bd-22);e=np.where(bd<5,.6,1.)+np.where(hat_<12,.45*(1-hat_/12),0)-np.where((hat_>=12)&(hat_<15),.3,0)-np.where((bd>40)&(bd<48),.5,0);return np.where((bd<48)[...,None],kh*e[...,None],out)
def thuymac(k,g):
    """Thuỷ mặc điểm màu: lụa ngà, mực loang đậm nhạt, nét bút to nhỏ theo tay, màu nhạt thấm lụa, một con dấu son."""
    im=warp(load(k,1350),g,2.0,50);h,w=im.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype(float);lua_=np.array([236,224,194.])*(1+.03*nz(g,h,w,150)+.015*nz(g,h,w,20))[...,None];f=((xx-.5*w)/(.25*w))**2+((yy-.40*h)/(.24*h))**2
    bl=nd.median_filter(im,(7,7,1));loe=np.stack([nd.gaussian_filter(bl[...,c],9) for c in range(3)],-1);q=np.clip(.25+.35*np.clip(f*.4-.3,0,1),0,.6)[...,None];bl=bl*(1-q)+loe*q;m=bl.mean(2,keepdims=True);bl=np.clip(m+(bl-m)*.84,0,255)
    wa=np.clip(.80+.13*nz(g,h,w,60)+.07*nz(g,h,w,12)+.08*np.exp(-f),.42,1.02)[...,None];out=lua_*(1-wa*(1-(bl/244)**.92))
    a=lum(im);mep=np.clip(nd.gaussian_filter(a,5)-nd.gaussian_filter(a,1.5),0,1);out*=(1-.55*np.clip(mep*3,0,.6))[...,None]
    G=grad(im,1.5);tay=np.clip(.95+.34*nz(g,h,w,32)+.16*nz(g,h,w,9),.25,1.5);ln=np.clip((G*tay-62)/95,0,1);ln=np.maximum(nd.gaussian_filter(ln,.8),.55*nd.gaussian_filter(np.clip((G*tay-120)/90,0,1),2.6));kho=nd.gaussian_filter1d(g.randn(h,w),3,axis=0);kho/=kho.std();ln=(ln*np.clip(1.02-.10*np.clip(kho,0,3),.6,1))[...,None]*.94;out=out*(1-ln)+np.array([26,22,22.])*ln
    we=np.sin(yy*2*np.pi/3.1)+.6*np.sin(xx*2*np.pi/3.4);out*=(1+.013*we+.016*nz(g,h,w,2))[...,None]
    bd=np.minimum.reduce([xx,w-1-xx,yy,h-1-yy])+10*nz(g,h,w,60);nh=np.clip(1-bd/120,0,1)[...,None]**1.5;out=out*(1-.8*nh)+lua_*.8*nh
    s=92;x0,y0=(w-s-64) if k in('zhuxi','lizhi','daizhen') else 64,h-s-70;son=np.zeros((h,w));son[y0:y0+s,x0:x0+s]=1;t=np.zeros((s,s));u=s/10
    for a_,b_,c_,d_ in((1.2,1.2,4.4,2),(1.2,3.2,4.4,4),(1.2,5.2,4.4,6),(2.4,1.2,3.2,8.6),(5.6,1.2,8.8,2),(5.6,1.2,6.4,8.8),(8,1.2,8.8,8.8),(5.6,4.4,8.8,5.2),(5.6,8,8.8,8.8),(1.2,7.8,4.4,8.6)): t[int(b_*u):int(d_*u),int(a_*u):int(c_*u)]=1
    son[y0:y0+s,x0:x0+s]-=t;son=nd.gaussian_filter(son,.8)*np.clip(.92+.16*nz(g,h,w,5),.35,1);return out*(1-.9*son[...,None])+np.array([178,44,32.])*.9*son[...,None]
def diem(k,g):
    """Nhãn diêm đầu thế kỷ 20: vài màu mực phẳng chồng lệch nhau, bóng đổ bằng chấm in, giấy ngà thô, mực chỗ no chỗ thiếu."""
    im=load(k,1350);h,w=im.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype(float);giay=np.array([243,229,196.])*(1+.03*nz(g,h,w,90)+.02*nz(g,h,w,3))[...,None];bl=nd.median_filter(im,(9,9,1))
    M=np.array([[245,232,200],[239,179,54],[200,55,31],[31,111,120],[29,26,28],[230,160,112],[176,104,62],[47,95,154],[95,138,74],[150,146,140],[138,90,48]],float)
    sm=np.stack([nd.gaussian_filter(bl[...,c],2.2) for c in range(3)],-1);d=((sm[...,None,:]-M)**2*np.array([.8,1.1,.7])).sum(-1);i=nd.median_filter(d.argmin(-1),7);ph=M[i];a=lum(sm);am=lum(ph);bong=np.clip((am-a)*3.2,0,.62)*(i!=4)*(i!=0)+np.clip((am-a)*1.6,0,.3)*(i==0)
    c,s_=np.cos(.6),np.sin(.6);t=11.;u=np.cos(2*np.pi*(xx*c+yy*s_)/t)*np.cos(2*np.pi*(-xx*s_+yy*c)/t)*.5+.5;cham=np.clip((bong-(1-u)*.98+.03)*9,0,1)[...,None]
    lech=lambda q,dy,dx:nd.shift(q,(dy,dx),order=1,mode='nearest');out=giay.copy();th=np.clip(.94+.06*nz(g,h,w,26)-.55*np.clip(nz(g,h,w,2.4)*.7+nz(g,h,w,9)*.5-1.35,0,1),.3,1)
    for j,(dy,dx) in enumerate(((0,0),(3,-4),(-3,4),(4,3),(0,0),(-2,-3),(-2,-3),(3,4),(-4,2),(2,2),(-2,-3))):
        if j in(0,4): continue
        q=np.clip(lech(nd.gaussian_filter((i==j).astype(float),.8),dy,dx)*1.0*th,0,1)[...,None];out=out*(1-q)+np.minimum(M[j],out*1.25)*q
    out=out*(1-.55*cham)+np.array([70,34,30.])*.55*cham
    G=grad(im,1.5);ln=np.clip((G-85)/80,0,1);ln=np.maximum(nd.gaussian_filter(ln,.9),nd.gaussian_filter((i==4).astype(float),.8));ln=np.clip(ln*(th+.04),0,1)[...,None]*.96;out=out*(1-ln)+np.array([30,25,28.])*ln
    gap=np.exp(-((xx-.5*w-5*nz(g,h,w,120))/2.2)**2)*.16+np.clip(nz(g,h,w,70)*.5-.75,0,1)*.25;return out*(1-gap[...,None])+giay*gap[...,None]
BUST={'banzhao':(300,290,262),'dongzhongshu':(300,290,262),'yajnavalkya':(300,345,262),'gita':(300,350,268)}
def save(k,im):
    o=Image.fromarray(np.clip(im,0,255).astype(np.uint8)).convert('RGB').resize((900,1200),Image.LANCZOS);o.save(f'{H}/../img/pt-{k}.webp',quality=82,method=5)
    cx,cy,r=BUST.get(k,(300,310,240));cx,cy,r=[v*1.5 for v in(cx,cy,r)];o.crop((int(cx-r),int(cy-r),int(cx+r),int(cy+r))).resize((640,640),Image.LANCZOS).save(f'{H}/../img/bust-{k}.webp',quality=82,method=5)
if __name__=='__main__':
    for k in sys.argv[2:]: save(k,globals()[sys.argv[1]](k,np.random.RandomState(zlib.crc32(k.encode())%2**31)));print(k,flush=True)
