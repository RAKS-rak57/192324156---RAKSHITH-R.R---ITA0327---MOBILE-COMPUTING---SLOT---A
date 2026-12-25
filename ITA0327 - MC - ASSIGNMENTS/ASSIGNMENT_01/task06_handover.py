from model import *
v=120/3.6
t={"measurement/filtering":0.20,"A3 time-to-trigger":0.32,"preparation (S1 via MME)":0.15,"execution":0.06}
T=sum(t.values())
for k,x in t.items(): print(f"  {k:26s}{x*1000:5.0f} ms")
print(f"Total needed T={T*1000:.0f} ms; minimum overlap = v*T = {v*T:.1f} m")
for name,d in (("FAIL: tunnel exit, no portal antenna",15),("SUCCESS: portal antenna overlap",120)):
    dw=d/v
    print(f"{name}: overlap {d} m, dwell {dw:.2f} s, margin {dw-T:+.2f} s -> {'handover completes' if dw>T else 'radio link failure, RRC re-establishment'}")
print(f"Cell dwell: 2 km cell {2000/v:.0f} s; 2.5 km tunnel {2500/v:.0f} s")
