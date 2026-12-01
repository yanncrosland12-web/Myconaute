# nettoie les pixels parasites (petits îlots + franges saturées isolées) d'un sprite SPRB_P
import sys,io,json,base64
import numpy as np
from PIL import Image
from scipy import ndimage
d=json.load(open('lot4/px.json'))
for k in sys.argv[1:]:
    v=d['SPRB_P'][k]; im=Image.open(io.BytesIO(base64.b64decode(v[0]))).convert('RGBA'); a=np.array(im)
    op=a[...,3]>40
    lab,n=ndimage.label(op); sz=ndimage.sum(op,lab,range(1,n+1))
    big=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>=12])
    # frange : pixel opaque dont <3 voisins opaques sur 8
    nb=ndimage.convolve(big.astype(int),np.ones((3,3),int),mode='constant')-big
    rgb=a[...,:3].astype(int); sat=rgb.max(2)-rgb.min(2)
    # couleur médiane locale : pixel très différent de ses voisins = parasite
    med=np.stack([ndimage.median_filter(rgb[...,c],size=3) for c in range(3)],-1)
    diff=np.abs(rgb-med).sum(2)
    bad=big&(((nb<3))|((nb<6)&(diff>150)))
    keep=big&~bad
    before=op.sum(); a[...,3]=np.where(keep,a[...,3],0)
    print(k,'retirés',int(before-keep.sum()),'sur',int(before))
    buf=io.BytesIO(); Image.fromarray(a).save(buf,'PNG',optimize=True); v[0]=base64.b64encode(buf.getvalue()).decode()
    bg=Image.new('RGBA',im.size,(30,30,30,255)); bg.alpha_composite(Image.fromarray(a)); bg.resize((im.width*4,im.height*4),Image.NEAREST).save('lot18/prev_%s.png'%k)
json.dump(d,open('lot4/px.json','w'))
