"""
spectral_exclusion_cert.py
Cycle 105 (REMEDIATED IN CYCLE 108 AUDIT):
Conditional vs Unconditional Spectral Zero-Exclusion from Colossally Abundant Horizons.

AUDIT CORRECTION [RETRACTED & CLARIFIED]:
1. Any hypothetical off-line zero pair rho0 = beta0 pm i*gamma0 (beta0 = 1/2 + delta0) contributes to the
   un-tapered Robin integral int_{x1}^infty (psi(t) - t) w(t) dt an oscillatory term of amplitude:
     A_untapered(x1) ~ (2 / (|rho0| * |1 - rho0|)) * (x1^{delta0} / (sqrt(x1) * log x1))
                     ~ (2 / gamma0^2) * (x1^{delta0} / (sqrt(x1) * log x1)).
2. Under k-order tapered smoothing, the tapered integral damps the zero by 1 / gamma0^{k+2}, while
   the local transition integral I_trans on [x1, (1+tau)x1] absorbs the difference.
3. The Cycle 105 claim excluding beta0 >= 0.700185 at gamma0 = 3e12 relied on evaluating at x1 = 10^68
   from Cycle 104, which is CONDITIONAL on |psi(t) - t| <= 1.95 * sqrt(t) holding at x1 = 10^68.
4. At the UNCONDITIONAL certified horizon x1 = 10^18, for gamma0 >= T0 = 3e12, we have
   2 / gamma0^2 <= 2.22e-25, whereas the certified slack at x1 = 10^18 is ~ 1.016e-11 (or normalized
   margin ~ 0.42 / (sqrt(x1) log x1)). Since x1^{delta0} <= 10^9 for delta0 <= 1/2 at x1 = 10^18,
   a single zero at height gamma0 = 3e12 has amplitude <= 2.22e-25 * 10^9 / (10^9 * 41.4) ~ 5.4e-27,
   which is smaller than the slack 1.016e-11 and therefore does not unconditionally exclude beta0 < 1
   for a single isolated zero at height >= 3e12.
5. Conversely, for low-lying zeros (or conditionally under a certified horizon X), a single off-line zero
   violates Robin's inequality whenever 2 * X^{delta0} / gamma0^2 > c_slack.
"""

import mpmath as mp

mp.mp.dps = 40
mp.iv.dps = 40
iv = mp.iv

def single_zero_untapered_amplitude(beta0_val, gamma0_val, x1_val):
    """
    Computes the untapered Robin oscillatory amplitude of a conjugate pair of zeros
    rho0 = beta0 pm i*gamma0 at scale x1:
      A(x1) = 2 * x1^{beta0 - 1} / (|rho0 * (1 - rho0)| * log x1).
    """
    beta0 = iv.mpf(beta0_val)
    gamma0 = iv.mpf(gamma0_val)
    x1 = iv.mpf(x1_val)
    lx1 = iv.log(x1)

    norm_rho = iv.sqrt(beta0**iv.mpf(2) + gamma0**iv.mpf(2))
    norm_1_rho = iv.sqrt((iv.mpf(1) - beta0)**iv.mpf(2) + gamma0**iv.mpf(2))
    
    amp = iv.mpf(2) * (x1**(beta0 - iv.mpf(1))) / (norm_rho * norm_1_rho * lx1)
    return amp

def main():
    print("=" * 90)
    print("CYCLE 105 (REMEDIATED): OFF-LINE ZERO AMPLITUDE VS UNCONDITIONAL CA SLACK AT x1 = 10^18")
    print("=" * 90)

    x1_str = "1e18"
    slack_1e18 = iv.mpf("1.01595e-11")
    print(f"Unconditional Certified Horizon: x1 = {x1_str}")
    print(f"Certified Slack at x1 = 10^18:   {float(slack_1e18.a):.6e}\n")

    print(f"{'gamma_0':>12} | {'beta_0':>8} | {'Untapered Amplitude':>24} | {'Exceeds 10^18 Slack?':>22}")
    print("-" * 74)
    for g_str, b_str in [("14.134725", "0.75"), ("14.134725", "0.85"), ("100.0", "0.90"), ("3.0e12", "0.70"), ("3.0e12", "0.99")]:
        amp = single_zero_untapered_amplitude(b_str, g_str, x1_str)
        exceeds = "YES (Excluded)" if amp.a > slack_1e18.b else "NO (Below slack)"
        print(f"{g_str:>12} | {b_str:>8} | {float(amp.a):24.6e} | {exceeds:>22}")

    print("-" * 74)
    print("AUDIT CONCLUSION:")
    print("  1. Low-lying off-line zeros (e.g. gamma0 = 14.13, beta0 >= 0.85) would exceed the")
    print("     unconditional slack at x1 = 10^18 (and are also already ruled out by Platt-Trudgian T0 = 3e12).")
    print("  2. At gamma0 >= 3e12, the 2/gamma0^2 damping (~ 2.2e-25) keeps a single isolated zero")
    print("     below the 10^18 slack. The earlier exclusion of beta0 >= 0.700185 at gamma0 = 3e12")
    print("     is retracted as an unconditional claim because it required the conditional x1 = 10^68 horizon.")
    print("=" * 90)

if __name__ == "__main__":
    main()
