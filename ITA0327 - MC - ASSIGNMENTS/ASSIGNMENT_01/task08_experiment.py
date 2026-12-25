from model import *
print(f"Platform: Python analytical + Monte Carlo model, seed={SEED}, 20000 handover trials, loads={LOADS}")
print("TC1 tunnel drive at 120 km/h (20000 crossings, v fixed)")
for s in SOL:
    rng=random.Random(SEED); tm,lo,hi=HO[s]
    ok=sum(rng.uniform(lo,hi)/33.33 >= rng.lognormvariate(math.log(tm),.35) for _ in range(20000))
    print(f"  {s}: success {ok/200:.2f}%")
print("TC2 packed gate: 400 arrivals added to one sector already at design load (50k)")
for s in SOL:
    n,k,m=DESIGN[s]["Intl terminal"]
    base=50000*.35*DATA_KBPS/1000/n; load=(base+400*.3)/(k*m)
    a=50000*.35*VOICE_E/n+400*VOICE_E
    print(f"  {s}: sector data load {100*load:4.0f}%  voice blocking {100*erlang_b(a,CH*k-GUARD):5.2f}%")
print("TC3 one unit out of service in international terminal (50k and 100k)")
for s in SOL:
    for n in (50000,100000):
        a=simulate(s,n); b=simulate(s,n,fail="Intl terminal")
        za,zb=a["zones"]["Intl terminal"],b["zones"]["Intl terminal"]
        print(f"  {s} N={n:6d}: intlT blocking {100*za['blocking']:5.2f}->{100*zb['blocking']:5.2f}%  util {100*za['util']:3.0f}->{100*zb['util']:3.0f}%")
