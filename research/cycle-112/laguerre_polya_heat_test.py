"""
laguerre_polya_heat_test.py
Cycle 112: Numerical Evaluation of Laguerre's Invariant for the Deformed Xi Function:
  W(t, z) = (H_t'(z))^2 - H_t(z) * H_t''(z)
where H_t(z) = int_{-inf}^inf exp(t * u^2) * Phi(u) * cos(z * u) du.
"""

import mpmath as mp

mp.dps = 30


def phi_func(u):
    """
    Fourier transform of the Riemann Xi function:
      Phi(u) = sum_{n=1}^N (2*pi^2*n^4*exp(9u) - 3*pi*n^2*exp(5u)) * exp(-pi*n^2*exp(4u))
    """
    u_val = mp.mpf(u)
    e4u = mp.exp(4 * u_val)
    e5u = mp.exp(5 * u_val)
    e9u = mp.exp(9 * u_val)

    pi_val = mp.pi
    total = mp.mpf(0)
    for n in range(1, 15):
        n2 = n ** 2
        n4 = n ** 4
        coef = 2 * (pi_val ** 2) * n4 * e9u - 3 * pi_val * n2 * e5u
        arg = -pi_val * n2 * e4u
        if arg < -100:
            break
        term = coef * mp.exp(arg)
        total += term

    return total


def compute_H_t_and_derivatives(t_val, z_val):
    """
    Computes H_t(z), H_t'(z), and H_t''(z) via numerical integration:
      H_t(z) = 2 * int_0^infty exp(t*u^2) * Phi(u) * cos(z*u) du
      H_t'(z) = -2 * int_0^infty exp(t*u^2) * Phi(u) * u * sin(z*u) du
      H_t''(z) = -2 * int_0^infty exp(t*u^2) * Phi(u) * u^2 * cos(z*u) du
    """
    t = mp.mpf(t_val)
    z = mp.mpf(z_val)

    def int_H(u):
        if u == 0:
            return 0
        return mp.exp(t * (u ** 2)) * phi_func(u) * mp.cos(z * u)

    def int_dH(u):
        if u == 0:
            return 0
        return mp.exp(t * (u ** 2)) * phi_func(u) * u * mp.sin(z * u)

    def int_d2H(u):
        if u == 0:
            return 0
        return mp.exp(t * (u ** 2)) * phi_func(u) * (u ** 2) * mp.cos(z * u)

    # Cutoff at u = 3.5 since exp(-pi*exp(4*3.5)) ~ exp(-1e6) = 0
    u_max = mp.mpf("3.0")
    val_H = 2 * mp.quad(int_H, [0, u_max], maxdegree=10)
    val_dH = -2 * mp.quad(int_dH, [0, u_max], maxdegree=10)
    val_d2H = -2 * mp.quad(int_d2H, [0, u_max], maxdegree=10)

    return val_H, val_dH, val_d2H


def main():
    print("=" * 85)
    print("CYCLE 112: LAGUERRE-POLYA INVARIANT W(t, z) FOR H_t(z)")
    print("=" * 85)

    # Test at z = 0, z = 7.0 (midway to gamma_1), and z = 14.134725 (gamma_1):
    z_tests = [
        ("0.0", "origin"),
        ("7.0", "inter-zero mid"),
        ("14.134725", "gamma_1 zero"),
        ("17.5", "inter-zero mid"),
        ("21.022040", "gamma_2 zero"),
    ]

    for t_test in ["0.0", "0.05", "0.10", "0.20"]:
        print(f"\nEvaluating at heat parameter t = {t_test}:")
        print(f"{'z':>10} | {'Type':>15} | {'H_t(z)':>16} | {'H_t\'(z)':>16} | {'W(t, z)':>16}")
        print("-" * 85)
        for z_str, desc in z_tests:
            H, dH, d2H = compute_H_t_and_derivatives(t_test, z_str)
            W = (dH ** 2) - H * d2H
            print(
                f"{z_str:>10} | {desc:>15} | {float(H):16.8e} | {float(dH):16.8e} | {float(W):16.8e}"
            )

    print("\n" + "=" * 85)


if __name__ == "__main__":
    main()
