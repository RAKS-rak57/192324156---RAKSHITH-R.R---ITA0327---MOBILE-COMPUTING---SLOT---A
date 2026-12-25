from model import *
for s in SOL:
    t = sum(v[0] for v in DESIGN[s].values()); c = sum(v[0]*v[1] for v in DESIGN[s].values())
    print(f"{s}: {SOL[s]}\n    radio sectors={t}  carrier-sectors={c}")
    for z,(n,k,m) in DESIGN[s].items(): print(f"    {z:18s} sectors={n:3d} carriers/sector={k}  Mbps/carrier={m}")
