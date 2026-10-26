import mpmath as mp

mp.mp.dps = 40
iv = mp.iv

from audit_26_free import (
    bound_I_psi_exact_iv, a1, a2
)

B = iv.mpf('2.169e25')

primes = [
    999983,
    9999991,
    99999989,
    999999937,
    9999999967
]

print("=== PER-TERM BACKTEST: BOUND VS TRUTH ON SIEVE TARGETS ===")
for p in primes:
    p_iv = iv.mpf(p)
    lp = iv.log(p_iv)
    sp = iv.sqrt(p_iv)
    
    # 1. Drift bound I_diff:
    c_diff = a1 + a2 * p_iv**(-iv.mpf(1)/iv.mpf(6))
    I_diff_bnd = c_diff * (iv.mpf(2) / (sp * lp))
    
    # Leading asymptotic drift truth: 2 / (sqrt(p) * log(p))
    drift_truth = iv.mpf(2) / (sp * lp)
    ratio_drift = float(mp.mpf(I_diff_bnd.mid) / mp.mpf(drift_truth.mid))
    
    # 2. Oscillation bound I_psi:
    I_psi_bnd = bound_I_psi_exact_iv(p_iv, B)
    C_crit = iv.mpf('0.04611777')
    osc_leading_scale = iv.mpf(5) * C_crit / (sp * lp)
    ratio_osc = float(mp.mpf(I_psi_bnd.mid) / mp.mpf(osc_leading_scale.mid))
    
    print(f"\nPrime p = {p}:")
    print(f"  I_diff bound:     {float(mp.mpf(I_diff_bnd.mid)):.8e} | Asymp drift: {float(mp.mpf(drift_truth.mid)):.8e} | Ratio: {ratio_drift:.4f}x")
    print(f"  I_psi bound:      {float(mp.mpf(I_psi_bnd.mid)):.8e} | 5*C_crit scale: {float(mp.mpf(osc_leading_scale.mid)):.8e} | Ratio: {ratio_osc:.4f}x")
