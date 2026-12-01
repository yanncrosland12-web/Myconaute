# ajoute balance + pièces (extraites de l'ancien sprite) sur le nouveau comptoir
import json,base64,io,sys
import numpy as np
from PIL import Image
from scipy import ndimage
old=Image.open(io.BytesIO(base64.b64decode(json.load(open('lot9/px_before_v70.json'))['s_comptoir'][0]))).convert('RGBA')
a=np.array(old).astype(int); r,g,b,al=a[...,0],a[...,1],a[...,2],a[...,3]
gold=(al>0)&(g>95)&(r>140)&(r-b>60)
gold[110:]=False
m=ndimage.binary_dilation(gold,iterations=2)&(al>0)
m=ndimage.binary_fill_holes(m)&(al>0)
# retirer le bois du dessus (brun moyen) loin de l'or
core=ndimage.binary_dilation((al>0)&(g>120)&(r>150),iterations=4)
wood=(~core)
m&=~wood
lab,n=ndimage.label(m); sz=ndimage.sum(m,lab,range(1,n+1))
keep=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>40])
p=np.array(old); p[...,3]=np.where(keep,p[...,3],0); props=Image.fromarray(p)
bb=props.getbbox(); props=props.crop(bb); print('props',bb)
d=json.load(open('lot9/px.json')); new=Image.open(io.BytesIO(base64.b64decode(d['s_comptoir'][0]))).convert('RGBA')
dx,dy=int(sys.argv[1]),int(sys.argv[2])
new.alpha_composite(props,(dx,dy))
buf=io.BytesIO(); new.save(buf,'PNG',optimize=True); d['s_comptoir'][0]=base64.b64encode(buf.getvalue()).decode(); json.dump(d,open('lot9/px.json','w'))
bg=Image.new('RGBA',new.size,(60,40,90,255)); bg.alpha_composite(new); bg.resize((new.width*2,new.height*2),Image.NEAREST).save('lot17/prev_s_comptoir.png')
