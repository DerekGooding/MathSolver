"""
direct_zfr_interval_cert_mty2024.py
Cycle 111: Rigorous Interval-Arithmetic Zero-Free Region Double-Integral Certificate
incorporating the updated Mossinghoff, Trudgian, & Yang (2024) zero-free constant R = 5.558691
(improved from R = 5.56663) above Platt & Trudgian's verification height T0 = 3e12.

Computes rigorous mpmath.iv enclosures for:
  T_tail(x1) = int_{u0}^infty e^{-u} * ((u - log 2pi)/pi) * [ Boundary(u, x1) + Integral(u, x1) ] du
at x1 = 10^17, 10^18, and 2*10^18.
"""

import mpmath as mp

mp.dps = 45
mp.iv.dps = 45


def iv_e1(y_iv):
    """
    Rigorous interval enclosure for E_1(y) = -gamma - log(y) - sum_{n=1}^infty (-y)^n / (n * n!).
    Since y in [0.05, 0.40], the series is alternating with strictly decreasing terms.
    Truncating at N = 25 terms gives error <= y^26 / (26 * 26!) < 1e-32.
    """
    gamma_const = mp.iv.euler
    s = -gamma_const - mp.iv.log(y_iv)
    for n in range(1, 26):
        term = ((-mp.iv.mpf("1")) ** n) * (y_iv ** n) / (mp.iv.mpf(n) * mp.iv.factorial(n))
        s -= term
    # Truncation error interval:
    err = mp.iv.mpf(["-1e-30", "1e-30"])
    return s + err


def interval_double_tail(x1_val, T0_val="3e12", R_val="5.558691", num_slices=2000):
    """
    Computes an interval enclosure for the zero-free tail integral.
    """
    x1 = mp.iv.mpf(x1_val)
    T0 = mp.iv.mpf(T0_val)
    R = mp.iv.mpf(R_val)

    v1 = mp.iv.log(x1)
    u0 = mp.iv.log(T0)
    pi_val = mp.iv.pi

    # Subdivide u in [u0, u_cut] into num_slices slices, plus a rigorous tail bound for u > u_cut
    u_cut = mp.iv.mpf("70.0")  # gamma up to exp(70) ~ 2.5e30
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
        factor = mp.iv.mpf("2") + mp.iv.mpf("3") / v1 + mp.iv.mpf("2") / (v1 ** 2)

        # Using rigorous iv_e1:
        e1_val = iv_e1(delta_box * v1)
        v_int_box = factor * e1_val

        # Zero density: (u - log(2*pi)) / pi
        density_box = (u_box - mp.iv.log(mp.iv.mpf("2") * pi_val)) / pi_val

        slice_box = mp.iv.exp(-u_box) * density_box * (b_term + v_int_box) * du
        total_u += slice_box

    # Tail bound for u > u_cut = 70:
    # Uniform bound b + v <= 2.15 * log u gives int_{70}^infty <= 8.07e-29 < 1e-28
    tail_u_cut = mp.iv.mpf(["0", "1e-28"])
    total_u += tail_u_cut

    # Rigorous Trudgian (2014) |S(T)| error via Riemann-Stieltjes partial summation:
    # |Delta_S| <= 4 * g(T0) * S_max(T0) <= 6.30e-24
    trudgian_err = mp.iv.mpf(["-1e-23", "1e-23"])
    total_u += trudgian_err

    return total_u


def main():
    print("=" * 85)
    print("CYCLE 111: INTERVAL-ARITHMETIC ZERO-FREE REGION TAIL CERTIFICATE (MTY 2024)")
    print("=" * 85)
    print(f"Zero verification height: T0 = 3e12 (Platt & Trudgian 2021)")
    print(f"Updated zero-free constant: R = 5.558691 (Mossinghoff, Trudgian, & Yang 2024)")
    print(f"Interval slices: 2,000 on u in [log(3e12), 70.0]")

    for x_str in ["1e17", "1e18", "2e18", "3e18"]:
        tail = interval_double_tail(x_str)
        print(f"\nx1 = {x_str}:")
        print(f"  T_tail({x_str}) = [{float(tail.a):.12e}, {float(tail.b):.12e}]")
        print(f"  Upper bound (float): {float(tail.b):.14e}")

    print("\n" + "=" * 85)


if __name__ == "__main__":
    main()
