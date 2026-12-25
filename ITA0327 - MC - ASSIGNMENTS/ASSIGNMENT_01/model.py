"""Common model for ITA0327 Assignment 1. All values are ASSUMED or SIMULATED, none measured."""
import math, random
SEED = 192324156
LOADS = [5000, 20000, 50000, 100000]
SOL = {"S1": "Distributed macro + in-building DAS", "S2": "Centralised RAN (C-RAN)",
       "S3": "Neutral-host small cells + local core"}
SHARE = {"Intl terminal": .35, "Dom terminal": .30, "Apron/cargo/fire": .15, "Expressway": .20}
VOICE_E = 1 * 90 / 3600          # Erlang per user (1 call/h, 90 s)
EMERG_E = 0.002 * 120 / 3600     # emergency class
DATA_KBPS = 50                   # busy-hour mean DL demand per concurrent user
ACTIVE = 0.10                    # fraction of users actively transferring
CH, GUARD = 32, 2                # VoLTE channels per carrier-sector, handover reserve
UTIL_MAX = 0.80
ROAMER = 0.15
# installed design (sized for 50,000 users): zone -> (radio sectors, carriers per sector, Mbps per carrier-sector)
DESIGN = {
 "S1": {"Intl terminal": (28, 1, 40), "Dom terminal": (24, 1, 40), "Apron/cargo/fire": (15, 1, 32), "Expressway": (24, 1, 32)},
 "S2": {"Intl terminal": (15, 2, 38), "Dom terminal": (13, 2, 38), "Apron/cargo/fire": (8, 2, 32), "Expressway": (24, 1, 32)},
 "S3": {"Intl terminal": (30, 1, 50), "Dom terminal": (24, 1, 50), "Apron/cargo/fire": (15, 1, 32), "Expressway": (24, 1, 32)},
}
CORE_CAP = {"S1": 150, "S2": 150, "S3": 60}     # registrations/s the serving MME/AMF can process
HO = {"S1": (0.65, 60, 160), "S2": (0.45, 80, 180), "S3": (0.65, 40, 140)}  # median HO time s, overlap m range

def erlang_b(a, c):
    b = 1.0
    for k in range(1, c + 1):
        b = a * b / (k + a * b)
    return b

def channels_for(a, gos=0.02):
    c = 1
    while erlang_b(a, c) > gos: c += 1
    return c

def capacity_E(c, gos=0.02):
    lo, hi = 0.0, 2.0 * c
    for _ in range(50):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if erlang_b(m, c) < gos else (lo, m)
    return lo

def simulate(sol, users, seed=SEED, design=None, fail=None, trials=20000, core_cap=None):
    rng = random.Random(seed)            # same demand draw for every solution
    design = design or DESIGN[sol]
    blk_num = blk_den = load = cap = thr_w = 0.0
    road_block = 0.0
    zones = {}
    for z, share in SHARE.items():
        n, carriers, mbps = design[z]
        w = [rng.gammavariate(12, 1) for _ in range(n)]   # non-uniform users per sector
        u = [users * share * x / sum(w) for x in w]
        if fail == z:                                      # one unit off air, 3 neighbours absorb it
            lost = u.pop(0)
            for i in range(3): u[i] += lost / 3
        zb = zu = 0.0
        for x in u:
            a = x * (VOICE_E + EMERG_E)
            b = erlang_b(a, CH * carriers - GUARD)
            c_mbps = carriers * mbps
            thr = min(5000.0, c_mbps * 1000 / max(x * ACTIVE, 1))
            blk_num += a * b; blk_den += a
            d = x * DATA_KBPS / 1000
            load += d; cap += c_mbps; thr_w += thr * x
            zb += a * b; zu += d / c_mbps
        zones[z] = {"blocking": zb / (users * share * (VOICE_E + EMERG_E)), "util": zu / len(u)}
        if z == "Expressway": road_block = zones[z]["blocking"]
    reg = users * 2 / 3600 + min(1200, users * .02) / 60      # background + 3 wide-body arrivals
    rho_core = reg / (core_cap or CORE_CAP[sol])
    rho_air = max(v["util"] for v in zones.values())
    delay = 40 / (1 - min(rho_air, .95)) + 20 / (1 - min(rho_core, .98))
    t_med, o_lo, o_hi = HO[sol]
    ok = 0
    for _ in range(trials):
        v = rng.uniform(22.2, 33.3)                       # 80-120 km/h
        need = rng.lognormvariate(math.log(t_med * (1 + 0.3 * min(rho_core, 1.5))), 0.35)
        dwell = rng.uniform(o_lo, o_hi) / v
        ok += dwell >= need and rng.random() > erlang_b(users * .2 / design["Expressway"][0] * VOICE_E, CH)
    return {"blocking_pct": 100 * blk_num / blk_den, "access_delay_ms": delay,
            "ho_success_pct": 100 * ok / trials, "throughput_kbps": thr_w / users,
            "utilisation_pct": 100 * min(load / cap, 1), "hotzone_util_pct": 100 * rho_air,
            "core_load_pct": 100 * rho_core, "zones": zones}
