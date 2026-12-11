import json,sys
from PIL import Image, ImageDraw
F=json.load(open('faces.json')); K=float(sys.argv[1]) if len(sys.argv)>1 else 1.6; T=float(sys.argv[2]) if len(sys.argv)>2 else .45
import os; os.makedirs('por',exist_ok=True)
names=sorted(F); W=170; cols=12
sh=Image.new('RGB',(W*cols,(W+14)*((len(names)+cols-1)//cols)),(28,28,30)); d=ImageDraw.Draw(sh)
for i,s in enumerate(names):
    f=F[s]; im=Image.open(f'dl/home/{s}.png').convert('RGBA')
    cx=f['x']+f['w']/2; cy=f['y']+f['h']/2; side=K*f['w']
    box=(int(cx-side/2),int(cy-T*side),int(cx+side/2),int(cy-T*side+side))
    c=Image.new('RGBA',(box[2]-box[0],box[3]-box[1]),(0,0,0,0)); c.alpha_composite(im.crop(box))  # crop pads outside with transparent
    c=c.resize((512,512),Image.LANCZOS); c.save(f'por/{s}.png')
    t=c.resize((W,W)); bgc=Image.new('RGBA',(W,W),(60,60,70,255)); bgc.alpha_composite(t)
    sh.paste(bgc.convert('RGB'),((i%cols)*W,(i//cols)*(W+14))); d.text(((i%cols)*W+3,(i//cols)*(W+14)+W),s[:26],fill=(220,220,220))
sh.save('por-sheet.png')
