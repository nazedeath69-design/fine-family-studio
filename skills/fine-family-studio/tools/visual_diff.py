#!/usr/bin/env python3
"""Visual regression: compare a render with its baseline.
usage: visual_diff.py <baseline dir> <render dir> [--every 60] [--sheet out.jpg]
Samples every Nth frame present in both, measures mean absolute pixel difference (0-255) on a 240x135 downscale,
prints the worst frames and writes a before|after sheet of the 4 most changed ones. Exit 1 when any sample differs
by more than 6 (a real visual change: worth a look, not necessarily a bug)."""
import sys,os,glob
from PIL import Image
import numpy as np
a=sys.argv[1];b=sys.argv[2];ev=int(sys.argv[sys.argv.index('--every')+1]) if '--every' in sys.argv else 60
sheet=sys.argv[sys.argv.index('--sheet')+1] if '--sheet' in sys.argv else None
fa={os.path.basename(p) for p in glob.glob(os.path.join(a,'f*.jpg'))};fb={os.path.basename(p) for p in glob.glob(os.path.join(b,'f*.jpg'))}
names=sorted(fa&fb)[::ev];res=[]
for n in names:
    x=np.asarray(Image.open(os.path.join(a,n)).convert('RGB').resize((240,135))).astype(int)
    y=np.asarray(Image.open(os.path.join(b,n)).convert('RGB').resize((240,135))).astype(int)
    res.append((abs(x-y).mean(),n))
full=len(fa)>len(fb)*.5
if full and len(fa)!=len(fb):print(f'frame count changed: {len(fa)} -> {len(fb)}')
if not full and fb and max(fb)<max(fa):print(f'render shorter than baseline: ends {max(fb)} < {max(fa)}')
res.sort(reverse=True)
for d,n in res[:5]:print(f'{n} diff {d:5.2f}')
if sheet and res:
    top=res[:4];S=Image.new('RGB',(960,270*len(top)))
    for i,(d,n) in enumerate(top):S.paste(Image.open(os.path.join(a,n)).resize((480,270)),(0,i*270));S.paste(Image.open(os.path.join(b,n)).resize((480,270)),(480,i*270))
    S.save(sheet)
bad=[r for r in res if r[0]>6] or (full and len(fa)!=len(fb)) or (not full and fb and max(fb)<max(fa))
print('visual: CHANGED' if bad else 'visual: same');sys.exit(1 if bad else 0)
