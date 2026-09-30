"""
Cycle 70: Off-Line Zero Phase Mismatch Demonstration

This script demonstrates the precise mechanism by which an off-line zero
violates Weil positivity for positive-type test functions.

Under RH, the Weil form evaluates to:
    W(g) = sum_rho g_hat(gamma_rho)
where gamma_rho = Im(rho) are real, so g_hat(gamma_rho) = |h_hat(gamma_rho)|^2 >= 0
when g = h * h~ is of positive type.

With an off-line zero at rho = beta + i*gamma (beta != 1/2), the spectral
point is complex: gamma_rho = gamma - i*(beta - 1/2). Then:
    g_hat(gamma_rho) = h_hat(gamma_rho) * conj(h_hat(conj(gamma_rho)))
which is NOT |h_hat|^2 and can have negative real part.

The paired contribution (rho and 1-bar(rho)) is:
    2 * Re(g_hat(gamma_rho))
which can be negative for suitable h.
"""

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def h_hat(xi, sigma=1.0, omega=0.0):
    """Fourier transform of a Gaussian test function h(t) = exp(-t^2/(2*sigma^2)) * exp(i*omega*t)"""
    # h_hat(xi) = sigma*sqrt(2*pi) * exp(-sigma^2*(xi-omega)^2/2)
    return sigma * np.sqrt(2*np.pi) * np.exp(-sigma**2 * (xi - omega)**2 / 2)

def g_hat_at_complex_point(gamma_rho, sigma=1.0, omega=0.0):
    """
    For g = h * h~, compute g_hat at a complex spectral point.
    g_hat(xi) = h_hat(xi) * conj(h_hat(conj(xi)))
    """
    val1 = h_hat(gamma_rho, sigma, omega)
    val2 = h_hat(np.conj(gamma_rho), sigma, omega)
    return val1 * np.conj(val2)

def paired_contribution(alpha, beta_displacement, sigma=1.0, omega=0.0):
    """
    Contribution of a conjugate zero pair at rho = 1/2 + beta_displacement + i*alpha
    and 1-bar(rho) = 1/2 + beta_displacement - i*alpha.
    
    The paired spectral points are gamma = alpha - i*beta_displacement
    and conj(gamma) = alpha + i*beta_displacement.
    
    Combined contribution = 2 * Re(g_hat(gamma)).
    """
    gamma = complex(alpha, -beta_displacement)
    contrib = g_hat_at_complex_point(gamma, sigma, omega)
    return 2 * contrib.real

def on_line_contribution(gamma_real, sigma=1.0, omega=0.0):
    """Contribution of an on-line zero pair: always |h_hat(gamma)|^2 >= 0."""
    val = h_hat(gamma_real, sigma, omega)
    return 2 * np.abs(val)**2

def main():
    print("=" * 70)
    print("CYCLE 70: OFF-LINE ZERO PHASE MISMATCH MECHANISM")
    print("=" * 70)
    
    # Demonstration 1: On-line zeros always contribute non-negatively
    print("\n1. ON-LINE ZEROS (beta = 1/2, displacement = 0)")
    print("-" * 50)
    print(f"{'gamma':<10} | {'Contribution':>15} | {'Sign':>6}")
    print("-" * 50)
    for gamma in [14.134, 21.022, 25.011, 30.425, 32.935]:
        c = on_line_contribution(gamma, sigma=0.1, omega=15.0)
        print(f"{gamma:<10.3f} | {c:>15.6f} | {'>= 0' if c >= 0 else '< 0':>6}")
    
    # Demonstration 2: Off-line zeros can contribute negatively
    print("\n2. HYPOTHETICAL OFF-LINE ZERO (gamma=14.134, varying displacement)")
    print("-" * 60)
    print(f"{'beta-1/2':<10} | {'Re(contribution)':>18} | {'|contribution|':>15} | {'Sign':>6}")
    print("-" * 60)
    
    alpha = 14.134  # Use first zero ordinate
    for delta in [0.0, 0.01, 0.05, 0.1, 0.2, 0.5, 1.0, 2.0]:
        # Choose omega to maximize phase mismatch
        omega = alpha + 1.0 / (0.1**2)  # Shift to create large phase gradient
        c = paired_contribution(alpha, delta, sigma=0.1, omega=omega)
        sign = '>= 0' if c >= -1e-15 else '< 0'
        print(f"{delta:<10.3f} | {c:>18.6f} | {abs(c):>15.6f} | {sign:>6}")
    
    # Demonstration 3: Find a test function that makes the contribution most negative
    print("\n3. ADVERSARIAL TEST FUNCTION SEARCH")
    print("   For off-line zero at gamma=14.134, delta=0.5")
    print("-" * 60)
    
    alpha = 14.134
    delta = 0.5
    
    best_negative = 0.0
    best_omega = 0.0
    best_sigma = 0.0
    
    for sigma in [0.05, 0.1, 0.2, 0.5, 1.0]:
        for omega in np.linspace(0, 30, 200):
            c = paired_contribution(alpha, delta, sigma, omega)
            if c < best_negative:
                best_negative = c
                best_omega = omega
                best_sigma = sigma
    
    print(f"Most negative contribution: {best_negative:.6f}")
    print(f"  at sigma={best_sigma:.3f}, omega={best_omega:.3f}")
    print(f"  On-line value at same params: {on_line_contribution(alpha, best_sigma, best_omega):.6f}")
    
    # Demonstration 4: Phase mismatch quantification
    print("\n4. PHASE MISMATCH MECHANISM")
    print("-" * 60)
    
    sigma = best_sigma
    omega = best_omega
    gamma_complex = complex(alpha, -delta)
    gamma_conj = complex(alpha, delta)
    
    h1 = h_hat(gamma_complex, sigma, omega)
    h2 = h_hat(gamma_conj, sigma, omega)
    
    phase1 = np.angle(h1)
    phase2 = np.angle(h2)
    phase_diff = phase1 - phase2
    
    print(f"h_hat(gamma):      {h1:.6f}  (phase = {np.degrees(phase1):.1f} deg)")
    print(f"h_hat(conj(gamma)):{h2:.6f}  (phase = {np.degrees(phase2):.1f} deg)")
    print(f"Phase difference:  {np.degrees(phase_diff):.1f} deg")
    print(f"cos(phase_diff):   {np.cos(phase_diff):.6f}")
    print(f"Product Re part:   {(h1 * np.conj(h2)).real:.6f}")
    
    if abs(phase_diff) > np.pi/2:
        print(">>> Phase difference > 90 deg: contribution is NEGATIVE")
    else:
        print(">>> Phase difference < 90 deg: contribution is positive")
    
    # Demonstration 5: Critical displacement threshold
    print("\n5. CRITICAL DISPLACEMENT FOR NEGATIVITY")
    print("   Scanning delta for fixed adversarial test function")
    print("-" * 50)
    
    first_negative = None
    for delta_test in np.linspace(0.001, 2.0, 2000):
        c = paired_contribution(alpha, delta_test, best_sigma, best_omega)
        if c < 0 and first_negative is None:
            first_negative = delta_test
            print(f"First negative at delta = {delta_test:.4f}")
            print(f"  Contribution = {c:.8f}")
            break
    
    if first_negative is None:
        print("No negative contribution found in range (try different test function)")

    # Save plot
    deltas = np.linspace(0.001, 2.0, 500)
    contribs = [paired_contribution(alpha, d, best_sigma, best_omega) for d in deltas]
    on_line_val = on_line_contribution(alpha, best_sigma, best_omega)
    
    fig, ax = plt.subplots(1, 1, figsize=(10, 6))
    ax.plot(deltas, contribs, 'b-', linewidth=2, label='Off-line zero contribution')
    ax.axhline(y=0, color='r', linestyle='--', linewidth=1, label='Zero (positivity boundary)')
    ax.axhline(y=on_line_val, color='g', linestyle=':', linewidth=1, label=f'On-line contribution = {on_line_val:.4f}')
    ax.set_xlabel('Horizontal displacement δ = β - 1/2', fontsize=12)
    ax.set_ylabel('Paired zero contribution 2·Re(ĝ(γ))', fontsize=12)
    ax.set_title('Phase Mismatch: Off-Line Zero Contribution to Weil Form', fontsize=14)
    ax.legend(fontsize=10)
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('research/cycle-70/experiments/cycle70/phase_mismatch.png', dpi=150)
    print(f"\nPlot saved to research/cycle-70/experiments/cycle70/phase_mismatch.png")

if __name__ == "__main__":
    main()
