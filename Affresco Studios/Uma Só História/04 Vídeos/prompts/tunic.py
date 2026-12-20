import cv2,numpy as np,json,os
tr={int(k):v for k,v in json.load(open("eli/track.json")).items()}
fs=sorted(tr)
# smooth scale
sc={f:np.mean([tr[g][2] for g in fs if abs(g-f)<=4]) for f in fs}
# extrapolate frames 64..71 from 72..76 velocity
vx=(tr[72][0]-tr[76][0])/4; vy=(tr[72][1]-tr[76][1])/4
for f in range(64,72):
    tr[f]=(tr[72][0]+vx*(72-f), tr[72][1]+vy*(72-f), 1.04); sc[f]=1.04
tx0,ty0=340,470
body=np.array([(344,486),(351,484.5),(358,484.5),(366,486.5),(368.5,491),(366,497),(364.5,506),(365.5,522),(366.5,543),(340.5,543),(342,522),(343,506),(342,496),(340.5,489)],float)
sleeve=np.array([(343,485.5),(337,486),(334.5,489),(335.5,493.5),(342.5,494)],float)
belt=np.array([(343,504.5),(365,504.5),(365,506.5),(343,506.5)],float)
protect=np.array([(363.5,494),(371,494),(371,507),(363.5,507)],float)
BASE=np.array([92,128,160],float)   # BGR oatmeal
MANT=np.array([52,72,98],float)
mantle=np.array([(358,485),(366,486.5),(369,492),(366.5,500),(364,512),(358,507),(361,496)],float)
BELT=np.array([55,75,100],float)
os.makedirs("eli/out",exist_ok=True)
def poly(pts,f,shape,k=4):
    px,py,_=tr[f]; s=sc[f]
    q=np.stack([tx0+px+s*(pts[:,0]-tx0), ty0+py+s*(pts[:,1]-ty0)],1)
    m=np.zeros((shape[0]*k,shape[1]*k),np.uint8)
    cv2.fillPoly(m,[np.round(q*k).astype(np.int32)],255)
    return cv2.resize(m,(shape[1],shape[0]),interpolation=cv2.INTER_AREA).astype(float)/255, q
for f in range(1,146):
    im=cv2.imread(f"eli/all/{f:03d}.png")
    if f in tr and f>=64:
        h,w=im.shape[:2]; x=im.astype(float)
        mb,q=poly(body,f,im.shape); ms,_=poly(sleeve,f,im.shape)
        mbe,_=poly(belt,f,im.shape); mp,_=poly(protect,f,im.shape)
        m=np.clip(mb+ms,0,1)*(1-mp)
        m=cv2.GaussianBlur(m,(0,0),0.6)
        L=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(float)+1
        det=np.clip(L/cv2.GaussianBlur(L,(0,0),3),0.88,1.12)
        yy=np.arange(h)[:,None]*np.ones((1,w))
        top=q[:,1].min(); bot=q[:,1].max()
        yy=np.arange(h)[:,None]*np.ones((1,w))
        grad=np.clip(1.06-0.2*(yy-top)/(bot-top+1e-6),0.84,1.06)
        xs=q[:,0]; xx=np.ones((h,1))*np.arange(w)[None,:]
        side=np.clip(0.94+0.12*(xx-xs.min())/(xs.max()-xs.min()+1e-6),0.92,1.06)  # light from right
        bely=ty0+tr[f][1]+sc[f]*(506-ty0)
        det=np.where(yy>bely,det**0.35,det)
        dist=cv2.distanceTransform((m>0.5).astype(np.uint8),cv2.DIST_L2,3)
        edge=np.clip(0.72+0.28*dist/2.5,0.72,1.0)
        col=BASE[None,None,:]*(det*grad*side*edge)[:,:,None]
        mm,_=poly(mantle,f,im.shape); mm=cv2.GaussianBlur(mm*m,(0,0),0.6)
        col=col*(1-mm[:,:,None])+MANT[None,None,:]*(det*grad*edge)[:,:,None]*mm[:,:,None]
        mbe=cv2.GaussianBlur(mbe*(1-mp),(0,0),0.5)
        col=col*(1-mbe[:,:,None])+BELT[None,None,:]*det[:,:,None]*mbe[:,:,None]
        x=x*(1-m[:,:,None])+col*m[:,:,None]
        im=np.clip(x,0,255).astype(np.uint8)
    cv2.imwrite(f"eli/out/{f:03d}.png",im)
