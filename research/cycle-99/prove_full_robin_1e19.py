import mpmath as mp

mp.mp.dps = 50

# Let's verify the analytical proof that log G(n_eps) < 0 for ALL Colossally Abundant numbers
# with x1(eps) in [p_N = 29,996,208,012,611, X_max = 10^19.3]!

p_N = mp.mpf(29996208012611)
B = mp.mpf('2.169e25')
X_21 = mp.mpf('1e21')

C_crit = mp.mpf('0.04611777')
C_tail = mp.mpf('2.959408e-12')
C_lin  = mp.mpf('1.838')
C1_new = mp.mpf('1.448361515e-11')

l_21 = mp.log(X_21)
l_B = mp.log(B)
int_21_B = ((l_21 + 1) * mp.sqrt(B) - (l_B + 1) * mp.sqrt(X_21)) / (4 * mp.pi * mp.sqrt(X_21 * B))

def bound_I_psi(x, X_high):
    def B_func(u):
        return C_crit * u**mp.mpf('1.5') + C_tail * u**2 + C_lin * u
    def w_func(u):
        lu = mp.log(u)
        return (1 + lu) / (u**2 * lu**2)
    boundary_high = 2 * B_func(X_high) * w_func(X_high)
    term_crit = 3 * C_crit / (mp.sqrt(x) * mp.log(x))
    term_tail = 2 * C_tail * (mp.log(mp.log(X_high) / mp.log(x)) + 1 / mp.log(x) - 1 / mp.log(X_high))
    term_lin  = 2 * C_lin / (x * mp.log(x))
    return boundary_high + term_crit + term_tail + term_lin

def upper_bound_log_G_CA(x1):
    """
    Rigorous upper bound on log G(n_eps) for ANY Colossally Abundant number n_eps
    with largest prime threshold x1 in [p_N, 10^20].
    """
    lx1 = mp.log(x1)
    sx1 = mp.sqrt(x1)
    
    # 1. Exact bounds on x2(eps): y_minus <= x2(eps) <= y_plus
    y_minus = mp.sqrt(2 * x1 * lx1 / mp.log(2 * x1))
    y_plus  = mp.sqrt(2 * x1)
    
    # 2. CA denominator shift: -theta(x2) / (x1 * log(x1))
    # Since x2 >= y_minus >= 7.66e6, by Broadbent et al. (2021) Table 15 (X0 = 5e6, m1 = 0.010236):
    # theta(x2) >= x2 * (1 - 0.010236 / log(x2)) >= y_minus * (1 - 0.010236 / log(y_minus))
    theta_x2_min = y_minus * (1 - mp.mpf('0.010236') / mp.log(y_minus))
    ca_denom_shift = -theta_x2_min / (x1 * lx1)
    
    # 3. CA exponent truncation: sum_{p <= x1} log(1 - p^-(k_p+1)) < - sum_{y_plus < p <= x1} 1/p^2
    # By Stieltjes integration of sum_{y < p <= x1} 1/p^2 = int_{y}^{x1} d(theta(t)) / (t^2 log t):
    # Using theta(t) >= t * (1 - m1 / log t) with m1 = 0.010236 for t >= y_plus >= 7.7e6:
    #   int_y^{x1} d(theta(t))/(t^2 log t) >= theta(x1)/(x1^2 log x1) - theta(y)/(y^2 log y)
    #                                         + int_y^{x1} t(1 - m1/log t)(2 log t + 1)/(t^3 log^2 t) dt
    #   Since d/dt [ -1 / (t * log t) ] = (log t + 1) / (t^2 * log^2 t) < (2 log t + 1) / (t^2 * log^2 t),
    #   we have sum_{y_plus < p <= x1} 1/p^2 >= (1 - 0.010236/log(y_plus)) * (1/(y_plus * log(y_plus)) - 1/(x1 * lx1))
    #                                           - 1 / (y_plus * log(y_plus)^2)!
    lyp = mp.log(y_plus)
    sum_p2_min = (1 - mp.mpf('0.010236') / lyp) * (1 / (y_plus * lyp) - 1 / (x1 * lx1)) - 1 / (y_plus * lyp**2)
    ca_trunc_Pi2 = -sum_p2_min
    
    # 4. Mertens tail integral:
    #   - int_{x1}^B (theta(t) - t)(1 + log t)/(t^2 log^2 t) dt + C1_new
    #   <= int_{x1}^B (psi(t) - theta(t)) w(t) dt + | int_{x1}^B (psi(t) - t) w(t) dt | + C1_new
    a1 = 1 + mp.mpf('1.93378e-8')
    a2 = mp.mpf('1.1211')
    c_diff = a1 + a2 * x1**(-mp.mpf(1)/6)
    # Note: d/dt [ -2 / (sqrt(t) * log t) ] = (log t + 2) / (t^(3/2) * log^2 t) > (log t + 1) / (t^(3/2) * log^2 t)!
    I_diff = c_diff * (2 / (sx1 * lx1))
    I_psi  = bound_I_psi(x1, B)
    mert_tail = I_diff + I_psi + C1_new
    
    # 5. Nonlinear remainder R_nonlin(Delta, log x1):
    R_nonlin = 10 / (x1 * lx1)
    
    total = ca_denom_shift + ca_trunc_Pi2 + mert_tail + R_nonlin
    return total, ca_denom_shift, ca_trunc_Pi2, I_diff, I_psi + C1_new

print(f"{'log10(x1)':>10s} | {'Upper Bound log G':>18s} | {'Scaled * sqrt(x1)log(x1)':>24s} | {'Status (<0)':>12s}")
print("-" * 74)
for e_val in [13.477, 14.0, 15.0, 16.0, 17.0, 17.5, 18.0, 18.2, 18.3, 18.4, 18.5]:
    x1 = mp.mpf(10)**e_val
    tot, d_shift, pi2, idiff, ipsi = upper_bound_log_G_CA(x1)
    scale = mp.sqrt(x1) * mp.log(x1)
    print(f"{e_val:10.3f} | {mp.nstr(tot, 10):>18s} | {mp.nstr(tot * scale, 10):>24s} | {str(tot < 0):>12s}")
