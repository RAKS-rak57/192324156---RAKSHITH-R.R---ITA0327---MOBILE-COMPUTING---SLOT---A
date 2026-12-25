import csv
from model import *
print("metric: predicted -> simulated")
for p in csv.DictReader(open("../data/predictions.csv")):
    r=simulate(p["solution"],int(p["users"]))
    print(f"{p['solution']} {p['condition']:8s} block {float(p['blocking_pct']):4.1f}->{r['blocking_pct']:5.2f}  delay {float(p['access_delay_ms']):4.0f}->{r['access_delay_ms']:5.0f}  HO {float(p['ho_success_pct']):3.0f}->{r['ho_success_pct']:5.1f}  thr {float(p['throughput_kbps']):5.0f}->{r['throughput_kbps']:5.0f}")
print("Sensitivity: other random seeds at 100k (blocking %)")
for sd in (1,2,3):
    print(f"  seed {sd}: "+"  ".join(f"{s}={simulate(s,100000,seed=sd,trials=10)['blocking_pct']:.2f}" for s in SOL))
print("Sensitivity: handover success if portal/boundary overlap is only 15-40 m")
for s in SOL:
    old=HO[s]; HO[s]=(old[0],15,40); print(f"  {s}: {simulate(s,100000)['ho_success_pct']:.1f}%"); HO[s]=old
