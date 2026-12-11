import cv2,numpy as np,json,sys,glob,os
res={}
for f in sorted(glob.glob('dl/nav/*.png')):
    s=os.path.basename(f)[:-4]
    nav=cv2.imread(f,cv2.IMREAD_UNCHANGED); big=cv2.imread(f'dl/home/{s}.png',cv2.IMREAD_UNCHANGED)
    if nav is None or big is None: continue
    bg=big[...,:3].astype(np.float32)*(big[...,3:]/255.0)  # premultiply on black
    best=(-1,)
    for sc in np.arange(1.5,7.01,0.25):
        t=cv2.resize(nav,None,fx=sc,fy=sc,interpolation=cv2.INTER_CUBIC)
        if t.shape[0]>=bg.shape[0] or t.shape[1]>=bg.shape[1]: break
        m=(t[...,3]>200).astype(np.float32); tt=t[...,:3].astype(np.float32)*m[...,None]
        r=cv2.matchTemplate(bg.astype(np.float32),tt,cv2.TM_CCORR_NORMED,mask=np.repeat(m[...,None],3,2))
        r[~np.isfinite(r)]=0
        _,v,_,loc=cv2.minMaxLoc(r)
        if v>best[0]: best=(v,sc,loc,t.shape[1],t.shape[0])
    res[s]={'score':float(best[0]),'scale':float(best[1]),'x':best[2][0],'y':best[2][1],'w':best[3],'h':best[4]}
    print(s,res[s],flush=True)
json.dump(res,open('faces.json','w'),indent=1)
