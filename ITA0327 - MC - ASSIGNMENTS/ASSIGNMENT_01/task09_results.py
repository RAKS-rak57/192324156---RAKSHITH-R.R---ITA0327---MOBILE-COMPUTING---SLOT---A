import csv, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from model import *
plt.rcParams.update({"font.family":"Liberation Serif","font.size":12})
R={s:{n:simulate(s,n) for n in LOADS} for s in SOL}
keys=["blocking_pct","access_delay_ms","ho_success_pct","throughput_kbps","utilisation_pct","hotzone_util_pct","core_load_pct"]
with open("../outputs/simulated_results.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["solution","users"]+keys)
    for s in SOL:
        for n in LOADS:
            w.writerow([s,n]+[round(R[s][n][k],2) for k in keys])
            print(s,f"{n:6d}"," ".join(f"{k.split('_')[0]}={R[s][n][k]:.1f}" for k in keys[:5]))
st={"S1":("o","-"),"S2":("s","--"),"S3":("^",":")}
for k,lab,fn,log in [("blocking_pct","Call blocking probability (%)","blocking",False),("access_delay_ms","Access delay (ms)","delay",False),
  ("throughput_kbps","Mean throughput per active user (kbit/s)","throughput",True),("ho_success_pct","Handover success (%)","handover",False),("utilisation_pct","Channel utilisation (%)","utilisation",False)]:
    plt.figure(figsize=(7,4.2))
    for s in SOL: plt.plot([n/1000 for n in LOADS],[R[s][n][k] for n in LOADS],marker=st[s][0],ls=st[s][1],color="black",label=s+" (simulated)")
    if log: plt.yscale("log")
    plt.xlabel("Concurrent users (thousands)"); plt.ylabel(lab); plt.grid(color="0.8"); plt.legend(); plt.tight_layout(); plt.savefig(f"../graphs/{fn}.png",dpi=170); plt.close()
for s in SOL:
    knee=next((n for n in range(5000,100001,1000) if simulate(s,n,trials=10)["blocking_pct"]>2 or simulate(s,n,trials=10)["hotzone_util_pct"]>100),None)
    print(f"{s} sharp degradation (blocking>2% or hottest zone >100% load) from about {knee} users")
