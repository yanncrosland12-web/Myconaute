"""Lot 17 : raw/lot17_<key>.png (fond blanc) -> lot9/px.json[key] (même boîte), lissé ; ajoute key à lot17/smooth.json"""
import sys,io,json,base64,os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage
for k in sys.argv[1:]:
    im=Image.open('raw/lot17_%s.png'%k).convert('RGB'); tmp=im.copy()
    for xy in [(0,0),(im.width-1,0),(0,im.height-1),(im.width-1,im.height-1)]: ImageDraw.floodfill(tmp,xy,(255,0,255),thresh=40)
    t=np.array(tmp); bgm=(t[:,:,0]==255)&(t[:,:,1]==0)&(t[:,:,2]==255)
    # héroïne d'échelle à droite : on garde la plus grande composante
    fg=~bgm; dil=ndimage.binary_dilation(fg,iterations=8)
    lab,n=ndimage.label(dil)
    if n>1:
        sz=ndimage.sum(dil,lab,range(1,n+1)); big=1+int(np.argmax(sz)); bgm=~(fg&(lab==big))
    t0=np.array(im).astype(int); wh=(t0.min(2)>228)&((t0.max(2)-t0.min(2))<14)&bgm.__invert__()
    lab2,n2=ndimage.label(wh)
    for i in range(1,n2+1):
        if (lab2==i).sum()>=300: bgm|=(lab2==i)
    a=(~bgm).astype(np.uint8)*255
    a=np.asarray(Image.fromarray(a).filter(ImageFilter.MinFilter(5)))
    g=Image.fromarray(np.dstack([np.array(im),a]),'RGBA'); g=g.crop(g.getbbox())
    out=json.load(open('lot9/px.json')); d=out[k]; x,y,w,h=d[1:5]
    ob=Image.open(io.BytesIO(base64.b64decode(json.load(open('lot17/furn_keep.json'))[k][0]))).convert('RGBA'); bb=ob.getbbox(); iw,ih=ob.size
    # emprise d'origine dans la boîte
    bx0,by0,bx1,by1=bb; ox=x+w*bx0/iw; oy=y+h*by0/ih; ow=w*(bx1-bx0)/iw; oh=h*(by1-by0)/ih
    nh=oh; nw=nh*g.width/g.height
    if nw>ow: nw=ow; nh=nw*g.height/g.width
    if k in ('s_trappe','s_caisse'): nw,nh=ow,oh
    if k=='s_comptoir': nw=ow; nh=nw*g.height/g.width   # objet plat au sol : on remplit l'emprise (perspective)
    cx=ox+ow/2; bot=oy+oh
    tw=max(8,round(nw*2.2)); th=max(8,round(nh*2.2)); g=g.resize((tw,th),Image.LANCZOS)
    g=g.quantize(colors=160,method=Image.FASTOCTREE,dither=Image.Dither.NONE).convert('RGBA')
    full=Image.new('RGBA',(round(w*2.2),round(h*2.2)),(0,0,0,0))
    px_=round((cx-nw/2-x)*2.2); py_=round((bot-nh-y)*2.2); full.alpha_composite(g,(max(0,px_),max(0,py_)))
    buf=io.BytesIO(); full.save(buf,'PNG',optimize=True)
    out[k]=[base64.b64encode(buf.getvalue()).decode(),x,y,w,h]; json.dump(out,open('lot9/px.json','w'))
    sm=json.load(open('lot17/smooth.json')) if os.path.exists('lot17/smooth.json') else []
    if k not in sm: sm.append(k); json.dump(sm,open('lot17/smooth.json','w'))
    bgp=Image.new('RGBA',full.size,(60,40,90,255)); bgp.alpha_composite(full); bgp.resize((full.width*3,full.height*3),Image.NEAREST).save('lot17/prev_%s.png'%k)
    print(k,full.size,'obj',g.size)
