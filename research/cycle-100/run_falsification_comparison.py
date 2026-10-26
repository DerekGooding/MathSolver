"""
Falsification Backtest: Small-Argument Verification of Analytical Bounds
======================================================================
Tests the primorial error exponent E(p) (with all 6 constituent terms)
and the Colossally Abundant upper bound U(x1) against ground-truth values
computed via prime sieve for p in {10^6, 10^7, 10^8, 10^9, 10^10}.
"""

import mpmath as mp

mp.mp.dps = 60
mp.iv.dps = 60
iv = mp.iv

ground_truth = [
    {"target": 1000000, "p": 999983, "theta": 998484.1750256342, "psi": 999586.5974956343, "true_log_R_inf": 1.487466967731e-4, "true_log_R_26": 1.487317952185e-4, "ca_true_log_G": -5.733107003669e-5},
    {"target": 10000000, "p": 9999991, "theta": 9995179.3178563118, "psi": 9998539.4033459574, "true_log_R_inf": 3.948736693271e-5, "true_log_R_26": 3.947246537805e-5, "ca_true_log_G": -1.532392037928e-5},
    {"target": 100000000, "p": 99999989, "theta": 99987730.0180220008, "psi": 99998242.7966270596, "true_log_R_inf": 1.069129975395e-5, "true_log_R_26": 1.067639819929e-5, "ca_true_log_G": -4.305407447447e-6},
    {"target": 1000000000, "p": 999999937, "theta": 999968978.5775661469, "psi": 1000001595.9904267788, "true_log_R_inf": 2.980305198186e-6, "true_log_R_26": 2.965403643529e-6, "ca_true_log_G": -1.206591053737e-6},
    {"target": 10000000000, "p": 9999999967, "theta": 9999939830.6577568054, "psi": 10000042119.8334178925, "true_log_R_inf": 8.524610741745e-7, "true_log_R_26": 8.375595195176e-7, "ca_true_log_G": -4.054410935872e-7}
]

B = iv.mpf('2.169e25')

def iv_int_m0(m0_str, b1_val, b2_val):
    m0 = iv.mpf(m0_str)
    b1 = iv.mpf(b1_val)
    b2 = iv.mpf(b2_val)
    return m0 * (iv.log(b2 / b1) + iv.mpf(1) / b1 - iv.mpf(1) / b2)

b_B = iv.log(B)
C1_refined = (
    iv_int_m0('1.405e-10', b_B, 60)
    + iv_int_m0('1.2312e-11', 60, 70)
    + iv_int_m0('2.7930e-12', 70, 100)
    + iv_int_m0('2.4530e-12', 100, 500)
    + iv_int_m0('1.9999e-12', 500, 2000)
    + iv_int_m0('1.9228e-12', 2000, 3000)
    + iv_int_m0('4.5998e-14', 3000, 4000)
    + iv.mpf('2.9283e-12') * (iv.mpf(1) / iv.mpf(4000) + iv.mpf(1) / (iv.mpf(2) * iv.mpf(4000)**2))
)

C_crit = iv.mpf('0.04611777')
C_tail = iv.mpf('2.959408e-12')
C_lin  = iv.mpf('1.838')
X_70_iv = iv.exp(iv.mpf(70))

def bound_I_psi_exact_iv(x, X_high):
    B_x = C_crit * x**iv.mpf('1.5') + C_tail * x**iv.mpf(2) + C_lin * x
    w_x = (iv.mpf(1) + iv.log(x)) / (x**iv.mpf(2) * iv.log(x)**iv.mpf(2))
    boundary_low = iv.mpf(2) * B_x * w_x
    term_crit = iv.mpf(3) * C_crit / (iv.sqrt(x) * iv.log(x))
    term_tail = iv.mpf(2) * C_tail * (iv.log(iv.log(X_high) / iv.log(x)) + iv.mpf(1) / iv.log(x) - iv.mpf(1) / iv.log(X_high))
    term_lin  = iv.mpf(2) * C_lin / (x * iv.log(x))
    return boundary_low + term_crit + term_tail + term_lin

a1 = iv.mpf(1) + iv.mpf('1.93378e-8')
a2 = iv.mpf('1.1211')

def evaluate_E_terms(p_val):
    p = iv.mpf(p_val)
    lp = iv.log(p)
    sp = iv.sqrt(p)
    
    t1_tail_t = iv.mpf(2) / p
    t2_prime_power = iv.mpf('1.02') / ((p - iv.mpf(1)) * lp)
    
    delta_max = lp * (lp - iv.mpf(2)) / (iv.mpf(8) * iv.pi * sp)
    t3_R_nonlin = -delta_max / lp - iv.log(iv.mpf(1) + iv.log(iv.mpf(1) - delta_max) / lp)
    
    t4_C1 = C1_refined
    
    c_diff = a1 + a2 * p**(-iv.mpf(1)/iv.mpf(6))
    t5_I_diff = c_diff * (iv.mpf(2) / (sp * lp))
    
    t6_I_psi = bound_I_psi_exact_iv(p, B)
    
    E_total = t1_tail_t + t2_prime_power + t3_R_nonlin + t4_C1 + t5_I_diff + t6_I_psi
    return {
        "tail_t": t1_tail_t,
        "prime_power": t2_prime_power,
        "R_nonlin": t3_R_nonlin,
        "C1": t4_C1,
        "I_diff": t5_I_diff,
        "I_psi": t6_I_psi,
        "total": E_total
    }

def compute_U_ca(x1_val):
    x1 = iv.mpf(x1_val)
    lx1 = iv.log(x1)
    sx1 = iv.sqrt(x1)
    
    y_minus = iv.sqrt(iv.mpf(2) * x1 * lx1 / iv.log(iv.mpf(2) * x1))
    y_plus  = iv.sqrt(iv.mpf(2) * x1)
    
    theta_x2_min = y_minus * (iv.mpf(1) - iv.mpf('0.010236') / iv.log(y_minus))
    ca_denom_shift = -theta_x2_min / (x1 * lx1)
    
    lyp = iv.log(y_plus)
    sum_p2_min = (iv.mpf(1) - iv.mpf('0.010236') / lyp) * (iv.mpf(1) / (y_plus * lyp) - iv.mpf(1) / (x1 * lx1)) - iv.mpf(1) / (y_plus * lyp**iv.mpf(2))
    ca_trunc_Pi2 = -sum_p2_min
    
    c_diff_x1 = a1 + a2 * x1**(-iv.mpf(1)/iv.mpf(6))
    I_diff = c_diff_x1 * (iv.mpf(2) / (sx1 * lx1))
    I_psi  = bound_I_psi_exact_iv(x1, X_70_iv)
    R_nonlin = iv.mpf(10) / (x1 * lx1)
    
    # Tail beyond e^70:
    def iv_int_m0_interval(m0_str, b1_val, b2_val):
        m0 = iv.mpf(m0_str)
        b1 = iv.mpf(b1_val)
        b2 = iv.mpf(b2_val)
        return m0 * (iv.log(b2 / b1) + iv.mpf(1) / b1 - iv.mpf(1) / b2)

    C1_e70 = (
        iv_int_m0_interval('2.7930e-12', 70, 100)
        + iv_int_m0_interval('2.4530e-12', 100, 200)
        + iv_int_m0_interval('2.1816e-12', 200, 300)
        + iv_int_m0_interval('2.0903e-12', 300, 400)
        + iv_int_m0_interval('2.0399e-12', 400, 500)
        + iv_int_m0_interval('1.9999e-12', 500, 700)
        + iv_int_m0_interval('1.9765e-12', 700, 1000)
        + iv_int_m0_interval('1.9476e-12', 1000, 2000)
        + iv_int_m0_interval('1.9228e-12', 2000, 3000)
        + iv_int_m0_interval('4.5998e-14', 3000, 4000)
        + iv.mpf('2.9283e-12') * (iv.mpf(1) / iv.mpf(4000) + iv.mpf(1) / (iv.mpf(2) * iv.mpf(4000)**2))
    )
    return ca_denom_shift + ca_trunc_Pi2 + I_diff + I_psi + C1_e70 + R_nonlin

print("=" * 110)
print("FALSIFICATION BACKTEST: PRIMORIAL BOUND E(p) VS TRUTH (t = 26 & t = inf)")
print("=" * 110)

all_primorial_passed = True
all_ca_passed = True

for row in ground_truth:
    p = row["p"]
    tgt = row["target"]
    terms = evaluate_E_terms(p)
    E_val = mp.mpf(terms["total"].b)
    
    true_26 = mp.mpf(row["true_log_R_26"])
    true_inf = mp.mpf(row["true_log_R_inf"])
    
    # E(p) is formulated for t-free integers (specifically t=26 bound)
    # Check E(p) >= true_26 and E(p) >= true_inf
    p_passed_26 = bool(E_val >= true_26)
    p_passed_inf = bool(E_val >= true_inf)
    if not (p_passed_26 and p_passed_inf):
        all_primorial_passed = False
        
    ratio_26 = float(E_val / true_26)
    ratio_inf = float(E_val / true_inf)
    
    print(f"\n--- Target: 10^{int(mp.log10(tgt))} | Prime p = {p} ---")
    print(f"  True log(R_inf e^-gamma): {float(true_inf):.8e}")
    print(f"  True log(R_26  e^-gamma): {float(true_26):.8e}")
    print(f"  Six Terms of E(p):")
    print(f"    1. tail_t:       {float(mp.mpf(terms['tail_t'].b)):.6e}")
    print(f"    2. prime_power:  {float(mp.mpf(terms['prime_power'].b)):.6e}")
    print(f"    3. R_nonlin:     {float(mp.mpf(terms['R_nonlin'].b)):.6e}")
    print(f"    4. C1_refined:   {float(mp.mpf(terms['C1'].b)):.6e}")
    print(f"    5. I_diff:       {float(mp.mpf(terms['I_diff'].b)):.6e}")
    print(f"    6. I_psi:        {float(mp.mpf(terms['I_psi'].b)):.6e}")
    print(f"  TOTAL E(p):        {float(E_val):.8e}")
    print(f"  E(p) >= True(26)?  {p_passed_26} (Ratio: {ratio_26:.4f}x)")
    print(f"  E(p) >= True(inf)? {p_passed_inf} (Ratio: {ratio_inf:.4f}x)")

print("\n" + "=" * 110)
print("FALSIFICATION BACKTEST: COLOSSALLY ABUNDANT BOUND U(x1) VS TRUE log G(n_eps)")
print("=" * 110)
print(f"{'Target':>10s} | {'Prime x1':>12s} | {'True log G(n_eps)':>20s} | {'U(x1) Upper Bound':>20s} | {'U >= True?':>12s} | {'U < 0?':>10s}")
print("-" * 90)

for row in ground_truth:
    p = row["p"]
    tgt = row["target"]
    u_res = compute_U_ca(p)
    u_val = mp.mpf(u_res.b)
    true_ca = mp.mpf(row["ca_true_log_G"])
    
    ca_bound_holds = bool(u_val >= true_ca)
    is_neg = bool(u_val < 0)
    if not ca_bound_holds:
        all_ca_passed = False
        
    print(f"10^{int(mp.log10(tgt)):<7d} | {p:12d} | {float(true_ca):20.10e} | {float(u_val):20.10e} | {str(ca_bound_holds):>12s} | {str(is_neg):>10s}")

print("-" * 90)
print(f"ALL PRIMORIAL BOUNDS VALID (E(p) >= TRUTH): {all_primorial_passed}")
print(f"ALL COLOSSALLY ABUNDANT BOUNDS VALID (U(x1) >= TRUTH): {all_ca_passed}")
assert all_primorial_passed and all_ca_passed, "FALSIFICATION BACKTEST FAILED!"
print("\n>>> FALSIFICATION BACKTEST PASSED CLEANLY ON ALL 5 TARGETS! <<<")
