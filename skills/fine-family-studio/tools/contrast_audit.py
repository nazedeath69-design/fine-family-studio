#!/usr/bin/env python3
"""Prop contrast audit: does a prop stand out from what is right behind it?
usage: contrast_audit.py frame.jpg name:x,y,w,h [name:x,y,w,h ...]   (world px, 240x135 world; frames are 4x)
For each rect, compares the prop's median luminance with a 3 px ring around it (WCAG contrast ratio).
Rule (world-props.md): passes with brightness contrast >= 1.6 OR colour difference (CIE76 dE) >= 25; otherwise add a dark outline or change the colour."""
import sys
from PIL import Image
def lum(p):
    def c(v):v/=255;return v/12.92 if v<=.03928 else ((v+.055)/1.055)**2.4
    r,g,b=p[:3];return .2126*c(r)+.7152*c(g)+.0722*c(b)
def lab(p):
    def c(v):v/=255;return v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
    r,g,b=[c(v) for v in p[:3]];X=(.4124*r+.3576*g+.1805*b)/.9505;Y=.2126*r+.7152*g+.0722*b;Z=(.0193*r+.1192*g+.9505*b)/1.089
    f=lambda t:t**(1/3) if t>.008856 else 7.787*t+16/116
    return (116*f(Y)-16,500*(f(X)-f(Y)),200*(f(Y)-f(Z)))
def mlab(ps):ls=[lab(q) for q in ps];return tuple(med([l[k] for l in ls]) for k in range(3)) if ls else (0,0,0)
def med(xs):xs=sorted(xs);return xs[len(xs)//2] if xs else 0
im=Image.open(sys.argv[1]).convert('RGB');S=im.width/240;px=im.load();fails=0
for a in sys.argv[2:]:
    n,r=a.split(':');x,y,w,h=[float(v) for v in r.split(',')]
    X0,Y0,X1,Y1=int(x*S),int(y*S),int((x+w)*S),int((y+h)*S);g=int(3*S)
    P_in=[px[i,j] for i in range(X0,X1) for j in range(Y0,Y1) if 0<=i<im.width and 0<=j<im.height]
    P_rg=[px[i,j] for i in range(X0-g,X1+g) for j in range(Y0-g,Y1+g) if 0<=i<im.width and 0<=j<im.height and not (X0<=i<X1 and Y0<=j<Y1)]
    ins=[lum(px[i,j]) for i in range(X0,X1) for j in range(Y0,Y1) if 0<=i<im.width and 0<=j<im.height]
    ring=[lum(px[i,j]) for i in range(X0-g,X1+g) for j in range(Y0-g,Y1+g) if 0<=i<im.width and 0<=j<im.height and not (X0<=i<X1 and Y0<=j<Y1)]
    a1,a2=med(ins),med(ring);cr=(max(a1,a2)+.05)/(min(a1,a2)+.05);L1,L2=mlab(P_in),mlab(P_rg);dE=sum((u-v)**2 for u,v in zip(L1,L2))**.5;ok=cr>=1.6 or dE>=25;fails+=not ok
    print(f"{n:14s} contrast {cr:4.2f}  colour diff {dE:5.1f}  {'ok' if ok else 'LOW - outline or recolour'}")
sys.exit(1 if fails else 0)
