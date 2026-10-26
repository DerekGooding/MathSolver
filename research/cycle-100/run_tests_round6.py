import mpmath as mp

mp.mp.dps = 100
mp.iv.dps = 60
iv = mp.iv

def iv_log_zeta(t, N=1000):
    s = iv.mpf(0)
    for n in range(2, N + 1):
        s += iv.mpf(n)**(-iv.mpf(t))
    r_lo = (iv.mpf(N + 1)**(iv.mpf(1 - t))) / iv.mpf(t - 1)
    r_hi = (iv.mpf(N)**(iv.mpf(1 - t))) / iv.mpf(t - 1)
    rem = iv.mpf([r_lo.a, r_hi.b])
    return iv.log1p(s + rem)

print("=== CONTAINMENT REGRESSION TEST FOR iv_log_zeta(t) (t=2..60) ===")
print("Reference values computed at dps=100; interval enclosures computed at iv.dps=60.")
all_passed = True
for t in range(2, 61):
    mp.mp.dps = 100
    true_val = mp.log(mp.zeta(t))
    iv_val = iv_log_zeta(t)
    a = iv_val.a.a
    b = iv_val.b.b
    contains = (a <= true_val <= b)
    width = b - a
    if not contains:
        print(f"FAIL at t={t}: true={true_val}, iv=[{a}, {b}]")
        all_passed = False
    if t in [2, 3, 4, 10, 20, 21, 22, 25, 26, 27, 30, 40, 50, 60]:
        print(f"t={t:2d}: true={float(true_val):.12e}, iv=[{float(a):.12e}, {float(b):.12e}], width={float(width):.2e}, contains={contains}")

print(f"Containment test result for all t in [2, 60]: {'PASSED (100% CONTAINED)' if all_passed else 'FAILED'}")
