from model import *
import copy
def up(d, zones, sectors=0, carriers=0):
    d=copy.deepcopy(d)
    for z in zones: n,k,m=d[z]; d[z]=(n+sectors,k+carriers,m)
    return d
T=["Intl terminal","Dom terminal"]
STEPS={}
for s in SOL:
    d0=DESIGN[s]; d1=up(d0,T,sectors=6); d2=up(d1,T,carriers=1); d3=up(d2,["Apron/cargo/fire","Expressway"],carriers=1)
    STEPS[s]=[("E0 installed",d0),("E1 +6 sectors per terminal",d1),("E2 +1 carrier in terminals",d2),("E3 +1 carrier road/apron",d3)]
if __name__=="__main__":
    for s in SOL:
        for name,d in STEPS[s]:
            r=simulate(s,100000,design=d,core_cap=150)
            cs=sum(v[0]*v[1] for v in d.values()); gbps=sum(v[0]*v[1]*v[2] for v in d.values())/1000
            print(f"{s} {name:30s} carrier-sectors={cs:3d} capacity={gbps:5.2f} Gbps block={r['blocking_pct']:5.2f}% thr={r['throughput_kbps']:4.0f} kbps")
