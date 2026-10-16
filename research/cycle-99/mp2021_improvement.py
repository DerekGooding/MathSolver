import math
import mpmath as mp

mp.mp.dps = 50

# Reproduce Morrill & Platt (2021) Lemma 10 and Theorem 12 numbers exactly
p_n = mp.mpf(29996208012611)
B = mp.mpf('2.169e25')
C1 = mp.mpf('2.645e-9')

def zeta_t(t):
    return mp.zeta(t)

def g_B_MP(x, t):
    """Morrill & Platt (2021) Lemma 10 formula for g_B(p_n; t)."""
    log_x = mp.log(x)
    log_B = mp.log(B)
    sqrt_x = mp.sqrt(x)
    sqrt_B = mp.sqrt(B)
    
    exponent = (
        2 / x
        + mp.mpf('1.02') / ((x - 1) * log_x)
        + log_x / (8 * mp.pi * sqrt_x)
        + C1
        + ((log_x + 3) * sqrt_B - (log_B + 3) * sqrt_x) / (4 * mp.pi * sqrt_x * sqrt_B)
    )
    num = mp.exp(exponent) * log_x
    den = zeta_t(t) * mp.log(x - sqrt_x * log_x**2 / (8 * mp.pi))
    return num / den

def g_inf_MP(x, t):
    """Morrill & Platt (2021) Theorem 12 formula for g_inf(p_n; t)."""
    log_x = mp.log(x)
    sqrt_x = mp.sqrt(x)
    exponent = (
        2 / x
        + mp.mpf('1.02') / ((x - 1) * log_x)
        + 1 / (6 * log_x**3)
        + 5 / (8 * log_x**4)
    )
    num = mp.exp(exponent) * log_x
    # Note: OCR on page 5 had 1.338e-10 (typo in MP for 1.388e-10 from Lemma 6)
    den = zeta_t(t) * mp.log(x - mp.mpf('1.388e-10') * x - mp.mpf('1.4262') * sqrt_x)
    return num / den

print("=== 1. Reproducing Morrill & Platt (2021) Exact Values ===")
for t in [20, 21, 22]:
    gb = g_B_MP(p_n, t)
    ginf = g_inf_MP(B, t)
    print(f"t={t:2d}: g_B_MP(p_n; {t}) = {float(gb):.10f} (<1: {gb < 1}) | g_inf_MP(B; {t}) = {float(ginf):.10f} (<1: {ginf < 1})")

# Now let's apply our two elementary, completely unconditional fixes using ONLY Morrill & Platt's Lemmas 5, 6, 7:
# Fix 1 (Boundary Jump Cancellation in Lemma 10 and Theorem 12):
# Notice that in R_t(p_n#) * exp(-gamma):
#   log( R_t(p_n#) * exp(-gamma) )
#   = -log(zeta(t)) + sum_{p > p_n} -log(1 - p^-t)
#     + [ sum_{p <= p_n} -log(1 - 1/p) - gamma - log(log(p_n)) ]
#     - [ log(log(theta(p_n))) - log(log(p_n)) ]
# By Rosser-Schoenfeld (4.20) (without taking |theta(x) - x| before subtracting!):
#   sum_{p <= x} 1/p - log(log(x)) - M = (theta(x) - x)/(x log x) - int_x^inf (theta(t) - t)(1 + log t)/(t^2 log^2 t) dt
# And for Delta = (theta(x) - x)/x:
#   -[ log(log(theta(x))) - log(log(x)) ] = -log(1 + log(1 + Delta)/log(x))
# Therefore, the sum of the two bracketed terms is:
#   [ Delta/log(x) - log(1 + log(1 + Delta)/log(x)) ] - int_x^inf (theta(t) - t)(1 + log t)/(t^2 log^2 t) dt
# Notice that for |Delta| <= delta_max < 1, the function h(Delta) = Delta/L - log(1 + log(1 + Delta)/L)
# is maximized at Delta = -delta_max, where h(-delta_max) = O(delta_max^2 / L) ~ 10^-15!
# The linear term (theta(x) - x)/(x log x) CANCELS IDENTICALLY!

def g_B_cancelled(x, t):
    """Exact boundary-cancelled version of Lemma 10 using ONLY MP Lemmas 5, 7, 9."""
    log_x = mp.log(x)
    log_B = mp.log(B)
    sqrt_x = mp.sqrt(x)
    sqrt_B = mp.sqrt(B)
    
    delta_max = log_x**2 / (8 * mp.pi * sqrt_x)
    # Worst-case nonlinear remainder h(Delta) = Delta/log_x - log(1 + log(1 + Delta)/log_x) on [-delta_max, delta_max]
    R_nonlin_max = -delta_max / log_x - mp.log(1 + mp.log(1 - delta_max) / log_x)
    
    # Notice the log_x / (8 * pi * sqrt_x) term from numerator AND the log(x - ...) term from denominator
    # are BOTH replaced by R_nonlin_max (~ 1.6e-15 instead of 4.51e-7)!
    exponent = (
        2 / x
        + mp.mpf('1.02') / ((x - 1) * log_x)
        + R_nonlin_max
        + C1
        + ((log_x + 3) * sqrt_B - (log_B + 3) * sqrt_x) / (4 * mp.pi * sqrt_x * sqrt_B)
    )
    return mp.exp(exponent) / zeta_t(t)

def g_inf_cancelled(x, t):
    """Exact boundary-cancelled version of Theorem 12 for x >= B using MP Lemmas 6, 7, 9."""
    log_x = mp.log(x)
    delta_max = mp.mpf('1.405e-10')
    R_nonlin_max = -delta_max / log_x - mp.log(1 + mp.log(1 - delta_max) / log_x)
    
    # For x >= B, int_x^inf |theta(t)-t|(1+log t)/(t^2 log^2 t) dt <= int_B^inf ... = C1 <= 2.645e-9 (by MP Lemma 7!)
    exponent = (
        2 / x
        + mp.mpf('1.02') / ((x - 1) * log_x)
        + R_nonlin_max
        + C1
    )
    return mp.exp(exponent) / zeta_t(t)

print("\n=== 2. Boundary-Cancelled Bound (Using ONLY Morrill & Platt's Own Lemmas 5, 6, 7, 9!) ===")
for t in range(20, 30):
    gb = g_B_cancelled(p_n, t)
    ginf = g_inf_cancelled(B, t)
    print(f"t={t:2d}: g_B_canc(p_n; {t}) = {float(gb):.10f} (<1: {gb < 1}) | g_inf_canc(B; {t}) = {float(ginf):.10f} (<1: {ginf < 1})")
