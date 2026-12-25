from model import *
print("Arriving wide-body: 400 roamers, 300 kbps burst each, switch-on spread over 20 s")
print(f"Burst data demand = {400*0.3:.0f} Mbps; attach rate = {400/20:.0f}/s")
G = 400/20/200
print(f"RACH: 200 occasions/s x 54 preambles, load per occasion={G:.2f}, collision prob={100*(1-math.exp(-G/54)):.2f}% -> not limiting")
print("Gate area: S1 = 1 DAS sector (40 Mbps) -> load %.0f%%" % (120/40*100))
print("S2 international fronthaul: 8 x 10G wavelengths x 4 = 32 carrier-sectors max; 30 in use")
print("S3 local core: capacity 60 registrations/s")
for n in LOADS:
    print(f"N={n:6d}", end="")
    for s in SOL:
        r = simulate(s,n)
        cs = DESIGN[s]["Intl terminal"]; dem = n*.35*DATA_KBPS/1000
        print(f" | {s}: intlT air {100*dem/(cs[0]*cs[1]*cs[2]):3.0f}% core {r['core_load_pct']:3.0f}%", end="")
    print()
for k in (1,3):
    reg = 100000*2/3600 + 400*k/20
    print(f"{k} arrival(s) at 100k: registrations {reg:.1f}/s -> S1/S2 {100*reg/150:.0f}%, S3 {100*reg/60:.0f}%")
