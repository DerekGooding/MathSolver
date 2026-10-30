"""
calogero_moser_flow.py
Cycle 112: Calogero-Moser Particle Dynamics and the de Bruijn-Newman Flow.
Simulates the evolution of the zeros of H_t(z) under the heat flow:
  dz_j / dt = -2 * sum_{k != j} 1 / (z_j - z_k)
Tests the collision threshold and gap dynamics for consecutive Riemann zeros.
"""

import mpmath as mp

mp.dps = 30


def calogero_derivatives(t, z_list):
    """
    Computes dz_j / dt = -2 * sum_{k != j} 1 / (z_j - z_k).
    """
    n = len(z_list)
    derivs = []
    for j in range(n):
        s = mp.mpc(0, 0)
        for k in range(n):
            if k != j:
                s += 1 / (z_list[j] - z_list[k])
        derivs.append(-2 * s)
    return derivs


def rk4_step(z_list, dt):
    """
    4th order Runge-Kutta step for the Calogero-Moser ODE system.
    """
    n = len(z_list)
    k1 = calogero_derivatives(0, z_list)
    z_k1 = [z_list[i] + (dt / 2) * k1[i] for i in range(n)]

    k2 = calogero_derivatives(0, z_k1)
    z_k2 = [z_list[i] + (dt / 2) * k2[i] for i in range(n)]

    k3 = calogero_derivatives(0, z_k2)
    z_k3 = [z_list[i] + dt * k3[i] for i in range(n)]

    k4 = calogero_derivatives(0, z_k3)

    z_next = [z_list[i] + (dt / 6) * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) for i in range(n)]
    return z_next


def main():
    print("=" * 85)
    print("CYCLE 112: CALOGERO-MOSER HEAT FLOW FOR RIEMANN ZEROS")
    print("=" * 85)

    # First 10 positive Riemann zeros:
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

    # Include symmetric negative zeros as well:
    all_zeros = [-g for g in reversed(gammas)] + gammas
    print(f"Tracking {len(all_zeros)} zeros under forward heat flow (t increasing from 0 to 0.2)...")

    z_current = [mp.mpc(x, 0) for x in all_zeros]
    dt = mp.mpf("0.001")
    steps = 200  # t from 0 to 0.2

    # Measure initial gaps:
    initial_gaps = [float(gammas[i + 1] - gammas[i]) for i in range(len(gammas) - 1)]
    print(f"Initial gaps between consecutive positive zeros:")
    for i, g in enumerate(initial_gaps):
        print(f"  Gap {i+1}-{i+2}: {g:.6f}")

    # Forward flow:
    for step in range(steps):
        z_current = rk4_step(z_current, dt)

    t_final = dt * steps
    print(f"\nAfter forward flow to t = {float(t_final):.3f}:")
    # Positive zeros at t = 0.2:
    n_pos = len(gammas)
    z_final_pos = [z_current[i + n_pos] for i in range(n_pos)]
    final_gaps = [float(mp.re(z_final_pos[i + 1] - z_final_pos[i])) for i in range(n_pos - 1)]

    print(f"Gaps at t = {float(t_final):.3f}:")
    for i in range(len(final_gaps)):
        print(
            f"  Gap {i+1}-{i+2}: initial = {initial_gaps[i]:.6f} -> final = {final_gaps[i]:.6f} (change: {final_gaps[i] - initial_gaps[i]:+.6f})"
        )

    # Check imaginary parts (should remain 0):
    max_im = max(abs(float(mp.im(z))) for z in z_current)
    print(f"\nMax imaginary component at t = 0.2: {max_im:.2e} (strictly real)")

    # Test backward flow from t = 0.2 back to t = 0:
    print(f"\nReversing flow backward (dt = -0.001) from t = 0.2 to t = 0.0...")
    z_back = list(z_current)
    for step in range(steps):
        z_back = rk4_step(z_back, -dt)

    z_back_pos = [z_back[i + n_pos] for i in range(n_pos)]
    reconstruction_err = max(abs(float(mp.re(z_back_pos[i]) - gammas[i])) for i in range(n_pos))
    print(f"Reconstruction error at t = 0: {reconstruction_err:.6e}")

    # Now test a HYPOTHETICAL OFF-LINE PAIR:
    # What happens to a pair of off-line roots at z = 14.13 +/- 0.1 i under forward heat flow?
    print(f"\nTesting evolution of an off-line test pair z = 14.1347 +/- 0.1000 i under forward flow...")
    z_offline = list(all_zeros)
    # Replace zero #10 and #11 with complex pair:
    idx_pos = len(gammas)
    z_offline_complex = [mp.mpc(x, 0) for x in all_zeros]
    z_offline_complex[idx_pos] = mp.mpc(gammas[0], "0.1")
    z_offline_complex[idx_pos - 1] = mp.mpc(-gammas[0], "0.1")  # conjugate pair

    z_off_curr = list(z_offline_complex)
    for step in range(steps):
        z_off_curr = rk4_step(z_off_curr, dt)

    im_start = 0.1
    im_end = float(mp.im(z_off_curr[idx_pos]))
    print(f"  Off-line imaginary part: start = {im_start:.4f} -> at t=0.2: {im_end:.6f}")
    print(f"  Vertical motion: delta_im = {im_end - im_start:+.6f}")

    print("=" * 85)


if __name__ == "__main__":
    main()
