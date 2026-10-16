import mpmath as mp
from sympy import primerange

mp.mp.dps = 40

primes = list(primerange(2, 200000))
gamma_const = mp.euler
# Meissel-Mertens constant M = gamma + sum_p (log(1 - 1/p) + 1/p)
# Wait: let's verify the exact finite identity for sum_{p <= x1} -log(1 - 1/p) - gamma - log(log(x1))
# Recall:
#   sum_{p <= x1} 1/p = int_{2^-}^{x1} d(theta(t)) / (t log t)
#                     = theta(x1)/(x1 log x1) + int_2^{x1} theta(t) (1 + log t)/(t^2 log^2 t) dt
#   And int_2^{x1} t (1 + log t)/(t^2 log^2 t) dt = [-1/log t + log(log t)]_2^{x1}
#   Wait: d/dt (log(log t) - 1/log t) = 1/(t log t) + 1/(t log^2 t) = (1 + log t)/(t log^2 t)!
#   Yes! Because:
#     int_{2^-}^{x1} t d(1/(t log t)) = [t / (t log t)]_2^{x1} - int_2^{x1} dt / (t log t)
#                                     = 1/log(x1) - 1/log(2) - (log(log(x1)) - log(log(2)))!
#   So by Riemann-Stieltjes integration by parts:
#     sum_{p <= x1} 1/p - log(log(x1)) - M = (theta(x1) - x1)/(x1 log x1) - int_{x1}^inf (theta(t) - t)(1 + log t)/(t^2 log^2 t) dt
#    IS EXACT!

def F_threshold(p, k):
    p_mp = mp.mpf(p)
    num = p_mp**(k + 1) - 1
    den = p_mp * (p_mp**k - 1)
    return mp.log(num / den) / mp.log(p_mp)

# Test the Master Identity decomposition at several CA numbers
print("Testing Exact Master Identity Cancellation of (theta(x1) - x1)/(x1 log x1):")
print(f"{'x1':>8s} | {'exact log G':>14s} | {'CA_denom_shift':>14s} | {'CA_trunc_Pi2':>14s} | {'Mert_tail_comb':>14s} | {'R_nonlin':>14s} | {'Residual':>12s}")
print("-" * 106)

for x1 in [101, 503, 1009, 5003, 10007, 50021]:
    eps = F_threshold(x1, 1)
    x1_mp = mp.mpf(x1)
    
    theta_x1 = mp.mpf(0)
    higher_theta = mp.mpf(0)
    log_Pi1 = mp.mpf(0)
    log_Pi2 = mp.mpf(0)
    
    for p in primes:
        if p > x1:
            break
        p_mp = mp.mpf(p)
        rhs = (p_mp**(1 + eps) - 1) / (p_mp * (p_mp**eps - 1))
        k = int(mp.floor(mp.log(rhs) / mp.log(p_mp)))
        if k >= 1:
            theta_x1 += mp.log(p_mp)
            if k >= 2:
                higher_theta += (k - 1) * mp.log(p_mp)
            log_Pi1 += -mp.log(1 - 1 / p_mp)
            log_Pi2 += mp.log(1 - 1 / p_mp**(k + 1))
            
    log_n = theta_x1 + higher_theta
    exact_log_G = log_Pi1 + log_Pi2 - gamma_const - mp.log(mp.log(log_n))
    
    # Master Identity components:
    Delta = (log_n - x1_mp) / x1_mp
    # Notice Delta = (theta_x1 - x1)/x1 + higher_theta/x1
    ca_denom_shift = -higher_theta / (x1_mp * mp.log(x1_mp))
    ca_trunc_Pi2 = log_Pi2
    # Mertens tail combination = (log_Pi1 - gamma - log(log(x1))) - (theta(x1) - x1)/(x1 log x1)
    mert_tail_comb = (log_Pi1 - gamma_const - mp.log(mp.log(x1_mp))) - (theta_x1 - x1_mp) / (x1_mp * mp.log(x1_mp))
    R_nonlin = Delta / mp.log(x1_mp) - mp.log(1 + mp.log(1 + Delta) / mp.log(x1_mp))
    
    reconstructed = ca_denom_shift + ca_trunc_Pi2 + mert_tail_comb + R_nonlin
    residual = abs(exact_log_G - reconstructed)
    
    scale = mp.sqrt(x1_mp) * mp.log(x1_mp)
    print(f"{x1:8d} | {float(exact_log_G*scale):+14.8f} | {float(ca_denom_shift*scale):+14.8f} | {float(ca_trunc_Pi2*scale):+14.8f} | {float(mert_tail_comb*scale):+14.8f} | {float(R_nonlin*scale):+14.8f} | {float(residual):12.2e}")
