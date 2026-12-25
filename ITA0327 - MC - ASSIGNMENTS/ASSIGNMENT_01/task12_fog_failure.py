from model import *
held, others = 25000, 13000; N = held+others
A = held*3*120/3600; data = held*0.100; emerg = held*0.01
print(f"Demand (terminal): {held*3} call attempts/h, {A:.0f} E, {held*6} data sessions/h, {data/1000:.2f} Gbps, {emerg:.0f} emergency calls/h, roamers {int(.4*held)}")
print(f"Re-registrations {N}; extra RTT = 2x300 km x 5 us/km + 7 ms routing = 10 ms")
def case(name, rrh, ch3, small, ch1, cap_mbps, core, storm, emerg_ok):
    total = rrh*ch3 + small*ch1
    b = (rrh*ch3*erlang_b(A*ch3/total, ch3) + small*ch1*(erlang_b(A*ch1/total, ch1) if small else 0))/total
    bg = N*2/3600; T = N*storm/(core-bg)
    setup = 0.795+0.12+0.06/(1-min(data/cap_mbps,0.95))
    e6 = (emerg_ok*T + (1-b if "Orig" in name else 0.999)*(21600-T))/21600
    print(f"{name}: blocking {100*b:5.2f}% | data load {100*data/cap_mbps:4.0f}% | re-attach {T/60:5.1f} min | setup {setup:.2f} s (+{T/2:.0f} s mean wait in recovery) | emergency success recovery {100*emerg_ok:.0f}%, 6 h {100*e6:.1f}%")
    return b, T
case("Original S2+E2 ", 21, 94, 0, 0, 21*3*38, 100, 2.5, 0.40)
case("Revised        ", 21, 142, 20, 46, 0.92*(21*3*38+20*50), 200, 1.1, 0.99)
