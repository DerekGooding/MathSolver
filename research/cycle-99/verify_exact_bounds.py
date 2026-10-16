import mpmath as mp

mp.mp.dps = 50

C_crit = mp.mpf('0.04611777')
C_tail = mp.mpf('2.959408e-12')
C_lin  = mp.mpf('1.838')
B      = mp.mpf('2.169e25')
C1_new = mp.mpf('1.448361515e-11')

def bound_I_psi_exact(x, X_high):
    """
    Exact unconditional upper bound on | int_x^{X_high} (psi(t) - t) w(t) dt |
    via integration by parts with R1(t) = psi_1(t) - t^2/2:
      | int_x^{X_high} (psi(t) - t) w(t) dt |
      <= |R1(x)| w(x) + |R1(X_high)| w(X_high) + int_x^{X_high} |R1(t)| (-w'(t)) dt
      <= B(x) w(x) + B(X_high) w(X_high) + int_x^{X_high} B(t) (-w'(t)) dt
       = 2 * B(x) w(x) + int_x^{X_high} B'(t) w(t) dt!
    """
    def B_func(u):
        return C_crit * u**mp.mpf('1.5') + C_tail * u**2 + C_lin * u
    def w_func(u):
        lu = mp.log(u)
        return (1 + lu) / (u**2 * lu**2)
    
    boundary_low = 2 * B_func(x) * w_func(x)
    # Note: d/dt [ -2 / (sqrt(t) * log t) ] = (log t + 2) / (t^(3/2) log^2 t) > (log t + 1) / (t^(3/2) log^2 t) = t^(1/2) w(t)
    term_crit = 3 * C_crit / (mp.sqrt(x) * mp.log(x))
    term_tail = 2 * C_tail * (mp.log(mp.log(X_high) / mp.log(x)) + 1 / mp.log(x) - 1 / mp.log(X_high))
    term_lin  = 2 * C_lin / (x * mp.log(x))
    return boundary_low + term_crit + term_tail + term_lin

p_N = mp.mpf(29996208012611)
X_21 = mp.mpf('1e21')

# Check Part A (t-free integers at p_N = 29,996,208,012,611):
a1 = 1 + mp.mpf('1.93378e-8')
a2 = mp.mpf('1.1211')
c_diff = a1 + a2 * p_N**(-mp.mpf(1)/6)
I_diff_pn = c_diff * (2 / (mp.sqrt(p_N) * mp.log(p_N)))
I_psi_pn  = bound_I_psi_exact(p_N, X_21)
l_21 = mp.log(X_21)
l_B  = mp.log(B)
int_21_B = ((l_21 + 1) * mp.sqrt(B) - (l_B + 1) * mp.sqrt(X_21)) / (4 * mp.pi * mp.sqrt(X_21 * B))
log_pn = mp.log(p_N)
delta_max_pn = mp.mpf('1.95') / mp.sqrt(p_N)
R_nonlin_pn = -delta_max_pn / log_pn - mp.log(1 + mp.log(1 - delta_max_pn) / log_pn)
tail_t_pn = 2 / p_N

total_exp = tail_t_pn + R_nonlin_pn + I_diff_pn + I_psi_pn + int_21_B + C1_new
print("=== PART A (Corrected 2*B(x)w(x)): t-free integers at p_N ===")
print(f"  I_diff_pn = {mp.nstr(I_diff_pn, 10)}")
print(f"  I_psi_pn  = {mp.nstr(I_psi_pn, 10)}")
print(f"  Total exp = {mp.nstr(total_exp, 10)}")
for t in [25, 26, 27]:
    z_log = mp.log(mp.zeta(t))
    ratio = mp.exp(total_exp) / mp.zeta(t)
    print(f"  t={t:2d}: log(zeta(t)) = {mp.nstr(z_log, 10)} | bound = {mp.nstr(ratio, 14)} (<1: {ratio < 1})")

# Check Part B (Full Robin inequality on CA numbers with x1 >= p_N):
print("\n=== PART B (Corrected 2*B(x)w(x)): Full Robin inequality on CA numbers ===")
for e_val in [13.477, 14.0, 15.0, 16.0, 17.0, 17.5, 17.7, 17.8, 17.9]:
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
    I_psi  = bound_I_psi_exact(x1, B)
    R_nonlin = 10 / (x1 * lx1)
    tot = ca_denom_shift + ca_trunc_Pi2 + I_diff + I_psi + C1_new + R_nonlin
    scale = sx1 * lx1
    print(f"  log10(x1) = {e_val:6.3f} | log G <= {mp.nstr(tot, 10):>16s} | scaled = {mp.nstr(tot*scale, 10):>14s} | <0: {tot < 0}")
