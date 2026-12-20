import cv2,numpy as np
im=cv2.imread("eli/all/100.png")
m=np.zeros(im.shape[:2],np.uint8)
for x0,y0,x1,y1 in [(346,469,361,488),(316,452,350,500),(341,483,373,509),(338,505,367,553)]:
    cv2.rectangle(m,(x0,y0),(x1,y1),255,-1)
m=cv2.dilate(m,np.ones((5,5),np.uint8))
cv2.imwrite("eli/mask100.png",m)
base=cv2.inpaint(im,m,7,cv2.INPAINT_TELEA)
# texture: high-frequency from a shifted neighbour region
def hf(a): a=a.astype(float); return a-cv2.GaussianBlur(a,(0,0),2.5)
cands=[]
for dx in (-48,48):
    sh=np.roll(im,dx,axis=1)
    cands.append(hf(sh))
tex=0.5*(cands[0]+cands[1])
out=base.astype(float)
mf=cv2.GaussianBlur(m.astype(float)/255,(0,0),1.5)[:,:,None]
out=out+tex*mf*0.9
cv2.imwrite("eli/plate100.png",np.clip(out,0,255).astype(np.uint8))
c=[cv2.resize(x[430:590,270:440],None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC) for x in (im,np.clip(out,0,255).astype(np.uint8))]
cv2.imwrite("eli/platecmp.png",np.hstack(c))
