#!/usr/bin/env python3
"""Fine Family asset library.
  python3 library.py list [category-prefix]     e.g. list weapon
  python3 library.py find <word>                searches name, tags, traits
  python3 library.py add <id> "<name>" <category> "<tags,comma>" "<traits>" <status> "<where>"
  python3 library.py index                      rebuilds library/INDEX.md
"""
import json,sys,os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','library')
P=os.path.join(D,'catalog.json')
def load(): return json.load(open(P))
def save(c): json.dump(c,open(P,'w'),indent=1,ensure_ascii=False)
def show(a): print(f"[{a['status']}] {a['name']} ({a['id']}) - {a['category']} | {','.join(a['tags'])}\n    {a['traits']}  @ {a['where']}")
def index(c):
    cats={}
    for a in c['assets']: cats.setdefault(a['category'].split('/')[0],[]).append(a)
    out=['# Asset Library Index (generated; edit catalog.json, then run: python3 tools/library.py index)\n']
    for k in sorted(cats):
        out.append(f'\n## {k.title()}\n\n| Name | Type | Status | Tags | Characteristics |\n|---|---|---|---|---|')
        for a in sorted(cats[k],key=lambda x:x['name']):
            out.append(f"| {a['name']} | {a['category']} | {a['status']} | {', '.join(a['tags'])} | {a['traits']} |")
    open(os.path.join(D,'INDEX.md'),'w').write('\n'.join(out)+'\n')
c=load(); a=sys.argv[1:]
if not a: print(__doc__)
elif a[0]=='list':
    for x in c['assets']:
        if len(a)<2 or x['category'].startswith(a[1]): show(x)
elif a[0]=='find':
    w=a[1].lower()
    for x in c['assets']:
        if w in json.dumps(x).lower(): show(x)
elif a[0]=='add':
    _,i,n,cat,t,tr,st,wh=a
    c['assets']=[x for x in c['assets'] if x['id']!=i]
    c['assets'].append(dict(id=i,name=n,category=cat,tags=[s.strip() for s in t.split(',') if s.strip()],traits=tr,status=st,where=wh))
    save(c); index(c); print('added',i)
elif a[0]=='index': index(c); print('ok')
