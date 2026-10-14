"""
Cycle 98, Step 1a: Coulomb-gas ODE for the de Bruijn-Newman flow, in STANDARD units.

Convention (Rodgers-Tao): H_t(z) = int_0^inf e^{t u^2} Phi(u) cos(z u) du, zeros of H_0 at z = 2*gamma.
Flow: dz_j/dt = 2 * sum_{k != j} 1/(z_j - z_k), sum over ALL zeros including mirrors -z_k
(the self-mirror term 2/(z_j - (-z_j)) = 1/z_j is included).

Active zeros move; tail zeros (index >= N_active) are held static at their t=0 positions.
Output: positions of z_34, z_35 at matched t values, and t_c from a near-collision fit.
"""
import json
import sys
import numpy as np
from scipy.integrate import solve_ivp

gam = np.array([float(g) for g in json.load(open("research/cycle-91/zeros_5000.json"))])
Z0 = 2 * gam
I1, I2 = 33, 34  # gamma_34, gamma_35 (0-indexed)

T_MATCH = [0.0, -0.05, -0.20, -0.30, -0.35, -0.36, -0.37, -0.375, -0.38]


def run(n_active, n_tail, far_tail=False):
    rng = np.random.default_rng(0)
    za0 = Z0[:n_active].astype(complex) + 1e-9j * rng.choice([-1, 1], n_active)
    tail = Z0[n_active:n_tail]
    # Cutoff W: halfway between the last included zero and the next (approx. by mean spacing)
    W = Z0[n_tail - 1] + 0.5 * (Z0[n_tail - 1] - Z0[n_tail - 2])
    far_coef = (np.log(W / (4 * np.pi)) + 1) / (np.pi * W) if far_tail else 0.0

    def F(t, z):
        diff = z[:, None] - z[None, :]
        np.fill_diagonal(diff, np.inf)
        summ = z[:, None] + z[None, :]  # includes self-mirror on diagonal: 2/(2z_j) = 1/z_j
        f = 2 * np.sum(1.0 / diff, axis=1) + 2 * np.sum(1.0 / summ, axis=1)
        if tail.size:
            f += np.sum(4 * z[:, None] / (z[:, None] ** 2 - tail[None, :] ** 2), axis=1)
        f -= far_coef * z
        return f

    def gap_event(t, z):
        return abs(z[I2] - z[I1]) - 0.02
    gap_event.terminal = True

    sol = solve_ivp(F, (0, -0.60), za0, method="DOP853", rtol=1e-11, atol=1e-11,
                    events=gap_event, dense_output=True)
    t_end = sol.t[-1]
    zend = sol.y[:, -1]
    split = [k + 1 for k in range(n_active) if abs(zend[k].imag) > 1e-3]
    print(f"  solver status={sol.status}, zeros gone complex by t_end (gamma index): {split}")

    out = {}
    for t in T_MATCH:
        if t >= t_end:
            z = sol.sol(t)
            out[t] = (z[I1].real, z[I2].real)

    # Near-collision fit: d^2 vs t, quadratic, using points with d < 0.3
    ts = np.linspace(0, t_end, 20001)
    zs = sol.sol(ts)
    d2 = (zs[I2].real - zs[I1].real) ** 2
    m = np.sqrt(d2) < 0.3
    if m.sum() < 5:
        return out, float("nan"), float("nan"), t_end
    p = np.polyfit(ts[m], d2[m], 2)
    roots = np.roots(p)
    roots = roots[np.isreal(roots)].real
    tc = roots[np.argmin(np.abs(roots - t_end))]
    # Also the biased linear fit on early points (the old method), for comparison
    me = ts >= -0.16
    pl = np.polyfit(ts[me], d2[me], 1)
    tc_lin = -pl[1] / pl[0]
    return out, tc, tc_lin, t_end


if __name__ == "__main__":
    configs = [(200, 5000, True), (200, 1000, True)]
    for na, nt, ft in configs:
        out, tc, tc_lin, t_end = run(na, nt, ft)
        print(f"=== N_active={na}, N_tail={nt}, far_tail={ft} (event stop t={t_end:.5f}) ===")
        for t, (a, b) in out.items():
            print(f"  t={t:+.3f}: z34={a:.6f} z35={b:.6f} gap={b-a:.6f}")
        print(f"  t_c (near-collision quadratic fit) = {tc:.5f}")
        print(f"  t_c (old early linear fit, t>=-0.16) = {tc_lin:.5f}")
        sys.stdout.flush()
