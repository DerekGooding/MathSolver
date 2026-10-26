"""
Rigorous Interval Arithmetic Verification of CA Zero-Crossing (Cycle 100 Audit)
-------------------------------------------------------------------------------
Uses mpmath.iv (rigorous interval arithmetic with outward directed rounding)
to certify that the upper bound UB(x1) on log G(n_eps) is strictly negative
for all x1 in [p_N = 29,996,208,012,611, x_certified = 1.0e18] across 5,000 boxes.
Also computes the root bracket around the zero-crossing horizon x*.
"""

import mpmath as mp

# Set both precision contexts to 60 dps
mp.mp.dps = 60
mp.iv.dps = 60

iv = mp.iv

def iv_int_m0_interval(m0_str, b1_val, b2_val):
    m0 = iv.mpf(m0_str)
    b1 = iv.mpf(b1_val)
    b2 = iv.mpf(b2_val)
    return m0 * (iv.log(b2 / b1) + iv.mpf(1) / b1 - iv.mpf(1) / b2)

# Tail integral on [e^70, inf) via Broadbent et al. (2021) Table 14 & Table 9:
C1_from_e70_iv = (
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

C_crit_iv = iv.mpf('0.04611777')
C_tail_iv = iv.mpf('2.959408e-12')
C_lin_iv  = iv.mpf('1.838')
X_70_iv   = iv.exp(iv.mpf(70))

def bound_I_psi_iv(x, X_high):
    def B_func(u):
        return C_crit_iv * u**iv.mpf('1.5') + C_tail_iv * u**iv.mpf(2) + C_lin_iv * u
    def w_func(u):
        lu = iv.log(u)
        return (iv.mpf(1) + lu) / (u**iv.mpf(2) * lu**iv.mpf(2))
    
    boundary_low = iv.mpf(2) * B_func(x) * w_func(x)
    term_crit = iv.mpf(3) * C_crit_iv / (iv.sqrt(x) * iv.log(x))
    term_tail = iv.mpf(2) * C_tail_iv * (iv.log(iv.log(X_high) / iv.log(x)) + iv.mpf(1) / iv.log(x) - iv.mpf(1) / iv.log(X_high))
    term_lin  = iv.mpf(2) * C_lin_iv / (x * iv.log(x))
    return boundary_low + term_crit + term_tail + term_lin

a1_iv = iv.mpf(1) + iv.mpf('1.93378e-8')
a2_iv = iv.mpf('1.1211')

def compute_log_G_ub_iv(x1_val):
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
    
    c_diff_x1 = a1_iv + a2_iv * x1**(-iv.mpf(1)/iv.mpf(6))
    I_diff = c_diff_x1 * (iv.mpf(2) / (sx1 * lx1))
    I_psi  = bound_I_psi_iv(x1, X_70_iv)
    R_nonlin = iv.mpf(10) / (x1 * lx1)
    
    return ca_denom_shift + ca_trunc_Pi2 + I_diff + I_psi + C1_from_e70_iv + R_nonlin

def bound_abs_U_prime(x_lo):
    # Rigorous upper bound on |U'(x)| for x >= p_N:
    return iv.mpf(2) / (x_lo**iv.mpf('1.5') * iv.log(x_lo))

def main():
    print("=== RIGOROUS INTERVAL ARITHMETIC VERIFICATION (mpmath.iv) ===")
    test_points = [
        '29996208012611',
        '1e14',
        '1e15',
        '1e16',
        '1e17',
        '5e17',
        '1e18',
        '1.05e18',
        '1.0608585e18',
    ]
    
    print("1. Pointwise Verification at Milestone Primorial Coordinates:")
    print(f"{'x1':>20s} | {'Interval Lower':>24s} | {'Interval Upper':>24s} | {'Certified < 0?':>14s}")
    print("-" * 90)
    for pt in test_points:
        res = compute_log_G_ub_iv(pt)
        lo = res.a
        hi = res.b
        passed = (hi < 0)
        print(f"{pt:>20s} | {mp.nstr(lo, 12):>24s} | {mp.nstr(hi, 12):>24s} | {str(passed):>14s}")
    print("-" * 90)

    # 2. Dense Interval Box Verification across [p_N, 10^18]
    print("\n2. Dense Box-by-Box Mean-Value Verification on [p_N, 10^18]:")
    p_N = iv.mpf('29996208012611')
    x_max = iv.mpf('1e18')
    N_boxes = 5000
    log_p = iv.log(p_N).a
    log_x = iv.log(x_max).b
    step = (log_x - log_p) / N_boxes

    all_boxes_neg = True
    min_margin = iv.mpf(100)
    for i in range(N_boxes):
        x_k = iv.exp(log_p + i * step).a
        x_next = iv.exp(log_p + (i + 1) * step).b
        m_k = iv.mpf(x_k + x_next) / iv.mpf(2)
        radius = iv.mpf(x_next - x_k) / iv.mpf(2)
        
        val_m = compute_log_G_ub_iv(m_k)
        max_deriv = bound_abs_U_prime(iv.mpf(x_k))
        
        ub_box = val_m.b + radius * max_deriv.b
        margin = -ub_box
        if ub_box >= 0:
            all_boxes_neg = False
            break
        if margin < min_margin:
            min_margin = margin

    print(f"  Boxes evaluated: {N_boxes}")
    print(f"  All boxes strictly negative: {all_boxes_neg}")
    print(f"  Minimum certified margin across [p_N, 10^18]: {float(mp.mpf(min_margin.a)):.6e}")
    assert all_boxes_neg, "Box verification failed!"

    # 3. Root enclosure
    bracket_lo = compute_log_G_ub_iv('1.06085859934140e18')
    bracket_hi = compute_log_G_ub_iv('1.06085859934155e18')
    print(f"\n3. Empirical Root Bracket around x*:")
    print(f"  At 1.06085859934140e18: upper endpoint = {mp.nstr(bracket_lo.b, 10)} (<0: {bracket_lo.b < 0})")
    print(f"  At 1.06085859934155e18: lower endpoint = {mp.nstr(bracket_hi.a, 10)} (>0: {bracket_hi.a > 0})")
    print(f"Empirical root enclosure: x* in [1.06085859934140e18, 1.06085859934155e18].")

if __name__ == "__main__":
    main()
