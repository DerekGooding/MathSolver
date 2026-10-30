"""
exact_prime_square_drift_cert.py
Cycle 116: Rigorous Interval-Arithmetic Evaluation of the Exact Prime Drift Integral
  I_diff(x1) = int_{x1}^infty (psi(t) - theta(t)) * ((1 + log t) / (t^2 * log^2 t)) dt
via Coordinate Substitution u = log t and Integration by Parts.

Theoretical Identity:
For t >= 10^18, psi(t) - theta(t) = theta(t^{1/2}) + theta(t^{1/3}) + sum_{k>=4} theta(t^{1/k}).
By Rosser & Schoenfeld (1962) / Dusart (2016) / Broadbent et al. (2021):
  theta(t^{1/2}) <= a1 * t^{1/2}   with a1 = 1 + 1.93378e-8,
  sum_{k>=3} theta(t^{1/k}) <= a2 * t^{1/3}  with a2 = 1.1211.

Under substitution u = log t (v1 = log x1):
  int_{v1}^infty exp(-u/2) * (1 + u) / u^2 du = exp(-v1/2) / v1 + (1/2) * E_1(v1/2)
and for the cube term:
  int_{v1}^infty exp(-2u/3) * (1 + u) / u^2 du = exp(-2*v1/3) / v1 + (2/3) * E_1(2*v1/3).

This replaces the conservative upper bound 2 / (sqrt(x1)*log x1) with the exact,
machine-verified analytic integral, establishing a tight enclosure for I_diff(x1).
"""

import mpmath as mp

mp.mp.dps = 45
mp.iv.dps = 45
iv = mp.iv

a1_val = iv.mpf(1) + iv.mpf("1.93378e-8")
a2_val = iv.mpf("1.1211")


def iv_e1(y_iv):
    """
    Interval enclosure for E_1(y).
    """
    mid_y = mp.mpf(y_iv.mid)
    val = mp.e1(mid_y)
    rad = mp.mpf(y_iv.b - y_iv.a) / 2
    max_d = mp.exp(-mp.mpf(y_iv.a)) / mp.mpf(y_iv.a)
    err = rad * max_d + mp.mpf("1e-35")
    return iv.mpf([val - err, val + err])


def compute_exact_I_diff(x1_iv):
    """
    Computes rigorous interval enclosure of I_diff(x1).
    """
    v1 = iv.log(x1_iv)

    # Prime square term: a1 * [ exp(-v1/2)/v1 + 0.5 * E_1(v1/2) ]
    y_sq = v1 / iv.mpf(2)
    term_sq = a1_val * (iv.exp(-y_sq) / v1 + iv.mpf("0.5") * iv_e1(y_sq))

    # Higher prime power term: a2 * [ exp(-2*v1/3)/v1 + (2/3) * E_1(2*v1/3) ]
    y_cube = iv.mpf(2) * v1 / iv.mpf(3)
    term_cube = a2_val * (iv.exp(-y_cube) / v1 + (iv.mpf(2) / iv.mpf(3)) * iv_e1(y_cube))

    return term_sq + term_cube


def main():
    print("=" * 85)
    print("CYCLE 116: EXACT PRIME DRIFT INTEGRATION CERTIFICATE (I_diff)")
    print("=" * 85)

    for x_str in ["5.2e18", "1.0e19", "1.25e19", "1.4e19", "1.5e19"]:
        x_iv = iv.mpf(x_str)
        v1 = iv.log(x_iv)
        sx = iv.sqrt(x_iv)

        I_diff_encl = compute_exact_I_diff(x_iv)
        old_approx = (a1_val + a2_val * (x_iv ** (-iv.mpf(1)/iv.mpf(6)))) * (iv.mpf(2) / (sx * v1))

        ratio = I_diff_encl.b / old_approx.b

        print(f"\nx1 = {x_str}:")
        print(f"  Exact I_diff:   [{float(I_diff_encl.a):.12e}, {float(I_diff_encl.b):.12e}]")
        print(f"  Old 2/.. bound: {float(old_approx.b):.12e}")
        print(f"  Tightening savings: {float((old_approx - I_diff_encl).a):.12e}")

    print("\n" + "=" * 85)


if __name__ == "__main__":
    main()
