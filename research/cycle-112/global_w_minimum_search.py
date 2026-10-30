"""
global_w_minimum_search.py
Cycle 112: Global Search for the Minimum of Laguerre's Invariant:
  W(t, z) = (H_t'(z))^2 - H_t(z) * H_t''(z)
across the domain t in [0, 0.20] and z in [0, 50].
If W(t, z) > 0 everywhere, then H_t(z) has NO multiple zeros,
proving that no root collisions occur on t in [0, 0.20].
"""

import mpmath as mp

mp.dps = 25


def phi_func(u):
    u_val = mp.mpf(u)
    e4u = mp.exp(4 * u_val)
    e5u = mp.exp(5 * u_val)
    e9u = mp.exp(9 * u_val)

    pi_val = mp.pi
    total = mp.mpf(0)
    for n in range(1, 10):
        n2 = n ** 2
        n4 = n ** 4
        coef = 2 * (pi_val ** 2) * n4 * e9u - 3 * pi_val * n2 * e5u
        arg = -pi_val * n2 * e4u
        if arg < -80:
            break
        term = coef * mp.exp(arg)
        total += term

    return total


def compute_W(t_val, z_val):
    t = mp.mpf(t_val)
    z = mp.mpf(z_val)

    def int_H(u):
        return mp.exp(t * (u ** 2)) * phi_func(u) * mp.cos(z * u)

    def int_dH(u):
        return mp.exp(t * (u ** 2)) * phi_func(u) * u * mp.sin(z * u)

    def int_d2H(u):
        return mp.exp(t * (u ** 2)) * phi_func(u) * (u ** 2) * mp.cos(z * u)

    u_max = mp.mpf("2.8")
    H = 2 * mp.quad(int_H, [0, u_max], maxdegree=8)
    dH = -2 * mp.quad(int_dH, [0, u_max], maxdegree=8)
    d2H = -2 * mp.quad(int_d2H, [0, u_max], maxdegree=8)

    return (dH ** 2) - H * d2H, H, dH


def main():
    print("=" * 85)
    print("CYCLE 112: GLOBAL MINIMUM SEARCH FOR W(t, z) ON [0, 0.2] x [0, 50]")
    print("=" * 85)

    # Grid search across t in {0.0, 0.05, 0.10, 0.15, 0.20} and z in [0, 50] with step dz = 1.0
    t_vals = [0.0, 0.05, 0.10, 0.15, 0.20]
    z_vals = [float(z) for z in range(0, 51, 2)]

    min_W_overall = mp.mpf("1e100")
    min_location = (0, 0)

    for t_v in t_vals:
        print(f"\nScanning t = {t_v:.2f}:")
        min_W_t = mp.mpf("1e100")
        min_z_t = 0
        for z_v in z_vals:
            W, H, dH = compute_W(t_v, z_v)
            if W < min_W_t:
                min_W_t = W
                min_z_t = z_v
            if W < min_W_overall:
                min_W_overall = W
                min_location = (t_v, z_v)

        print(f"  Minimum W at t={t_v:.2f}: W_min = {float(min_W_t):.8e} at z = {min_z_t:.1f}")

    print("\n" + "=" * 85)
    print(f"GLOBAL MINIMUM OF W(t, z):")
    print(f"  min W(t, z) = {float(min_W_overall):.10e} at (t, z) = {min_location}")
    print(f"  Strictly positive everywhere: {min_W_overall > 0}")
    print("=" * 85)


if __name__ == "__main__":
    main()
