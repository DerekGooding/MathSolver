import math
import mpmath as mp
from sympy import primerange, isprime

mp.mp.dps = 50

def compute_ca_exponent(p, eps):
    """
    For a prime p and parameter eps > 0, returns the exact CA exponent k_p(eps):
    Incrementing exponent from k-1 to k multiplies sigma(n)/n^(1+eps) by
      (p^(k+1) - 1) / ((p^k - 1) * p^(1+eps)) >= 1
    <=> p + (p - 1)/(p^k - 1) >= p^(1+eps)
    <=> p^k - 1 <= (p - 1) / (p * (p^eps - 1))
    <=> p^k <= (p^(1+eps) - 1) / (p * (p^eps - 1))
    <=> k_p(eps) = floor( log((p^(1+eps) - 1) / (p * (p^eps - 1))) / log(p) )
    """
    p_mp = mp.mpf(p)
    eps_mp = mp.mpf(eps)
    rhs = (p_mp**(1 + eps_mp) - 1) / (p_mp * (p_mp**eps_mp - 1))
    k = int(mp.floor(mp.log(rhs) / mp.log(p_mp)))
    return k

def F_threshold(p, k):
    """Threshold epsilon(p, k) where exponent of p jumps from k-1 to k."""
    p_mp = mp.mpf(p)
    num = p_mp**(k + 1) - 1
    den = p_mp * (p_mp**k - 1)
    return mp.log(num / den) / mp.log(p_mp)

primes = list(primerange(2, 200000))

# Verify the exact equivalence of compute_ca_exponent and F_threshold
for p in [2, 3, 5, 7, 11]:
    for k in range(1, 5):
        eps_k = F_threshold(p, k)
        k_above = compute_ca_exponent(p, eps_k + mp.mpf('1e-20'))
        k_below = compute_ca_exponent(p, eps_k - mp.mpf('1e-20'))
        assert k_above == k - 1 and k_below == k, f"Mismatch at p={p}, k={k}: {k_above}, {k_below}"

print("Exact algebraic equivalence of F(p,k) >= eps and closed-form k_p(eps) VERIFIED.")

# Now let's generate all CA numbers up to eps corresponding to x = 100000
# A CA jump occurs whenever eps crosses F(p, k).
events = []
for p in primes:
    if p > 50000:
        break
    k = 1
    while True:
        eps_val = F_threshold(p, k)
        if eps_val < F_threshold(50000, 1):
            break
        events.append((eps_val, p, k))
        k += 1

events.sort(key=lambda item: item[0], reverse=True)
print(f"Total CA transition events down to x=50,000: {len(events)}")

# Track log(n), log(sigma(n)/n), and Robin ratio G(n) = (sigma(n)/n) / (e^gamma * log(log(n)))
gamma_const = mp.euler
e_gamma = mp.exp(gamma_const)

log_n = mp.mpf(0)
log_sigma_over_n = mp.mpf(0)
exponents = {}

ca_records = []
for idx, (eps_val, p, k) in enumerate(events):
    old_k = exponents.get(p, 0)
    assert k == old_k + 1
    exponents[p] = k
    p_mp = mp.mpf(p)
    log_n += mp.log(p_mp)
    # sigma(p^k)/p^k = (p^(k+1)-1)/(p^k*(p-1))
    # ratio of new to old is (p^(k+1)-1) / (p * (p^k - 1))
    log_sigma_over_n += mp.log((p_mp**(k + 1) - 1) / (p_mp * (p_mp**k - 1)))
    
    if log_n > 1:
        lln = mp.log(log_n)
        if lln > 0:
            log_G = log_sigma_over_n - gamma_const - mp.log(lln)
            G_val = mp.exp(log_G)
        else:
            log_G = mp.mpf('nan')
            G_val = mp.mpf('nan')
    else:
        log_G = mp.mpf('nan')
        G_val = mp.mpf('nan')
        
    if idx < 25 or idx in [50, 100, 500, 1000, 2500, 5000]:
        n_str = str(int(mp.nint(mp.exp(log_n)))) if log_n < 30 else f"exp({float(log_n):.2f})"
        print(f"Step {idx+1:4d}: +p={p:5d} (k={k:2d}) | n={n_str:>14s} | G(n)={float(G_val):.8f} | log G(n)={float(log_G):+.8f}")
    ca_records.append((idx + 1, float(eps_val), p, k, float(log_n), float(log_G), float(G_val)))

# Find last CA number where G(n) >= 1
violations = [r for r in ca_records if not math.isnan(r[6]) and r[6] >= 1.0]
print(f"\nLast CA violation of Robin's inequality: Step {violations[-1][0]}, log(n)={violations[-1][4]:.6f}, n={round(math.exp(violations[-1][4]))}, G(n)={violations[-1][6]:.8f}")
after_last = ca_records[violations[-1][0]]
print(f"Immediately following CA number: Step {after_last[0]}, log(n)={after_last[4]:.6f}, n={round(math.exp(after_last[4]))}, G(n)={after_last[6]:.8f}")
