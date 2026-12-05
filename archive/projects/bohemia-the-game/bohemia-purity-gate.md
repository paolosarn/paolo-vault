#!/usr/bin/env python3
"""BOHEMIA PURITY GATE (7/10/26) — permanent regression gate, FACTORY LAW.
Runs on any tile repo file (light bake or HD chunk). Enforces:
  1. PURPLE RESERVATION LAW: zero purple pixels in world tiles
     (purple lives ONLY on the hatch prop + agent eyes/reveal — never in tiles)
  2. NO VOLCANO LAW: zero lava-hot emissive pixels
Usage: python3 bohemia_purity_gate.py <repo.txt> [--allow-cat CAT]  (repeatable)
Exit 0 = clean, exit 1 = violations listed."""
import json, base64, io, sys
import numpy as np
from PIL import Image

def check_png(b64, size=26):
    im=Image.open(io.BytesIO(base64.b64decode(b64))).convert('RGB').resize((size,size))
    a=np.asarray(im).astype(int)
    r,g,b=a[...,0],a[...,1],a[...,2]
    hot=int(((r>140)&(r>b+70)&(g<r)&(g>b)).sum())
    pur=int(((r>g+25)&(b>g+25)&(r>80)).sum())
    return hot,pur

def main():
    path=sys.argv[1]
    allow={a for i,a in enumerate(sys.argv) if i>1 and sys.argv[i-1]=='--allow-cat'}
    d=json.load(open(path))
    tiles=d.get('tiles') or {}
    if not tiles and 'packs' in d:  # HD chunk format
        tiles={p:[t['b64'] for t in arr] for p,arr in d['packs'].items()}
    bad=[]
    for cat,arr in tiles.items():
        if cat in allow: continue
        for i,b in enumerate(arr):
            hot,pur=check_png(b)
            if hot>0: bad.append((cat,i,'LAVA',hot))
            if pur>0: bad.append((cat,i,'PURPLE',pur))
    if bad:
        print("PURITY GATE: FAIL — %d violations"%len(bad))
        for cat,i,law,n in bad[:50]:
            print("  %s[%d] %s px=%d"%(cat,i,law,n))
        sys.exit(1)
    print("PURITY GATE: PASS — all tiles clean (purple=0, lava=0)")
    sys.exit(0)

if __name__=='__main__': main()
