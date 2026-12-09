from PIL import Image,ImageDraw,ImageFilter
import numpy as np,random,sys,math
from pathlib import Path
W,H=1180,500
y,x=np.mgrid[:H,:W]
random.seed(340)
dist=np.sqrt(((x-690)/760)**2+((y-184)/450)**2)
a=np.zeros((H,W,3)); mild=np.random.default_rng(341).normal(0,1.68,(H,W))
for i,(b,g) in enumerate([(38,93),(50,56),(54,32)]): a[:,:,i]=b+g*np.maximum(0,1-dist)**1.85+mild
im=Image.fromarray(np.clip(a,0,255).astype('uint8'),'RGB');d=ImageDraw.Draw(im)
# Screenprinted transmission rings from the same point as the split in the tutorial.
for r in [66,111,165,222,285,345]:
 d.arc((699-r,197-r,699+r,197+r),start=161,end=347,fill=(179,147,106),width=1+(r%3==0))
for slope in [-.38,.44]:
 d.polygon([(566,502),(686,195),(699,195),(1110 if slope<0 else 607,502)],fill=(75,89,76))
# Distant, sharply offset neon towers. No real building or configuration referenced.
for layer,base in enumerate([372,438,496]):
 pos=-24
 while pos<W:
  width=random.randrange(22,73);h=random.randrange(40,135 if layer<2 else 100);top=base-h
  color=([(65,92,88),(44,67,67),(28,47,52)])[layer]
  d.polygon([(pos,base),(pos,top+8),(pos+8,top),(pos+width-4,top),(pos+width-4,base)],fill=color)
  if random.random()<.4:
   off=random.randrange(5,max(6,width-8));topline=top-random.randrange(8,31)
   d.line((pos+off,top,pos+off,topline),fill=(144,125,92),width=2)
   d.circle((pos+off,topline),2,fill=(223,126,77))
  for xx in range(pos+7,pos+width-7,9):
   for yy in range(top+12,base-6,10):
    if random.random()<(0.21 if layer<2 else .1):
     d.line((xx,yy,xx+2,yy),fill=random.choice([(154,153,108),(181,137,88),(121,151,126)]),width=1)
  pos+=width+random.randrange(2,12)
# Fictional stepped broadcast-centre tower with cream light, framed by a massive abstract moon-shadow.
d.ellipse((550,46,840,304),fill=(172,112,77),outline=(226,162,105),width=2)
for iy in range(51,304,4):
    span=145*math.sqrt(max(0,1-((iy-175)/129)**2))
    d.line((695-span,iy,695+span,iy),fill=(151,96,70),width=1)
sil=[(551,418),(566,278),(586,246),(602,226),(612,169),(625,152),(643,173),(664,188),(686,157),(721,141),(753,158),(781,147),(795,181),(817,196),(842,233),(860,278),(852,336),(886,388),(904,434)]
d.polygon(sil,fill=(33,51,53))
d.line(sil[2:17],fill=(228,144,94),width=4)
d.line((639,242,660,222,699,210,729,213),fill=(69,85,74),width=3)
d.line((746,210,758,213),fill=(252,202,128),width=4)
for rr in [18,27,39]:
 d.arc((695-rr,318-rr,695+rr,318+rr),start=200,end=345,fill=(234,168,101),width=2)
d.polygon([(618,493),(624,365),(647,365),(647,342),(669,342),(680,322),(707,316),(730,336),(740,336),(740,363),(778,363),(778,493)],fill=(31,56,58),outline=(127,157,133))
d.line((698,323,698,277),fill=(251,177,105),width=4)
for j in range(7):
 for xx in [638,652,666,719,733,747,761]:
  if (j+xx)%3!=0: d.rectangle((xx,378+12*j,xx+3,381+12*j),fill=(235,157-3*j,89))
d.line((0,487,1180,487),fill=(142,147,110),width=2)
d.line((0,494,1180,494),fill=(86,112,97),width=1)
n=np.asarray(im).astype(np.int16);g=np.random.default_rng(344).normal(0,1.9,(H,W,1)); 
n=np.clip(n+g,0,255).astype(np.uint8);Image.fromarray(n).save(sys.argv[1],'WEBP',quality=84,method=6)
