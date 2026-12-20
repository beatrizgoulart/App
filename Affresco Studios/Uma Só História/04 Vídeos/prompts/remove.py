import cv2,numpy as np,json,os
tr={int(k):v for k,v in json.load(open("eli/track.json")).items()}
fs=sorted(tr)
sc={f:float(np.mean([tr[g][2] for g in fs if abs(g-f)<=4])) for f in fs}
vx=(tr[72][0]-tr[76][0])/4; vy=(tr[72][1]-tr[76][1])/4
for f in range(60,72):
    tr[f]=(tr[72][0]+vx*(72-f), tr[72][1]+vy*(72-f), 1.04); sc[f]=1.04
tx0,ty0=340,470
plate=cv2.imread("eli/plate100.png"); m=cv2.imread("eli/mask100.png",0)
m=cv2.dilate(m,np.ones((5,5),np.uint8))
P=80
os.makedirs("eli/rm",exist_ok=True)
for f in range(1,146):
    im=cv2.imread(f"eli/all/{f:03d}.png")
    if f>=60:
        px,py,_=tr[f]; s=sc[f]
        M=np.float32([[s,0,tx0+px-s*tx0+P],[0,s,ty0+py-s*ty0+P]])
        H,W=im.shape[0]+2*P,im.shape[1]+2*P
        dst=cv2.copyMakeBorder(im,P,P,P,P,cv2.BORDER_REFLECT)
        src=cv2.warpAffine(plate,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        mk=cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_NEAREST)
        
        if mk.sum()>0:
            d=dst.astype(float); sr=src.astype(float)
            off=np.clip(d-sr+128,0,255).astype(np.uint8)
            off=cv2.GaussianBlur(off,(0,0),1.0)
            hole=cv2.dilate(mk,np.ones((3,3),np.uint8)); hole[:P+1,:]=255; hole[-P-1:,:]=255; hole[:,:P+1]=255; hole[:,-P-1:]=255
            offf=cv2.inpaint(off,hole,9,cv2.INPAINT_TELEA).astype(float)-128
            offf=cv2.GaussianBlur(offf,(0,0),2.0)
            res=sr+offf
            a=cv2.GaussianBlur((mk>0).astype(float),(0,0),1.2)[:,:,None]
            out=d*(1-a)+res*a
            im=np.clip(out,0,255).astype(np.uint8)[P:-P,P:-P]
    cv2.imwrite(f"eli/rm/{f:03d}.png",im)
