"""
Self-Contained Audit of the 26-Free and 21-Free Theorems
========================================================
Computes every term of the primorial error exponent in rigorous interval arithmetic
and evaluates g_B(p_N; t) and g_inf(B; t) for t = 20, 21, 22, 25, 26, 27.
"""

import mpmath as mp

# Set both mp.dps and iv.dps to 60 to prevent 15-dps double precision fallback
mp.mp.dps = 60
mp.iv.dps = 60
iv = mp.iv

def iv_log_zeta(t, N=1000):
    """
    Rigorously computes log(zeta(t)) in interval arithmetic.
    zeta(t) - 1 = sum_{n=2}^N n^-t + R_N, where
    int_{N+1}^inf u^-t du <= R_N <= int_N^inf u^-t du.
    log(zeta(t)) is evaluated via iv.log1p(zeta(t) - 1).
    """
    s = iv.mpf(0)
    for n in range(2, N + 1):
        s += iv.mpf(n)**(-iv.mpf(t))
    r_lo = (iv.mpf(N + 1)**(iv.mpf(1 - t))) / iv.mpf(t - 1)
    r_hi = (iv.mpf(N)**(iv.mpf(1 - t))) / iv.mpf(t - 1)
    rem = iv.mpf([r_lo.a, r_hi.b])
    return iv.log1p(s + rem)

p_N = iv.mpf('29996208012611')
B   = iv.mpf('2.169e25')

# 1. Tail product: prod_{p > p_N} (1 - p^-t)^-1 <= exp(2 / p_N) (Morrill & Platt 2021, Lemma 9)
term_tail_t = iv.mpf(2) / p_N

# 2. Prime power tail: sum_{p > p_N} sum_{m >= 2} 1/(m p^m) <= 1.02 / ((p_N - 1) log p_N) (Dusart 2018 / MP2021 Lemma 5)
term_prime_power = iv.mpf('1.02') / ((p_N - iv.mpf(1)) * iv.log(p_N))

# 3. Boundary-jump cancellation remainder R_nonlin:
# By Buthe (2016, Eq. 7.4), |Delta(p_N)| <= log(p_N) * (log(p_N) - 2) / (8 * pi * sqrt(p_N))
delta_max = iv.log(p_N) * (iv.log(p_N) - iv.mpf(2)) / (iv.mpf(8) * iv.pi * iv.sqrt(p_N))
term_R_nonlin = -delta_max / iv.log(p_N) - iv.log(iv.mpf(1) + iv.log(iv.mpf(1) - delta_max) / iv.log(p_N))

# 4. Tail integral beyond B = 2.169e25:
C1_MP = iv.mpf('2.645e-9')

def iv_int_m0(m0_str, b1_val, b2_val):
    m0 = iv.mpf(m0_str)
    b1 = iv.mpf(b1_val)
    b2 = iv.mpf(b2_val)
    return m0 * (iv.log(b2 / b1) + iv.mpf(1) / b1 - iv.mpf(1) / b2)

b_B = iv.log(B)
C1_refined = (
    iv_int_m0('1.405e-10', b_B, 60)
    + iv_int_m0('1.2312e-11', 60, 70)
    + iv_int_m0('2.7930e-12', 70, 100)
    + iv_int_m0('2.4530e-12', 100, 500)
    + iv_int_m0('1.9999e-12', 500, 2000)
    + iv_int_m0('1.9228e-12', 2000, 3000)
    + iv_int_m0('4.5998e-14', 3000, 4000)
    + iv.mpf('2.9283e-12') * (iv.mpf(1) / iv.mpf(4000) + iv.mpf(1) / (iv.mpf(2) * iv.mpf(4000)**2))
)

# 5. Integral on [p_N, B]:
int_buthe_21 = ((iv.log(p_N) + iv.mpf(1)) * iv.sqrt(B) - (iv.log(B) + iv.mpf(1)) * iv.sqrt(p_N)) / (iv.mpf(4) * iv.pi * iv.sqrt(p_N * B))

# psi_1 integration by parts:
a1 = iv.mpf(1) + iv.mpf('1.93378e-8')
a2 = iv.mpf('1.1211')
c_diff = a1 + a2 * p_N**(-iv.mpf(1)/iv.mpf(6))
I_diff_pn = c_diff * (iv.mpf(2) / (iv.sqrt(p_N) * iv.log(p_N)))

C_crit = iv.mpf('0.04611777')
C_tail = iv.mpf('2.959408e-12')
C_lin  = iv.mpf('1.838')

def bound_I_psi_exact_iv(x, X_high):
    B_x = C_crit * x**iv.mpf('1.5') + C_tail * x**iv.mpf(2) + C_lin * x
    w_x = (iv.mpf(1) + iv.log(x)) / (x**iv.mpf(2) * iv.log(x)**iv.mpf(2))
    boundary_low = iv.mpf(2) * B_x * w_x
    term_crit = iv.mpf(3) * C_crit / (iv.sqrt(x) * iv.log(x))
    term_tail = iv.mpf(2) * C_tail * (iv.log(iv.log(X_high) / iv.log(x)) + iv.mpf(1) / iv.log(x) - iv.mpf(1) / iv.log(X_high))
    term_lin  = iv.mpf(2) * C_lin / (x * iv.log(x))
    return boundary_low + term_crit + term_tail + term_lin

I_psi_pn = bound_I_psi_exact_iv(p_N, B)

# TOTAL EXPONENTS:
exp_21_free = term_tail_t + term_prime_power + term_R_nonlin + C1_MP + int_buthe_21
exp_26_free = term_tail_t + term_prime_power + term_R_nonlin + C1_refined + I_diff_pn + I_psi_pn

print("=== DETAILED INTERVAL AUDIT OF THE TERMS AT p_N ===")
print(f"1. term_tail_t:       {float(mp.mpf(term_tail_t.b)):.6e}")
print(f"2. term_prime_power:  {float(mp.mpf(term_prime_power.b)):.6e}")
print(f"3. term_R_nonlin:     {float(mp.mpf(term_R_nonlin.b)):.6e} (vs MP2021 uncanceled jump ~ 4.51e-7)")
print(f"4. C1_MP:             {float(mp.mpf(C1_MP.b)):.6e}")
print(f"   C1_refined:        {float(mp.mpf(C1_refined.b)):.6e}")
print(f"5. int_buthe_21:      {float(mp.mpf(int_buthe_21.b)):.6e}")
print(f"6. I_diff_pn:         {float(mp.mpf(I_diff_pn.b)):.6e}")
print(f"7. I_psi_pn:          {float(mp.mpf(I_psi_pn.b)):.6e}")
print("-" * 60)
print(f"TOTAL exp_21_free:    {float(mp.mpf(exp_21_free.b)):.12e}")
print(f"TOTAL exp_26_free:    {float(mp.mpf(exp_26_free.b)):.12e}")

print("\n=== VERIFICATION OF 21-FREE THEOREM ===")
delta_inf = iv.mpf('1.405e-10')
R_nonlin_inf = -delta_inf / iv.log(B) - iv.log(iv.mpf(1) + iv.log(iv.mpf(1) - delta_inf) / iv.log(B))
exp_inf = iv.mpf(2)/B + iv.mpf('1.02')/((B - iv.mpf(1))*iv.log(B)) + R_nonlin_inf + C1_MP

for t in [20, 21, 22]:
    lzt = iv_log_zeta(t)
    zt = iv.exp(lzt)
    gb = iv.exp(exp_21_free) / zt
    ginf = iv.exp(exp_inf) / zt
    print(f"t={t:2d}: log(zeta(t)) = {float(mp.mpf(lzt.b)):.10e}")
    print(f"      g_B(p_N; {t})  = {float(mp.mpf(gb.b)):.12f} (<1: {gb.b < 1})")
    print(f"      g_inf(B; {t})  = {float(mp.mpf(ginf.b)):.12f} (<1: {ginf.b < 1})")

print("\n=== VERIFICATION OF 26-FREE THEOREM ===")
exp_inf_26 = iv.mpf(2)/B + iv.mpf('1.02')/((B - iv.mpf(1))*iv.log(B)) + R_nonlin_inf + C1_refined

for t in [25, 26, 27]:
    lzt = iv_log_zeta(t)
    zt = iv.exp(lzt)
    gb = iv.exp(exp_26_free) / zt
    ginf = iv.exp(exp_inf_26) / zt
    slack = lzt - exp_26_free
    print(f"t={t:2d}: log(zeta(t)) = {float(mp.mpf(lzt.b)):.12e}")
    print(f"      Slack (log zeta - exp) = {float(mp.mpf(slack.a)):.12e}")
    print(f"      g_B(p_N; {t})  = {float(mp.mpf(gb.b)):.14f} (<1: {gb.b < 1})")
    print(f"      g_inf(B; {t})  = {float(mp.mpf(ginf.b)):.14f} (<1: {ginf.b < 1})")
