import mpmath as mp

mp.mp.dps = 50

def int_m0_interval(m0, b1, b2):
    m0_mp = mp.mpf(str(m0))
    b1_mp = mp.mpf(b1)
    b2_mp = mp.mpf(b2)
    return m0_mp * (mp.log(b2_mp / b1_mp) + 1 / b1_mp - 1 / b2_mp)

# Tail integral on [e^70, inf) from Broadbent et al. (2021) Table 14 (Page 31) & Table 9 (Page 27):
C1_from_e70 = (
    int_m0_interval('2.7930e-12', 70, 100)
    + int_m0_interval('2.4530e-12', 100, 200)
    + int_m0_interval('2.1816e-12', 200, 300)
    + int_m0_interval('2.0903e-12', 300, 400)
    + int_m0_interval('2.0399e-12', 400, 500)
    + int_m0_interval('1.9999e-12', 500, 700)
    + int_m0_interval('1.9765e-12', 700, 1000)
    + int_m0_interval('1.9476e-12', 1000, 2000)
    + int_m0_interval('1.9228e-12', 2000, 3000)
    + int_m0_interval('4.5998e-14', 3000, 4000)
    + mp.mpf('2.9283e-12') * (1 / mp.mpf(4000) + 1 / (2 * mp.mpf(4000)**2))
)
print(f"Tail integral C1 on [e^70, inf) via Broadbent Table 14: {mp.nstr(C1_from_e70, 10)}")

C_crit = mp.mpf('0.04611777')
C_tail = mp.mpf('2.959408e-12')
C_lin  = mp.mpf('1.838')
X_70   = mp.exp(70)

def bound_I_psi_exact(x, X_high):
    def B_func(u):
        return C_crit * u**mp.mpf('1.5') + C_tail * u**2 + C_lin * u
    def w_func(u):
        lu = mp.log(u)
        return (1 + lu) / (u**2 * lu**2)
    boundary_low = 2 * B_func(x) * w_func(x)
    term_crit = 3 * C_crit / (mp.sqrt(x) * mp.log(x))
    term_tail = 2 * C_tail * (mp.log(mp.log(X_high) / mp.log(x)) + 1 / mp.log(x) - 1 / mp.log(X_high))
    term_lin  = 2 * C_lin / (x * mp.log(x))
    return boundary_low + term_crit + term_tail + term_lin

# Also on [x1, e^70], what is int_{x1}^{e^70} (psi(t) - theta(t)) w(t) dt?
# Note: on [e^58.34, e^70], int (psi(t) - theta(t)) w(t) dt <= 2 / (sqrt(e^58.34) * 58.34) ~ 7.3e-15!
a1 = 1 + mp.mpf('1.93378e-8')
a2 = mp.mpf('1.1211')

for e_val in [13.477, 15.0, 16.0, 17.0, 17.5, 17.8, 17.9, 18.0]:
    x1 = mp.mpf(10)**e_val
    lx1 = mp.log(x1)
    sx1 = mp.sqrt(x1)
    y_minus = mp.sqrt(2 * x1 * lx1 / mp.log(2 * x1))
    y_plus  = mp.sqrt(2 * x1)
    theta_x2_min = y_minus * (1 - mp.mpf('0.010236') / mp.log(y_minus))
    ca_denom_shift = -theta_x2_min / (x1 * lx1)
    lyp = mp.log(y_plus)
    sum_p2_min = (1 - mp.mpf('0.010236') / lyp) * (1 / (y_plus * lyp) - 1 / (x1 * lx1)) - 1 / (y_plus * lyp**2)
    ca_trunc_Pi2 = -sum_p2_min
    c_diff_x1 = a1 + a2 * x1**(-mp.mpf(1)/6)
    I_diff = c_diff_x1 * (2 / (sx1 * lx1))
    I_psi  = bound_I_psi_exact(x1, X_70)
    R_nonlin = 10 / (x1 * lx1)
    tot = ca_denom_shift + ca_trunc_Pi2 + I_diff + I_psi + C1_from_e70 + R_nonlin
    print(f"  log10(x1) = {e_val:6.3f} | log G <= {mp.nstr(tot, 10):>16s} (<0: {tot < 0})")
