from model import *
for s in SOL:
    for c,n in (("Night",5000),("Weekday",20000),("Holiday",100000)):
        r=simulate(s,n)
        print(f"{s} {c:8s} N={n:6d} block={r['blocking_pct']:6.2f}% delay={r['access_delay_ms']:6.0f} ms HOfail={100-r['ho_success_pct']:5.2f}% thr={r['throughput_kbps']:5.0f} kbps")
