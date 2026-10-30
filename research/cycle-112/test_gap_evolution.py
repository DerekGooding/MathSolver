"""
test_gap_evolution.py
Cycle 112: Testing the Exact Gap Formula g(t)^2 = g(0)^2 + 8*t vs Full Calogero-Moser Flow.
"""

import mpmath as mp

mp.dps = 35


def calogero_derivatives_corrected(z_list):
    """
    Corrected Calogero-Moser equations:
      dz_j / dt = +2 * sum_{k != j} 1 / (z_j - z_k).
    """
    n = len(z_list)
    derivs = []
    for j in range(n):
        s = mp.mpc(0, 0)
        for k in range(n):
            if k != j:
                s += 1 / (z_list[j] - z_list[k])
        derivs.append(2 * s)
    return derivs


def rk4_step(z_list, dt):
    n = len(z_list)
    k1 = calogero_derivatives_corrected(z_list)
    z_k1 = [z_list[i] + (dt / 2) * k1[i] for i in range(n)]

    k2 = calogero_derivatives_corrected(z_k1)
    z_k2 = [z_list[i] + (dt / 2) * k2[i] for i in range(n)]

    k3 = calogero_derivatives_corrected(z_k2)
    z_k3 = [z_list[i] + dt * k3[i] for i in range(n)]

    k4 = calogero_derivatives_corrected(z_k3)

    return [z_list[i] + (dt / 6) * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) for i in range(n)]


def main():
    gammas = [
        mp.mpf("14.13472514173469379"),
        mp.mpf("21.02203963877155499"),
        mp.mpf("25.01085758014568876"),
        mp.mpf("30.42487612585951321"),
        mp.mpf("32.93506158773918969"),
        mp.mpf("37.58617815882567725"),
        mp.mpf("40.91871901214749519"),
        mp.mpf("43.32707328091499952"),
        mp.mpf("48.00515088116715973"),
        mp.mpf("49.77383247767230218"),
    ]

    all_zeros = [-g for g in reversed(gammas)] + gammas
    n_pos = len(gammas)

    dt = mp.mpf("0.001")
    steps = 200  # t from 0 to 0.2
    z_curr = [mp.mpc(x, 0) for x in all_zeros]

    for step in range(steps):
        z_curr = rk4_step(z_curr, dt)

    t_final = dt * steps
    print(f"Comparison of Gap Evolution from t = 0 to t = {float(t_final):.2f}:")
    print(f"{'Pair':>6} | {'g(0)':>10} | {'g(0.2) actual':>14} | {'sqrt(g(0)^2 + 1.6)':>20} | {'Tidal diff':>12}")
    print("-" * 75)

    for i in range(n_pos - 1):
        g0 = gammas[i + 1] - gammas[i]
        g_act = mp.re(z_curr[i + 1 + n_pos] - z_curr[i + n_pos])
        g_isolated = mp.sqrt(g0 ** 2 + 8 * t_final)
        diff = g_act - g_isolated
        print(f"  {i+1}-{i+2}  | {float(g0):10.6f} | {float(g_act):14.6f} | {float(g_isolated):20.6f} | {float(diff):+12.6f}")


if __name__ == "__main__":
    main()
