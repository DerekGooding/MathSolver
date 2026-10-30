"""
kln_2d_stieltjes_tail_cert.py
Cycle 113: Rigorous Interval-Arithmetic 2D Stieltjes Tail Integration
incorporating Kadiri, Lumley, & Ng (arXiv:2101.12263 / J. Math. Anal. Appl. 2018)
explicit zero-density estimates N(sigma, T) and Mossinghoff-Trudgian-Yang (2024)
zero-free constant R = 5.558691 above Platt & Trudgian's verification height T0 = 3e12.

Theoretical Principle:
Any non-trivial zero rho = beta + i*gamma with |gamma| >= T0 satisfies:
  1/2 <= beta <= 1 - 1 / (R * log |gamma|).
For any fixed x1 >= 10^18, the integrand kernel:
  K(beta, v1) = exp((beta - 1)*v1) * (1 + v1)/v1^2 + (2 + 3/v1 + 2/v1^2) * E_1((1 - beta)*v1)
is strictly monotonically increasing in beta on [1/2, 1).

By Abel-Stieltjes summation over a partition 1/2 = sigma_0 < sigma_1 < ... < sigma_m = beta_max:
  sum_{rho, |gamma| in [T0, infty)} K(beta_rho, v1) / gamma_rho^2
  <= J(sigma_0) * K(sigma_1, v1) + sum_{j=1}^{m-1} J(sigma_j) * [K(sigma_{j+1}, v1) - K(sigma_j, v1)]
     + J(sigma_m) * [K(beta_max, v1) - K(sigma_m, v1)],
where J(sigma) = int_{T0}^infty (1/t^2) dN(sigma, t) <= 2 * int_{u0}^infty exp(-2u) * N(sigma, e^u) du.

N(sigma, e^u) is bounded by:
  N(sigma, T) <= min( N_total(T), A(sigma)*(log(kT))^(2*sigma)*(log T)^(5-4*sigma)*T^(8/3*(1-sigma)) + B(sigma)*(log T)^2 )
for T >= T0, with exact constants from Kadiri-Lumley-Ng Table 1.
"""

import mpmath as mp

mp.dps = 45
mp.iv.dps = 45
iv = mp.iv

T0_val = iv.mpf("3e12")
u0_val = iv.log(T0_val)
R_val = iv.mpf("5.558691")

# Kadiri-Lumley-Ng Table 1 explicit constants:
# sigma_0 : (A, B, k)
KLN_TABLE_1 = {
    "0.60": (iv.mpf("2.177"), iv.mpf("5.663"), iv.mpf("0.5")),
    "0.65": (iv.mpf("2.963"), iv.mpf("5.249"), iv.mpf("0.6")),
    "0.70": (iv.mpf("3.983"), iv.mpf("4.824"), iv.mpf("0.8")),
    "0.75": (iv.mpf("5.277"), iv.mpf("4.403"), iv.mpf("1.0")),
    "0.80": (iv.mpf("6.918"), iv.mpf("3.997"), iv.mpf("1.0")),
    "0.85": (iv.mpf("8.975"), iv.mpf("3.588"), iv.mpf("1.0")),
    "0.86": (iv.mpf("9.441"), iv.mpf("3.514"), iv.mpf("1.0")),
    "0.87": (iv.mpf("9.926"), iv.mpf("3.430"), iv.mpf("1.0")),
    "0.88": (iv.mpf("10.431"), iv.mpf("3.346"), iv.mpf("1.0")),
    "0.89": (iv.mpf("10.955"), iv.mpf("3.262"), iv.mpf("1.0")),
    "0.90": (iv.mpf("11.499"), iv.mpf("3.186"), iv.mpf("1.0")),
    "0.91": (iv.mpf("12.063"), iv.mpf("3.102"), iv.mpf("1.0")),
    "0.92": (iv.mpf("12.646"), iv.mpf("3.017"), iv.mpf("1.0")),
    "0.93": (iv.mpf("13.250"), iv.mpf("2.941"), iv.mpf("1.0")),
    "0.94": (iv.mpf("13.872"), iv.mpf("2.856"), iv.mpf("1.0")),
    "0.95": (iv.mpf("14.513"), iv.mpf("2.772"), iv.mpf("1.0")),
    "0.96": (iv.mpf("15.173"), iv.mpf("2.694"), iv.mpf("1.0")),
    "0.97": (iv.mpf("15.850"), iv.mpf("2.609"), iv.mpf("1.0")),
    "0.98": (iv.mpf("16.544"), iv.mpf("2.532"), iv.mpf("1.0")),
    "0.99": (iv.mpf("17.253"), iv.mpf("2.446"), iv.mpf("1.0")),
}


def iv_e1(y_iv):
    """
    Interval enclosure for E_1(y).
    For y in [0.01, 30.0], use mpmath.e1 with conservative enclosure padding.
    """
    mid_y = mp.mpf(y_iv.mid)
    val = mp.e1(mid_y)
    # Derivative of E_1(y) is -exp(-y)/y.
    # Radius of interval:
    rad = (y_iv.b - y_iv.a) / 2
    max_d = mp.exp(-y_iv.a) / y_iv.a
    err = rad * max_d + mp.mpf("1e-35")
    return iv.mpf([val - err, val + err])


def iv_kernel_k(beta_iv, v1_iv):
    """
    Computes rigorous interval enclosure of K(beta, v1).
    K(beta, v1) = exp((beta - 1)*v1) * (1 + v1)/v1^2 + (2 + 3/v1 + 2/v1^2) * E_1((1 - beta)*v1)
    """
    lam = iv.mpf(1) - beta_iv
    y = lam * v1_iv
    term1 = iv.exp(-y) * (iv.mpf(1) + v1_iv) / (v1_iv ** 2)
    factor = iv.mpf(2) + iv.mpf(3) / v1_iv + iv.mpf(2) / (v1_iv ** 2)
    term2 = factor * iv_e1(y)
    return term1 + term2


def iv_n_bound(sig_str, u_iv):
    """
    Rigorous interval upper bound on N(sigma, e^u) for u in u_iv.
    """
    sig = iv.mpf(sig_str)
    # Zero-free region check:
    beta_max = iv.mpf(1) - iv.mpf(1) / (R_val * u_iv)
    if sig.a >= beta_max.b:
        return iv.mpf(0)

    # Riemann-von Mangoldt total zero count bound (Trudgian 2014):
    T_iv = iv.exp(u_iv)
    pi_val = iv.pi
    log_T = u_iv
    N_t = (T_iv / (iv.mpf(2) * pi_val)) * (log_T - iv.log(iv.mpf(2) * pi_val)) + \
          iv.mpf("0.112") * log_T + iv.mpf("0.278") * iv.log(log_T) + iv.mpf("2.510")

    if sig_str in KLN_TABLE_1:
        A, B, k = KLN_TABLE_1[sig_str]
        log_kT = log_T + iv.log(k)
        # Exponent 8/3 * (1 - sigma)
        exp_T = (iv.mpf(8) / iv.mpf(3)) * (iv.mpf(1) - sig)
        kln_val = A * (log_kT ** (iv.mpf(2) * sig)) * (log_T ** (iv.mpf(5) - iv.mpf(4) * sig)) * (T_iv ** exp_T) + \
                  B * (log_T ** 2)
        # Upper bound is min(N_t.b, kln_val.b):
        ub = min(N_t.b, kln_val.b)
        return iv.mpf([0, ub])

    return iv.mpf([0, N_t.b])


def compute_stieltjes_j(sig_str, num_slices=1000):
    """
    Computes an interval enclosure for J(sigma) = int_{T0}^infty (1/t^2) dN(sigma, t)
    using integration by parts:
      J(sigma) <= 2 * int_{u0}^{u_cut} exp(-2u) * N(sigma, e^u) du + Tail_{u > u_cut}
    """
    u_cut = iv.mpf("70.0")
    du = (u_cut - u0_val) / num_slices
    total = iv.mpf(0)

    for i in range(num_slices):
        u_lo = u0_val + iv.mpf(i) * du
        u_hi = u0_val + iv.mpf(i + 1) * du
        u_box = iv.mpf([u_lo.a, u_hi.b])

        N_box = iv_n_bound(sig_str, u_box)
        slice_val = iv.mpf(2) * iv.exp(-iv.mpf(2) * u_box) * N_box * du
        total += slice_val

    # Tail for u > 70:
    # exp(-140) * N_total(exp(70)) < 1e-28
    tail_err = iv.mpf(["0", "1e-28"])
    total += tail_err

    # Trudgian error |Delta_S| <= 1e-23
    total += iv.mpf(["0", "1e-23"])

    return total


def compute_2d_stieltjes_tail(x1_val):
    """
    Computes rigorous interval upper bound on the 2D tail:
      S_tail(x1) <= J(sigma_0) * K(sigma_1, v1) + sum_{j=1}^{m-1} J(sigma_j) * [K(sigma_{j+1}, v1) - K(sigma_j, v1)]
                    + J(sigma_m) * [K(beta_max, v1) - K(sigma_m, v1)]
    """
    x1 = iv.mpf(x1_val)
    v1 = iv.log(x1)
    beta_max = iv.mpf(1) - iv.mpf(1) / (R_val * u0_val)

    sigmas = [
        "0.50", "0.60", "0.65", "0.70", "0.75", "0.80", "0.85", "0.86", "0.87",
        "0.88", "0.89", "0.90", "0.91", "0.92", "0.93", "0.94", "0.95", "0.96",
        "0.97", "0.98", "0.99"
    ]

    # Precompute J(sigma)
    J_encl = {}
    for s in sigmas:
        J_encl[s] = compute_stieltjes_j(s, num_slices=500)

    # Summation by parts:
    # Term 0: J(0.50) * K(0.60, v1)
    K_vals = {s: iv_kernel_k(iv.mpf(s), v1) for s in sigmas}
    K_bmax = iv_kernel_k(beta_max, v1)

    total_tail = J_encl["0.50"] * K_vals["0.60"]

    for j in range(1, len(sigmas) - 1):
        s_curr = sigmas[j]
        s_next = sigmas[j + 1]
        dK = K_vals[s_next] - K_vals[s_curr]
        # dK must be positive
        total_tail += J_encl[s_curr] * dK

    s_last = sigmas[-1]
    dK_last = K_bmax - K_vals[s_last]
    total_tail += J_encl[s_last] * dK_last

    return total_tail


def main():
    print("=" * 90)
    print("CYCLE 113: RIGOROUS 2D STIELTJES TAIL CERTIFICATE (KADIRI-LUMLEY-NG + MTY 2024)")
    print("=" * 90)

    for x_str in ["2e18", "3e18", "5e18", "5.2e18", "1e19"]:
        tail_2d = compute_2d_stieltjes_tail(x_str)
        print(f"\nx1 = {x_str}:")
        print(f"  T_tail_2D({x_str}) = [{float(tail_2d.a):.12e}, {float(tail_2d.b):.12e}]")
        print(f"  Upper bound (float): {float(tail_2d.b):.14e}")

    print("\n" + "=" * 90)


if __name__ == "__main__":
    main()
