"""Draws the profile-picture cards' photos (assets/textures/pfp_*.png) from cast_lineup.png (tools/cast_picture.py)."""
import os
from PIL import Image, ImageDraw, ImageFilter
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T=os.path.join(R,"assets","textures")
L=Image.open(os.path.join(R,"cast_lineup.png")).convert("RGBA"); W,H=L.size
names=["mayor","teacher","vince","sunny","principal","blaze"]
import sys
order=sys.argv[1:] or names
import numpy as np
from PIL import ImageDraw as _D
m=L.convert("RGB"); 
for xy in ((0,0),(W-1,0),(0,H-1),(W-1,H-1)): _D.floodfill(m,xy,(255,0,255),thresh=9)   # cut the studio background out
ar=np.array(m); al=np.where((ar==(255,0,255)).all(2),0,255).astype("uint8"); al[int(H*.72):]=0   # and the name labels
L.putalpha(Image.fromarray(al).filter(ImageFilter.MinFilter(3)))
a=L.split()[3]
# columns: find people by the gaps between names is fragile; heads are evenly spaced
box=a.getbbox(); x0,x1=box[0],box[2]; step=(x1-x0)/len(order)
def grad(c1,c2,n=512):
    g=Image.new("RGB",(n,n)); d=ImageDraw.Draw(g)
    for y in range(n): d.line((0,y,n,y),fill=tuple(int(p+(q-p)*y/n) for p,q in zip(c1,c2)))
    return g
BG=dict(mayor=((250,204,21),(202,138,4)),teacher=((134,239,172),(22,163,74)),vince=((71,85,105),(15,23,42)),sunny=((125,211,252),(14,165,233)),principal=((252,165,165),(185,28,28)),blaze=((196,181,253),(109,40,217)))
heads={}
for i,n in enumerate(order):
    cx=x0+step*(i+.5); s=step*0.86
    col=L.crop((int(cx-step/2),0,int(cx+step/2),H)); top=col.split()[3].getbbox()[1]
    c=L.crop((int(cx-s/2),int(top-s*.06),int(cx+s/2),int(top-s*.06+s))).resize((512,512),Image.LANCZOS)
    heads[n]=c; g=grad(*BG[n]); g.paste(c,(0,0),c); g.save(os.path.join(T,"pfp_%s.png"%n))
g=grad((191,219,254),(96,165,250)); 
for k,(x,y) in enumerate(((0,20),(200,20),(-20,200),(220,200))):
    c=heads["principal"].resize((312,312)); g.paste(c,(x,y),c)
g.save(os.path.join(T,"pfp_group.png"))
g=Image.new("RGB",(512,512),(214,219,227)); d=ImageDraw.Draw(g)
d.ellipse((156,90,356,300),fill=(140,148,162)); d.ellipse((66,330,446,760),fill=(140,148,162)); g.save(os.path.join(T,"pfp_none.png"))
