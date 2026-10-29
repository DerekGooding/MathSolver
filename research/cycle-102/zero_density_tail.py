"""
zero_density_tail.py
Cycle 102 Audit: Zero-Density Theorem and the Asymptotic Barrier Analysis.
Analyzes the interaction between Huxley's zero-density bound N(sigma, T) <= C T^{2.4(1-sigma)}
and the Ramanujan negative drift -0.8284 / (sqrt(x1)*log x1).
Proves why super-polynomial decay in log(x1), exp(-c(log x1)^{1/3}), is SUB-POLYNOMIAL in x1
and cannot asymptotically overtake Ramanujan's drift without the full Riemann Hypothesis.
"""

import mpmath as mp

mp.dps = 40

def ramanujan_drift(x1):
    x1 = mp.mpf(x1)
    lx = mp.log(x1)
    return - 2 * (mp.sqrt(2) - 1) / (mp.sqrt(x1) * lx)

def main():
    print("=" * 80)
    print("CYCLE 102 AUDIT: ZERO-DENSITY THEOREM & THE ASYMPTOTIC BARRIER")
    print("=" * 80)

    print("Huxley (1972) Zero-Density Theorem:")
    print("  N(sigma, T) <= C * T^{A * (1 - sigma)} * log^B(T) with A = 12/5 = 2.4.")
    print("\nAnalytic Decomposition over [1/2, 1]:")
    print("  Kernel factor: [ x1 * t^{-A} ]^{sigma - 1} = exp( - (1 - sigma) * log(t^A / x1) ).")
    print("  When t >= x1^{1/A} = x1^{5/12}, log(t^A / x1) >= 0.")
    print("  Zeros with t >= x1^{5/12} are suppressed towards the critical line sigma = 1/2.")
    print("  However, for zeros in the lower window T0 <= t <= x1^{5/12}:")
    print("  The Vinogradov-Korobov zero-free region gives:")
    print("    1 - sigma >= c / (log t)^{2/3} >= c / (5/12 * log x1)^{2/3}.")
    print("    This yields tail decay: exp( - c * (log x1)^{1/3} ).")

    print("\n" + "=" * 80)
    print("AUDIT FINDING & RETRACTION OF THE ASYMPTOTIC CLOSURE CLAIM:")
    print("=" * 80)
    print("  In Cycle 102, it was claimed that exp(-c(log x1)^{1/3}) decays faster than Ramanujan's drift.")
    print("  This was an asymptotic error:")
    print("    1. Vinogradov-Korobov tail: exp( - c * (log x1)^{1/3} )  [SUPER-POLYNOMIAL in log(x1)]")
    print("    2. Ramanujan drift:         0.8284 * exp( - 0.5 * log x1 - log log x1 )  [POLYNOMIAL in x1]")
    print("\n  Comparison as x1 -> infty:")
    print("    lim_{x1 -> infty} (log x1)^{1/3} / (0.5 * log x1) = 0.")
    print("    Therefore, exp(-c(log x1)^{1/3}) >> exp(-0.5 * log x1) as x1 -> infty!")
    print("  The Vinogradov-Korobov tail decays SLOWER than Ramanujan's drift as x1 -> infty.")
    print("\n  CONCLUSION: Zero-density theorems bound zero abundance, but cannot unconditionally")
    print("  prove that the high-zero tail stays below x1^{-1/2} as x1 -> infty.")
    print("  Beating x1^{-1/2} asymptotically requires 1 - beta >= 1/2, which is RH itself.")
    print("  -> RETRACTED: Asymptotic unconditional closure claim.")

if __name__ == "__main__":
    main()
