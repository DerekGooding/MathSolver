import mpmath as mp

mp.mp.dps = 50

# Unconditional bound on R1(t) := psi_1(t) - t^2/2 = int_0^t (psi(u) - u) du for t >= 100:
#   |R1(t)| <= C_crit * t^(3/2) + C_tail * t^2 + C_lin * t
# where:
C_crit = mp.mpf('0.04611777')      # sum_{Re(rho)=1/2} 1/|rho(rho+1)| < 2 + gamma - log(4*pi)
C_tail = mp.mpf('2.959408e-12')    # sum_{|gamma| > 3e12} 1/|rho(rho+1)| via Rosser (1941) + Platt-Trudgian (2021)
C_lin  = mp.mpf('1.838')           # log(2*pi) + |zeta'(-1)/zeta(-1)|/100 < 1.83788 + 0.002

# Let w(t) := (1 + log t) / (t^2 * log^2 t).
# Notice w(t) > 0 and w'(t) = -(2*log^2 t + 3*log t + 2) / (t^3 * log^3 t) < 0 for all t > 1.
# For any X_high > x >= 100, integration by parts gives:
#   - int_x^{X_high} (psi(t) - t) w(t) dt
#   = -[ R1(t) w(t) ]_x^{X_high} + int_x^{X_high} R1(t) w'(t) dt
#   = R1(x) w(x) - R1(X_high) w(X_high) - int_x^{X_high} R1(t) |w'(t)| dt
# Taking absolute values:
#   | int_x^{X_high} (psi(t) - t) w(t) dt |
#   <= |R1(x)| w(x) + |R1(X_high)| w(X_high) + int_x^{X_high} (C_crit t^(3/2) + C_tail t^2 + C_lin t) (-w'(t)) dt
# Now use integration by parts IN REVERSE on the positive upper bound B(t) = C_crit t^(3/2) + C_tail t^2 + C_lin t:
#   B(x) w(x) + int_x^{X_high} B(t) (-w'(t)) dt = B(X_high) w(X_high) + int_x^{X_high} B'(t) w(t) dt!
# Therefore:
#   | int_x^{X_high} (psi(t) - t) w(t) dt |
#   <= 2 * B(X_high) w(X_high) + int_x^{X_high} ( (3/2) C_crit t^(1/2) + 2 C_tail t + C_lin ) w(t) dt!
# Look how clean and exact that inequality is:
#   1. int_x^{X_high} (3/2) C_crit t^(1/2) (1 + log t)/(t^2 log^2 t) dt <= 3 * C_crit / (sqrt(x) * log(x))
#   2. int_x^{X_high} 2 C_tail t (1 + log t)/(t^2 log^2 t) dt = 2 * C_tail * [ log(log t) - 1/log t ]_x^{X_high}
#   3. int_x^{X_high} C_lin (1 + log t)/(t^2 log^2 t) dt <= 2 * C_lin / (x * log(x))!

def bound_I_psi(x, X_high):
    """Rigorous unconditional upper bound on | int_x^{X_high} (psi(t) - t)(1 + log t)/(t^2 log^2 t) dt |."""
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

# And what about int_x^{X_high} (psi(t) - theta(t))(1 + log t)/(t^2 log^2 t) dt?
# Recall theta(t) - t = (psi(t) - t) - (psi(t) - theta(t)), so:
#   - int_x^{X_high} (theta(t) - t) w(t) dt = + int_x^{X_high} (psi(t) - theta(t)) w(t) dt - int_x^{X_high} (psi(t) - t) w(t) dt!
# By Broadbent et al. (2021) Corollary 5.1 (Page 9, Eq. 2.10):
#   psi(t) - theta(t) < a1 * t^(1/2) + a2 * t^(1/3)
# Better yet, for t <= 10^19, since theta(t^(1/2)) < t^(1/2) (by Buthe 2018, theta(u) < u for u <= 10^19!),
#   psi(t) - theta(t) <= t^(1/2) + 1.07086 * t^(1/3) for t >= e^30!
# And integrating (t^(1/2) + a2 t^(1/3)) (1 + log t)/(t^2 log^2 t) dt on [x, X_high]:
# Remember d/dt [ -2*(log t - 1) / (sqrt(t) * log^2 t) ] = (log^2 t + log t - 4) / (t^(3/2) log^3 t)
# wait: d/dt [ -2 / (sqrt(t) * log t) ] = (log t + 2) / (t^(3/2) log^2 t) > (log t + 1) / (t^(3/2) log^2 t)!

p_N = mp.mpf(29996208012611)
B = mp.mpf('2.169e25')
C1_new = mp.mpf('1.448361515e-11') # proved in prove_25_free.py on [B, inf)

# Choose X_high = 10^21 (well inside the region where log(X_high/x) is small, and on [10^21, B] Buthe 7.4 is tiny!)
X_21 = mp.mpf('1e21')
I_psi_pn = bound_I_psi(p_N, X_21)

# Integral of (psi(t) - theta(t)) w(t) on [p_N, X_21]:
# Using Broadbent Corollary 5.1: a1 = 1 + 1.93378e-8, a2 = 1.1211 (for b >= 30)
a1 = 1 + mp.mpf('1.93378e-8')
a2 = mp.mpf('1.1211')
c_diff = a1 + a2 * p_N**(-mp.mpf(1)/6)
I_diff_pn = c_diff * (2 / (mp.sqrt(p_N) * mp.log(p_N)))

# Integral on [X_21, B] via Buthe (7.4):
l_21 = mp.log(X_21)
l_B = mp.log(B)
int_21_B = ((l_21 + 1) * mp.sqrt(B) - (l_B + 1) * mp.sqrt(X_21)) / (4 * mp.pi * mp.sqrt(X_21 * B))

# Total exponent at p_N = 29,996,208,012,611:
log_pn = mp.log(p_N)
delta_max_pn = mp.mpf('1.95') / mp.sqrt(p_N)
R_nonlin_pn = -delta_max_pn / log_pn - mp.log(1 + mp.log(1 - delta_max_pn) / log_pn)
tail_t_pn = 2 / p_N

total_exp_26 = tail_t_pn + R_nonlin_pn + I_diff_pn + I_psi_pn + int_21_B + C1_new
print("=== PART A: 26-Free Integers Verification ===")
print(f"  I_diff_pn (psi - theta) = {mp.nstr(I_diff_pn, 10)}")
print(f"  I_psi_pn  (psi - t IBP) = {mp.nstr(I_psi_pn, 10)}")
print(f"  int_21_B  (Buthe 7.4)   = {mp.nstr(int_21_B, 10)}")
print(f"  C1_new    ([B, inf))    = {mp.nstr(C1_new, 10)}")
print(f"  Total exponent at p_N   = {mp.nstr(total_exp_26, 10)}")

for t in [25, 26, 27]:
    z_log = mp.log(mp.zeta(t))
    ratio = mp.exp(total_exp_26) / mp.zeta(t)
    print(f"  t={t:2d}: log(zeta(t)) = {mp.nstr(z_log, 10)} | bound = {mp.nstr(ratio, 14)} (<1: {ratio < 1})")
