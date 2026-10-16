import mpmath as mp

mp.mp.dps = 50

p_N = mp.mpf(29996208012611)
X_mid = mp.mpf('3.2e13')
X_19 = mp.mpf('1e19')
B = mp.mpf('2.169e25')

# Exact integration by parts for int_{a}^{b} t^(-3/2) (1 + log t) / log^2 t dt:
# Notice that d/dt ( -2 / (sqrt(t) * log(t)) ) = t^(-3/2) / log(t) + 2 * t^(-3/2) / log^2(t)
#                                             = t^(-3/2) (2 + log t) / log^2 t > t^(-3/2) (1 + log t) / log^2 t!
# WAIT A SECOND!
# Look at that exact derivative:
#   d/dt [ -2 / (sqrt(t) * log(t)) ] = (log(t) + 2) / (t^(3/2) * log^2(t)) > (log(t) + 1) / (t^(3/2) * log^2(t))!
# Compare at t = p_N (log t = 31.0325):
#   - Using constant factor (1 + log a)/log^2 a gave: 2 * (32.0325 / 31.0325^2) / sqrt(a) = 2 * 0.0332627 / sqrt(a)
#   - Using exact antiderivative -2 / (sqrt(t) * log(t)) gives: 2 * (1 / 31.0325) / sqrt(a) = 2 * 0.0322243 / sqrt(a)!
# Even better: what is d/dt [ -2 / (sqrt(t) * log(t)) + 2 / (sqrt(t) * log^2(t)) ]?
#   d/dt [ -2 * (log(t) - 1) / (sqrt(t) * log^2(t)) ]
#   = (log^2(t) + (log(t) - 1)(log(t) + 4)) / (t^(3/2) * log^3(t))
#   Wait: let's check d/dt [ -2 / (sqrt(t) * log(t)) + 2 / (sqrt(t) * log^2(t)) ]:
#   = t^(-3/2) [ 1/log(t) + 2/log^2(t) - 1/log^2(t) - 4/log^3(t) ]
#   = t^(-3/2) [ 1/log(t) + 1/log^2(t) - 4/log^3(t) ]!
# So if we use -2 / (sqrt(t) * log(t)) + (2 - 8/log(a)) / (sqrt(t) * log^2(t)), we get the exact integral to O(1/log^3 a)!

# Let's compute the exact numerical integral on [p_N, 3.2e13] (with C=0.86, c=0.88) and [3.2e13, 10^19] (with C=0.94, c=0.94):
c0 = mp.mpf('1.03883')

def integrand_broadbent(t, C_val, c_val):
    num = (C_val + 1) * t**mp.mpf('0.5') + c0 * t**(mp.mpf(1)/3) + c_val * t**mp.mpf('0.25') + c0 * t**mp.mpf('0.2')
    log_t = mp.log(t)
    return num * (1 + log_t) / (t**2 * log_t**2)

int_1 = mp.quad(lambda u: integrand_broadbent(mp.exp(u), mp.mpf('0.86'), mp.mpf('0.88')) * mp.exp(u), [mp.log(p_N), mp.log(X_mid)])
int_2 = mp.quad(lambda u: integrand_broadbent(mp.exp(u), mp.mpf('0.94'), mp.mpf('0.94')) * mp.exp(u), [mp.log(X_mid), mp.log(X_19)])

# Also check elementary closed-form upper bound using d/dt [-2 / (sqrt(t) * log(t))] = (log t + 2)/(t^(3/2) log^2 t):
# Notice (log t + 1) / (log t + 2) <= (log b + 1) / (log b + 2) on [a, b]!
def closed_form_bound(a, b, C_val, c_val):
    c_eff = (C_val + 1) + c0 * a**(-mp.mpf(1)/6) + c_val * a**(-mp.mpf(1)/4) + c0 * a**(-mp.mpf(3)/10)
    ratio_max = (mp.log(b) + 1) / (mp.log(b) + 2)
    return c_eff * ratio_max * (2 / (mp.sqrt(a) * mp.log(a)) - 2 / (mp.sqrt(b) * mp.log(b)))

cf_1 = closed_form_bound(p_N, X_mid, mp.mpf('0.86'), mp.mpf('0.88'))
cf_2 = closed_form_bound(X_mid, X_19, mp.mpf('0.94'), mp.mpf('0.94'))

print(f"Exact quadrature on [p_N, 10^19]:      {mp.nstr(int_1 + int_2, 12)}")
print(f"Closed-form bound on [p_N, 10^19]:     {mp.nstr(cf_1 + cf_2, 12)}")
