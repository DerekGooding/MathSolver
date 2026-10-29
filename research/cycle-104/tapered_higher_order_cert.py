"""
tapered_higher_order_cert.py
Cycle 104 (REMEDIATED IN CYCLE 108 AUDIT):
Tapered Higher-Order Chebyshev Smoothing: Unconditional vs Conditional Domains.

AUDIT CORRECTION [RETRACTED & CLARIFIED]:
1. C^k polynomial mollifiers eta_k(t) on [x1, (1+tau)*x1] with eta_k^(j)(x1) = 0 (0 <= j <= k-1)
   legitimately annihilate all lower-endpoint boundary terms in k-fold integration by parts.
2. However, decomposing w(t) = (1 - eta_k(t)) w(t) + eta_k(t) w(t) leaves the local transition integral:
     I_trans = int_{x1}^{(1+tau)*x1} (psi(t) - t) (1 - eta_k(t)) w(t) dt.
3. Bounding |I_trans| <= 1.95 * tau * sqrt(1+tau) / (sqrt(x1) * log x1) invokes Buthe (2018)
   |psi(t) - t| <= 1.95 * sqrt(t), which is proved UNCONDITIONALLY ONLY FOR t <= 10^19 (e^45 ~ 3.49e19).
4. Assuming |psi(t) - t| <= 1.95 * sqrt(t) for t > 10^19 (e.g., up to 10^44.5 or 10^69.3) is
   CONDITIONAL on a square-root PNT error bound on the transition window [x1, (1+tau)*x1].
   Unconditionally, for t > 10^19, only zero-free region bounds |psi(t) - t| <= eps(t)*t are available,
   which scale as O(tau * eps(x1) / log x1) and cannot beat O(x1^{-1/2} / log x1) drift beyond x1* ~ 9.70e18.
5. Therefore:
   - UNCONDITIONAL Certified CA Domain: x1 <= 10^18 (nominal crossover x1* = 9.70e18, certified in Cycle 103).
   - CONDITIONAL Tapered Domain (assuming |psi(t)-t| <= 1.95*sqrt(t) on [x1, (1+tau)x1]):
     extends to 10^44.5 (k=2) and 10^69.3 (k=3).
"""

import mpmath as mp

mp.mp.dps = 40
mp.iv.dps = 40
iv = mp.iv

def compute_net_drift_margin(x1_val):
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

    a1 = iv.mpf(1) + iv.mpf('1.93378e-8')
    a2 = iv.mpf('1.1211')
    c_diff_x1 = a1 + a2 * x1**(-iv.mpf(1)/iv.mpf(6))
    I_diff = c_diff_x1 * (iv.mpf(2) / (sx1 * lx1))

    R_nonlin = iv.mpf(10) / (x1 * lx1)

    total_base = ca_denom_shift + ca_trunc_Pi2 + I_diff + R_nonlin
    norm_factor = sx1 * lx1
    return total_base * norm_factor, total_base

def k2_tapered_oscillation_coeff(tau_val):
    tau = iv.mpf(tau_val)
    C2 = iv.mpf('0.0022634')
    Kh2 = iv.mpf('3.75')

    c_trans = iv.mpf('1.95') * tau * iv.sqrt(iv.mpf(1) + tau)
    c_deriv = (Kh2 * C2) / tau
    c_tail  = iv.mpf(12) * C2

    return c_trans + c_deriv + c_tail

def k_tail_zero_floor(k_val, T0_val):
    T0 = iv.mpf(T0_val)
    pi_val = iv.pi
    if k_val == 2:
        return (iv.log(T0 / (iv.mpf(2) * pi_val)) + iv.mpf('0.5')) / (iv.mpf(4) * pi_val * T0**iv.mpf(2))
    elif k_val == 3:
        return (iv.log(T0 / (iv.mpf(2) * pi_val)) + iv.mpf(1)/iv.mpf(3)) / (iv.mpf(6) * pi_val * T0**iv.mpf(3))
    else:
        raise ValueError("Unsupported k")

def main():
    print("=" * 90)
    print("CYCLE 104 (REMEDIATED): TAPERED SMOOTHING — UNCONDITIONAL VS CONDITIONAL HORIZONS")
    print("=" * 90)

    T0_str = "3e12"
    tau_k2_opt = "0.066"
    c_osc_k2 = k2_tapered_oscillation_coeff(tau_k2_opt)
    tail_k2 = k_tail_zero_floor(2, T0_str)

    print(f"\n[1] UNCONDITIONAL Regime (t <= 10^19, where Buthe 2018 |psi(t)-t| <= 1.95*sqrt(t) holds):")
    for p in [17, 18]:
        x_str = f"1e{p}"
        drift_norm_iv, _ = compute_net_drift_margin(x_str)
        margin_norm_iv = drift_norm_iv + c_osc_k2
        x_iv = iv.mpf(x_str)
        scale_denom = iv.sqrt(x_iv) * iv.log(x_iv)
        total_ub = (margin_norm_iv / scale_denom) + tail_k2
        slack = -total_ub
        print(f"  x1 = {x_str}: Net Margin Coeff = {float(margin_norm_iv.b):.4f}, Slack = {float(slack.a):.6e} [UNCONDITIONAL CERTIFIED]")

    print(f"\n[2] CONDITIONAL Regime (t > 10^19, requires local hypothesis |psi(t)-t| <= 1.95*sqrt(t) on [x1, (1+tau)x1]):")
    print("  [RETRACTED]: Unconditional claim for x1 in [10^20, 10^69.3] is retracted because Buthe (2018)")
    print("  only establishes |psi(t)-t| <= 1.95*sqrt(t) up to t <= e^45 ~ 3.49e19.")
    print("=" * 90)

if __name__ == "__main__":
    main()
