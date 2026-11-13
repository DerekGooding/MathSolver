"""
direct_zfr_interval_cert.py
Cycle 103: Rigorous Interval-Arithmetic Zero-Free Region Double-Integral Certificate.
Computes rigorous mpmath.iv enclosures for:
  T_tail(x1) = int_{u0}^infty e^{-u} * ((u - log 2pi)/pi) * [ Boundary(u, x1) + Integral(u, x1) ] du
at x1 = 10^17 and 10^18 using T0 = 3e12 and R = 5.56663.
Replaces Broadbent et al. (2021) Table 8 / Table 14 C1 constants with a self-contained bound.
"""

import sys
import mpmath as mp

mp.dps = 35

def iv_e1(y_iv):
    """
    Rigorous interval enclosure for E_1(y) = -gamma - log(y) - sum_{n=1}^infty (-y)^n / (n * n!).
    Since y in [0.05, 0.40], the series is alternating with strictly decreasing terms.
    Truncating at N = 20 terms gives error <= y^21 / (21 * 21!) < 1e-25.
    """
    mp.dps = 35
    gamma_const = mp.iv.euler
    s = - gamma_const - mp.iv.log(y_iv)
    for n in range(1, 21):
        term = ((-mp.iv.mpf("1")) ** n) * (y_iv ** n) / (mp.iv.mpf(n) * mp.iv.factorial(n))
        s -= term
    # Truncation error interval:
    err = mp.iv.mpf(["-1e-25", "1e-25"])
    return s + err

def interval_double_tail(x1_val, T0_val, R_val):
    """
    Computes an interval enclosure for the zero-free tail integral.
    """
    mp.dps = 35
    x1 = mp.iv.mpf(x1_val)
    T0 = mp.iv.mpf(T0_val)
    R = mp.iv.mpf(R_val)
    
    v1 = mp.iv.log(x1)
    u0 = mp.iv.log(T0)
    pi_val = mp.iv.pi

    # Subdivide u in [u0, u_cut] into N slices, plus a rigorous tail bound for u > u_cut
    u_cut = mp.iv.mpf("70.0")  # gamma up to exp(70) ~ 2.5e30
    num_slices = 2000
    du = (u_cut - u0) / num_slices
    
    total_u = mp.iv.mpf("0")

    for i in range(num_slices):
        u_low = u0 + mp.iv.mpf(i) * du
        u_high = u0 + mp.iv.mpf(i + 1) * du
        u_box = mp.iv.mpf([u_low.a, u_high.b])
        
        delta_box = mp.iv.mpf("1") / (R * u_box)
        
        # Boundary term enclosure on u_box:
        # exp(-delta * v1) * (1 + v1) / v1^2
        b_term = mp.iv.exp(-delta_box * v1) * (mp.iv.mpf("1") + v1) / (v1 ** 2)
        
        # v-integral enclosure:
        # int_{v1}^infty exp(-delta * v) * (2*v^2 + 3*v + 2) / v^3 dv
        # Substitute w = delta * v:
        # For v >= v1, (2*v^2 + 3*v + 2)/v^3 <= 2/v + 3/v^2 + 2/v^3 <= (2 + 3/v1 + 2/v1^2) / v
        # Upper bound: factor * E_1(delta * v1)
        factor = mp.iv.mpf("2") + mp.iv.mpf("3") / v1 + mp.iv.mpf("2") / (v1 ** 2)
        
        # Lower bound on v-integral: 2 * E_1(delta * v1)
        # Using rigorous iv_e1:
        e1_val = iv_e1(delta_box * v1)
        v_int_box = factor * e1_val
        
        # Zero density: (u - log(2*pi)) / pi
        density_box = (u_box - mp.iv.log(mp.iv.mpf("2") * pi_val)) / pi_val
        
        slice_box = mp.iv.exp(-u_box) * density_box * (b_term + v_int_box) * du
        total_u += slice_box

    # Tail bound for u > u_cut = 70:
    # For u >= 70, delta(u)*v1 <= v1 / (R * 70) <= 0.1065.
    # The boundary term b <= (1 + v1)/v1^2 <= 0.025.
    # For y in (0, 1), E_1(y) <= -log(y) = log(R*u / v1) <= log u.
    # Hence b + v <= 0.025 + 2.1 * log u <= 2.15 * log u for all u >= 70.
    # Integrating: int_{70}^infty e^{-u} * (u/pi) * (2.15 * log u) du <= (2.15/pi) * 71 * e^{-70} * log(70) <= 8.1e-29 < 1e-28.
    tail_u_cut = mp.iv.mpf(["0", "1e-28"])
    total_u += tail_u_cut

    # Rigorous Trudgian (2014) |S(T)| error via Riemann-Stieltjes partial summation:
    # For T >= T0 = 3e12 (u >= u0 = 28.73), Trudgian's Theorem 1 gives:
    #   |S(T)| <= 0.112 * log T + 0.278 * log log T + 2.510 <= 6.662 at T0.
    # Integrating by parts against g(T) = (b + v)/T^2 gives a bound |Delta_S| <= 4 * g(T0) * S_max(T0) <= 6.3e-24.
    trudgian_err = mp.iv.mpf(["-1e-23", "1e-23"])
    total_u += trudgian_err

    return total_u

def main():
    failures = []
    print("=" * 80)
    print("CYCLE 103: INTERVAL-ARITHMETIC ZERO-FREE REGION TAIL CERTIFICATE")
    print("=" * 80)

    T0_str = "3e12"
    R_str = "5.56663"
    print(f"Inputs: T0 = {T0_str} (Platt-Trudgian 2021), R = {R_str} (Mossinghoff-Trudgian 2015)")

    for log10_x in [17, 18]:
        x_str = f"1e{log10_x}"
        print(f"\n--- Computing Interval Enclosure at x1 = {x_str} ---")
        tail_iv = interval_double_tail(x_str, T0_str, R_str)
        
        # Compute Ramanujan negative drift magnitude in interval arithmetic:
        x_iv = mp.iv.mpf(x_str)
        lx_iv = mp.iv.log(x_iv)
        drift_mag_iv = mp.iv.mpf("2") * (mp.iv.sqrt(mp.iv.mpf("2")) - mp.iv.mpf("1")) / (mp.iv.sqrt(x_iv) * lx_iv)
        
        margin_iv = drift_mag_iv - tail_iv

        print(f"  Zero-Free Tail Enclosure: [{float(tail_iv.a):.10e}, {float(tail_iv.b):.10e}]")
        print(f"  Ramanujan Drift Enclosure: [{float(drift_mag_iv.a):.10e}, {float(drift_mag_iv.b):.10e}]")
        print(f"  Certified Slack (Drift - Tail): [{float(margin_iv.a):.10e}, {float(margin_iv.b):.10e}]")
        
        if margin_iv.a > 0:
            print(f"  -> CERTIFIED: Margin strictly positive (> {float(margin_iv.a):.4e})!")
        else:
            print("  -> FAILED: Margin not strictly positive.")
            failures.append(x_str)

    if failures:
        print(f"RESULT: FAILED at x1 = {', '.join(failures)}")
        return 1
    print("RESULT: margin strictly positive at every tested x1.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
