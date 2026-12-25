from model import *
from task05_expansion import STEPS
print("At 100,000 users        blocking %   throughput kbit/s")
for s in SOL:
    r=simulate(s,100000); print(f"  {s} installed            {r['blocking_pct']:6.2f}        {r['throughput_kbps']:5.0f}")
    r=simulate(s,100000,design=STEPS[s][2][1],core_cap=150); print(f"  {s} after step E2        {r['blocking_pct']:6.2f}        {r['throughput_kbps']:5.0f}")
print("Selected: S2 + E2 for holidays, local breakout, portal antennas")
