import cv2,numpy as np,json
P=60
def load(f):
    im=cv2.imread(f"eli/all/{f:03d}.png")
    return cv2.copyMakeBorder(im,P,P,P,P,cv2.BORDER_REPLICATE)
ref=load(100)
tx0,ty0,tx1,ty1=340,470,372,510   # head+torso, frame coords
T=ref[ty0+P:ty1+P,tx0+P:tx1+P]
res={100:(0.0,0.0,1.0)}
def track(order):
    px,py,ps=0.0,0.0,1.0
    for f in order:
        im=load(f); best=None
        for s in np.arange(ps-0.04,ps+0.041,0.01):
            t=cv2.resize(T,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
            # expected top-left
            cx=tx0+px; cy=ty0+py
            x0=int(cx-28+P); y0=int(cy-28+P)
            win=im[max(0,y0):y0+t.shape[0]+56, max(0,x0):x0+t.shape[1]+56]
            r=cv2.matchTemplate(win,t,cv2.TM_CCOEFF_NORMED)
            _,mv,_,ml=cv2.minMaxLoc(r)
            if best is None or mv>best[0]:
                best=(mv,max(0,x0)+ml[0]-P-tx0,max(0,y0)+ml[1]-P-ty0,s)
        mv,px,py,ps=best
        res[f]=(float(px),float(py),float(ps)); print(f,round(mv,3),round(px,1),round(py,1),round(ps,2))
track(range(101,146))
track(range(99,64,-1))
json.dump(res,open("eli/track.json","w"))
