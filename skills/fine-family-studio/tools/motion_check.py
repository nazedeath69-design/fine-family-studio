#!/usr/bin/env python3
"""Motion check for a rendered demo: reads fight_track.json (per-frame x, y, hidden, lane, skate for every
character, written by fight_cap.js) and flags what reads as broken motion:
  TELEPORT  a visible character moves > 7 world px in one frame (fighters' dashes/launches are allowed with --fight;
            a jump within 3 frames of a teleport sound cue - the teleport power - is allowed)
  JITTER    x direction flips back and forth 3+ times within 8 frames while moving > 0.3 px a frame
  POP-IN    a character becomes visible more than 24 px inside the screen, away from a shop door (41, 117, 196)
usage: motion_check.py <render dir> [--fight]   exit 1 if anything is flagged"""
import json,sys,os
d=sys.argv[1];fight='--fight' in sys.argv
T=json.load(open(os.path.join(d,'fight_track.json')));issues=[]
try:EVL=json.load(open(os.path.join(d,'fight_events.json')))['log']
except Exception:EVL=[]
TPF=[round(e['t']*30) for e in EVL if e.get('k') in ('tp','teleport','blink')]   # an intended teleport power may jump
CRF=[(round(e['t']*30),e.get('who')) for e in EVL if e.get('k')=='carried']   # a carried body follows the carrier's shoulder, its x is not where it is drawn
DRF=[(round(e['t']*30),e.get('who')) for e in EVL if e.get('k') in('door','appear')]   # someone stepping out of the sky crack, or a driver climbing out of a car door appears there
ids=set(k for f in T for k in f)
DOORS=(41,117,196)
for i in ids:
    if fight and i in ('ins','vil'):lim=40
    elif fight:lim=12   # shortcut: blocked-hit shoves in a melee run ~8 px/frame for 3 frames; a real per-event check would be tighter
    else:lim=7
    prev=None;sgn=[];vis_prev=None
    for n,f in enumerate(T):
        if i not in f:prev=None;continue
        x,y,h,lz,sk=f[i]
        if vis_prev==1 and h==0 and n>2 and 24<x<216 and min(abs(x-q) for q in DOORS)>14 and not any(abs(n-f)<=6 and d==i for f,d in DRF):issues.append(f"POP-IN   {i} f{n} at x {x:.0f}")
        vis_prev=h
        if h:prev=None;sgn=[];continue
        if prev is not None:
            dx=x-prev[0];dy=y-prev[1]
            if (abs(dx)>lim or abs(dy)>lim+3) and not any(abs(n-q)<=3 for q in TPF) and not any(0<=n-f<=90 and d==i for f,d in CRF) and not any(0<=n-f<=6 and d==i for f,d in DRF):issues.append(f"TELEPORT {i} f{n} jumped {dx:+.1f},{dy:+.1f} px")
            s=(1 if dx>.3 else -1 if dx<-.3 else 0)
            if s:sgn.append((n,s));sgn=[q for q in sgn if n-q[0]<8]
            flips=sum(1 for a,b in zip(sgn,sgn[1:]) if a[1]!=b[1])
            if flips>=3:issues.append(f"JITTER   {i} f{n} x flips {flips}x in 8 frames");sgn=[]
        prev=(x,y)
# collapse repeats: one line per (kind,id) with first frame and count
from collections import OrderedDict
g=OrderedDict()
for s in issues:
    k=tuple(s.split()[:2]);g.setdefault(k,[]).append(s)
for k,v in g.items():print(v[0]+(f"  (+{len(v)-1} more)" if len(v)>1 else ''))
print('motion: OK' if not issues else f'motion: {len(issues)} flags');sys.exit(1 if issues else 0)
