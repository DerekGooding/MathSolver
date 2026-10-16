import math
import mpmath as mp
from sympy import primerange

mp.mp.dps = 40

primes = list(primerange(2, 500000))

def F_threshold(p, k):
    p_mp = mp.mpf(p)
    num = p_mp**(k + 1) - 1
    den = p_mp * (p_mp**k - 1)
    return mp.log(num / den) / mp.log(p_mp)

# Precompute Chebyshev theta(x) and psi(x) on prime powers
# Wait: for testing at specific CA parameters eps = F(x, 1) for prime x:
# Let's compute exact log_G(n_eps) and decompose it into:
#   Term 1: log_Pi1(x) - gamma - log(log(x))
#   Term 2: log_Pi2(eps)
#   Term 3: -(log(log(log(n_eps))) - log(log(x)))

gamma_const = mp.euler

# Precompute primes and log(p)
p_arr = primes
log_p_arr = [math.log(p) for p in p_arr]

print(f"{'x (prime)':>10s} | {'exact log G':>13s} | {'Term1 (Mert)':>13s} | {'Term2 (Pi2)':>13s} | {'Term3 (llln)':>13s} | {'Ram -2(sqrt2-1)':>15s} | {'Ratio':>8s}")
print("-" * 102)

for x_target in [101, 503, 1009, 5003, 10007, 25013, 50021, 100003]:
    eps = F_threshold(x_target, 1)
    eps_f = float(eps)
    
    log_n = mp.mpf(0)
    log_Pi1 = mp.mpf(0)
    log_Pi2 = mp.mpf(0)
    
    for p in p_arr:
        if p > x_target:
            break
        p_mp = mp.mpf(p)
        # Compute k_p(eps)
        rhs = (p_mp**(1 + eps) - 1) / (p_mp * (p_mp**eps - 1))
        k = int(mp.floor(mp.log(rhs) / mp.log(p_mp)))
        if k >= 1:
            log_n += k * mp.log(p_mp)
            log_Pi1 += -mp.log(1 - 1 / p_mp)
            log_Pi2 += mp.log(1 - 1 / p_mp**(k + 1))
            
    x_mp = mp.mpf(x_target)
    llx = mp.log(mp.log(x_mp))
    llln = mp.log(mp.log(log_n))
    
    term1 = log_Pi1 - gamma_const - llx
    term2 = log_Pi2
    term3 = -(llln - llx)
    exact_log_G = term1 + term2 + term3
    
    scale = mp.sqrt(x_mp) * mp.log(x_mp)
    ram_term = -2 * (mp.sqrt(2) - 1) / scale
    ratio = exact_log_G / ram_term
    
    # Also print scaled by sqrt(x)*log(x)
    print(f"{x_target:10d} | {float(exact_log_G):+13.8f} | {float(term1*scale):+13.6f} | {float(term2*scale):+13.6f} | {float(term3*scale):+13.6f} | {float(ram_term):+15.8f} | {float(ratio):8.5f}")
