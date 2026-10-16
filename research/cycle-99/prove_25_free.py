import mpmath as mp

mp.mp.dps = 50

p_n = mp.mpf(29996208012611)
X_19 = mp.mpf('1e19')
B = mp.mpf('2.169e25')

# 1. Bound C1_new = int_B^inf |theta(t) - t| (1 + log t) / (t^2 log^2 t) dt
# Using Broadbent, Kadiri, Lumley, Ng, Wilk (2021, Math. Comp. 90, Table 14 & Table 9):
# Note: for |theta(t) - t| <= m0 * t on [e^b1, e^b2]:
#   int_{e^b1}^{e^b2} m0 (1 + log t) / (t log^2 t) dt = m0 * [ log(log t) - 1/log t ]_{e^b1}^{e^b2}
#                                                   = m0 * ( log(b2/b1) + 1/b1 - 1/b2 )
def int_m0_interval(m0, b1, b2):
    m0_mp = mp.mpf(str(m0))
    b1_mp = mp.mpf(b1)
    b2_mp = mp.mpf(b2)
    return m0_mp * (mp.log(b2_mp / b1_mp) + 1 / b1_mp - 1 / b2_mp)

b_B = mp.log(B) # ~ 58.3410337
# From Broadbent et al. (2021) Table 14 (Page 31):
# On [B, e^60] (since log B = 58.341 > 50): m0(50) = 1.1344e-9 (or Dusart Lemma 6: 1.405e-10 for log x >= 55!)
# Wait: Dusart (2018) Lemma 6 in MP2021 already gives |theta(t) - t| <= 1.405e-10 * t for log t >= 55,
# and Broadbent et al. Table 14 gives for log t >= 60:
#   [60, 70]: m0 = 1.2312e-11
#   [70, 100]: m0 = 2.7930e-12
#   [100, 500]: m0 = 2.4530e-12
#   [500, 2000]: m0 = 1.9999e-12
#   [2000, 3000]: m0 = 1.9228e-12
#   [3000, 4000]: m0 = 4.5998e-14
# And for log t >= 4000, Table 9 (b=4000, k=1) gives |theta(t) - t| <= 2.9283e-12 * t / log t,
# whose integral int_{e^4000}^inf A1 (1 + log t)/(t log^3 t) dt = A1 * (1/(4000) + 1/(2*4000^2))!
C1_segments = (
    int_m0_interval('1.405e-10', b_B, 60)
    + int_m0_interval('1.2312e-11', 60, 70)
    + int_m0_interval('2.7930e-12', 70, 100)
    + int_m0_interval('2.4530e-12', 100, 500)
    + int_m0_interval('1.9999e-12', 500, 2000)
    + int_m0_interval('1.9228e-12', 2000, 3000)
    + int_m0_interval('4.5998e-14', 3000, 4000)
    + mp.mpf('2.9283e-12') * (1 / mp.mpf(4000) + 1 / (2 * mp.mpf(4000)**2))
)
print(f"Refined tail integral C1_new on [B, inf): {mp.nstr(C1_segments, 10)} (vs MP2021 C1 = 2.645e-9)")

# 2. Bound integral on [10^19, B] using Buthe (2016) Eq. (7.4):
# |theta(t) - t| <= sqrt(t) * log(t) * (log(t) - 2) / (8*pi) for 5000 <= t <= B
# Integrand <= (log t - 1) / (8*pi * t^(3/2))
def int_buthe74(x_low, x_high):
    l_low = mp.log(x_low)
    l_high = mp.log(x_high)
    s_low = mp.sqrt(x_low)
    s_high = mp.sqrt(x_high)
    return ((l_low + 1) * s_high - (l_high + 1) * s_low) / (4 * mp.pi * s_low * s_high)

int_19_B = int_buthe74(X_19, B)
print(f"Integral on [10^19, B] via Buthe (7.4):   {mp.nstr(int_19_B, 10)}")

# 3. Bound integral on [x, 10^19] for x >= p_n = 29,996,208,012,611 using Broadbent et al. (2021) Eq. (3.21):
# For all t in [10^4, 10^19]:
#   0 < t - theta(t) <= 1.94 * t^(1/2) + 1.03883 * t^(1/3) + 0.94 * t^(1/4) + 1.03883 * t^(1/5)
# Observe that for t >= p_n = 29,996,208,012,611:
#   1.03883 * t^(-1/6) + 0.94 * t^(-1/4) + 1.03883 * t^(-3/10) <= 0.0064315
# so |theta(t) - t| <= 1.9464315 * sqrt(t) for all t in [p_n, 10^19]!
c_broadbent = (
    mp.mpf('1.94')
    + mp.mpf('1.03883') * p_n**(-mp.mpf(1)/6)
    + mp.mpf('0.94') * p_n**(-mp.mpf(1)/4)
    + mp.mpf('1.03883') * p_n**(-mp.mpf(3)/10)
)
print(f"Uniform sqrt(t) coefficient on [p_n, 10^19]: c = {mp.nstr(c_broadbent, 10)}")

# Even simpler: because 0 < t - theta(t) on [p_n, 10^19] (theta(t) - t < 0 everywhere on [p_n, 10^19]!),
# Wait: in Rosser-Schoenfeld (4.20):
#   sum_{p <= x} 1/p - log(log(x)) - M - (theta(x) - x)/(x log x)
#   = - int_x^inf (theta(t) - t)(1 + log t)/(t^2 log^2 t) dt
# Because theta(t) - t < 0 on [x, 10^19], -(theta(t) - t) = t - theta(t) > 0,
# and int_x^{10^19} c * sqrt(t) * (1 + log t) / (t^2 log^2 t) dt:
# Since (1 + log t) / log^2 t is strictly decreasing for t > 1, we can bound (1 + log t)/log^2 t
# or integrate exactly: int t^(-3/2) (1/log t + 1/log^2 t) dt!
# Better yet: since 1/log t + 1/log^2 t <= (1 + log x) / log^2 x for all t >= x,
#   int_x^{X_19} c * t^(-3/2) (1 + log t)/log^2 t dt <= 2 * c * ((1 + log x) / log^2 x) * (1/sqrt(x) - 1/sqrt(X_19))!
def int_broadbent(x_low, x_high):
    l_low = mp.log(x_low)
    factor = (1 + l_low) / (l_low**2)
    return 2 * c_broadbent * factor * (1 / mp.sqrt(x_low) - 1 / mp.sqrt(x_high))

int_pn_19 = int_broadbent(p_n, X_19)
print(f"Integral on [p_n, 10^19] via Broadbent (3.21): {mp.nstr(int_pn_19, 10)}")

# Total exponent at x = p_n:
log_pn = mp.log(p_n)
delta_max_pn = c_broadbent / mp.sqrt(p_n)
R_nonlin_pn = -delta_max_pn / log_pn - mp.log(1 + mp.log(1 - delta_max_pn) / log_pn)
prime_power_tail_pn = mp.mpf('1.02') / ((p_n - 1) * log_pn)
tail_t_pn = 2 / p_n

total_exp_pn = tail_t_pn + prime_power_tail_pn + R_nonlin_pn + int_pn_19 + int_19_B + C1_segments
print(f"\nTotal upper bound exponent at p_n = 29,996,208,012,611: {mp.nstr(total_exp_pn, 10)}")
print(f"(Compare Morrill & Platt 2021 exponent ~ 9.48e-7: ours is {float(mp.mpf('9.48e-7')/total_exp_pn):.1f}x smaller!)")

print("\nTesting t-free Robin inequality for t = 20 .. 28:")
for t in range(20, 29):
    z_log = mp.log(mp.zeta(t))
    ratio_pn = mp.exp(total_exp_pn) / mp.zeta(t)
    print(f"t={t:2d}: log(zeta(t)) = {mp.nstr(z_log, 8):>12s} | bound at p_n = {mp.nstr(ratio_pn, 14)} (<1: {ratio_pn < 1})")
