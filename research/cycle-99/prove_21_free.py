import mpmath as mp

mp.mp.dps = 50

p_n = mp.mpf(29996208012611)
B = mp.mpf('2.169e25')
C1 = mp.mpf('2.645e-9')

def g_B_new(x, t):
    """
    Rigorous upper bound for R_t(p_n#) * exp(-gamma) on 5000 <= p_n <= B,
    combining:
      1. Exact boundary-jump cancellation between Rosser-Schoenfeld (4.20) and log(theta(p_n))
      2. Buthe (2016) Eq. (7.4): |theta(x) - x| <= sqrt(x)*log(x)*(log(x) - 2) / (8*pi) for 5000 <= x <= B
      3. Morrill & Platt (2021) Lemma 7: C1 <= 2.645e-9
      4. Morrill & Platt (2021) Lemma 9: prod_{p > p_n} (1 - p^-t)^-1 <= exp(2 / p_n)
    """
    log_x = mp.log(x)
    log_B = mp.log(B)
    sqrt_x = mp.sqrt(x)
    sqrt_B = mp.sqrt(B)
    
    # By Buthe (2016) Eq. (7.4), |Delta(x)| = |theta(x) - x|/x <= log_x*(log_x - 2) / (8*pi*sqrt_x)
    delta_max = log_x * (log_x - 2) / (8 * mp.pi * sqrt_x)
    # Worst-case value of h(Delta) = Delta/log_x - log(1 + log(1 + Delta)/log_x) on [-delta_max, delta_max]
    # Since h''(Delta) > 0 and h(-delta_max) > h(+delta_max), the global maximum on [-delta_max, delta_max] is at -delta_max:
    R_nonlin_max = -delta_max / log_x - mp.log(1 + mp.log(1 - delta_max) / log_x)
    
    # Integral of |theta(u) - u|(1 + log u)/(u^2 log^2 u) du on [x, B] using Buthe (7.4):
    # Integrand <= (log u - 2)(1 + log u) / (8*pi * u^(3/2) * log u)
    #            = (log u - 1 - 2/log u) / (8*pi * u^(3/2)) < (log u - 1) / (8*pi * u^(3/2))
    # Exact antiderivative of (log u - 1) / (8*pi * u^(3/2)) is -(log u + 1) / (4*pi * sqrt(u))
    int_x_B = ((log_x + 1) * sqrt_B - (log_B + 1) * sqrt_x) / (4 * mp.pi * sqrt_x * sqrt_B)
    
    # Prime power tail sum_{p > x} sum_{m >= 2} 1/(m p^m) <= 1.02 / ((x - 1) * log_x) (Dusart 2018)
    prime_power_tail = mp.mpf('1.02') / ((x - 1) * log_x)
    
    # Tail product prod_{p > x} (1 - p^-t)^-1 <= exp(2 / x) (Lemma 9 of MP2021)
    tail_t = 2 / x
    
    exponent = tail_t + prime_power_tail + R_nonlin_max + C1 + int_x_B
    return mp.exp(exponent) / mp.zeta(t)

def g_inf_new(x, t):
    """
    Rigorous upper bound for R_t(p_n#) * exp(-gamma) on p_n >= B,
    combining:
      1. Exact boundary-jump cancellation with MP2021 Lemma 6 (|Delta(x)| <= 1.405e-10)
      2. MP2021 Lemma 7: int_x^inf <= int_B^inf <= C1 = 2.645e-9
    """
    log_x = mp.log(x)
    delta_max = mp.mpf('1.405e-10')
    R_nonlin_max = -delta_max / log_x - mp.log(1 + mp.log(1 - delta_max) / log_x)
    prime_power_tail = mp.mpf('1.02') / ((x - 1) * log_x)
    tail_t = 2 / x
    exponent = tail_t + prime_power_tail + R_nonlin_max + C1
    return mp.exp(exponent) / mp.zeta(t)

for t in [20, 21, 22]:
    gb = g_B_new(p_n, t)
    ginf = g_inf_new(B, t)
    print(f"t={t:2d}: g_B_new(p_n; {t}) = {mp.nstr(gb, 15)} (<1: {gb < 1}) | g_inf_new(B; {t}) = {mp.nstr(ginf, 15)} (<1: {ginf < 1})")
    if gb < 1:
        print(f"      Margin 1 - g_B_new   = {mp.nstr(1 - gb, 8)}")
        print(f"      Margin 1 - g_inf_new = {mp.nstr(1 - ginf, 8)}")
