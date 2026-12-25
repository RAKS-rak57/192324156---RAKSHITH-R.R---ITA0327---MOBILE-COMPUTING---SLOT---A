from model import *
print("Offered load")
for n in LOADS: print(f"  {n:6d} users: voice {n*VOICE_E:7.1f} E, emergency {n*EMERG_E:5.2f} E, data {n*DATA_KBPS/1e6:.2f} Gbps")
print(f"Capacity at 2% GoS: {CH-GUARD} ch -> {capacity_E(CH-GUARD):.1f} E; {2*CH-GUARD} ch -> {capacity_E(2*CH-GUARD):.1f} E")
print("Channels per sector needed for offered load in installed design")
for s in SOL:
    for n in LOADS:
        a = n*.35*VOICE_E/DESIGN[s]["Intl terminal"][0]
        print(f"  {s} N={n:6d} intl-terminal A={a:5.1f} E -> channels {channels_for(a)}")
print("Sectors (carrier-sectors) needed = max(data, voice)")
for s in SOL:
    for n in LOADS:
        tot=0
        for z,(cnt,k,m) in DESIGN[s].items():
            d = n*SHARE[z]*DATA_KBPS/1000/(m*UTIL_MAX); v = n*SHARE[z]*VOICE_E/capacity_E(CH-GUARD)
            need = math.ceil(max(d,v))
            if z=="Expressway": need=max(need,24)
            tot+=need
        print(f"  {s} N={n:6d}: {tot}")
print("Reuse: D=R*sqrt(3N); SIR=(sqrt(3N))^n / i0, n=3.5")
for N in (1,3):
    D = 1.2*math.sqrt(3*N)
    for i0 in (6,2):
        sir = 10*math.log10(math.sqrt(3*N)**3.5/i0)
        print(f"  N={N} R=1.2 km D={D:.2f} km i0={i0}: SIR={sir:.1f} dB")
pl = lambda d,n: 37.6+10*n*math.log10(d)
L = pl(400,2.2); rx = 23+11-2-L-8-10-8
print(f"Tunnel UL: PL(400 m,n=2.2)={L:.1f} dB, Prx={rx:.1f} dBm, sensitivity -118 -> margin {rx+118:.1f} dB")
L = pl(40,3.0)+10; rs = 15-L-8
print(f"Gate DL (DAS/small cell/RRH 40 m): PL={L:.1f} dB, RSRP={rs:.1f} dBm, margin {rs+110:.1f} dB over -110")
rx = 23+2-L-8
print(f"Gate UL: Prx={rx:.1f} dBm, margin {rx+118:.1f} dB over -118")
hata = 46.3+33.9*math.log10(1800)-13.82*math.log10(30)
rs = 32.2-hata-20-10-8
print(f"Gate from outdoor macro at 1 km: PL={hata:.1f}+30 dB, RSRP={rs:.1f} dBm -> FAILS")
reg = 100000*2/3600+20
print(f"Control: PRACH 200x54={200*54} preambles/s; registrations at 100k = {reg:.1f}/s")
print("Handover reserve: 2 of 32 channels per carrier-sector")
