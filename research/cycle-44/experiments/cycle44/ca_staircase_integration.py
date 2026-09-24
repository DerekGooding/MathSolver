import math
import time
from decimal import Decimal, getcontext

getcontext().prec = 150

def is_prime(n):
    if n < 2: return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0: return False
    return True

def generate_primes(limit):
    return [p for p in range(2, limit) if is_prime(p)]

def CA_critical_epsilon(p, k):
    P = Decimal(p)
    num = P**(k+1) - 1
    den = P**k - 1
    val = (num / den).ln() / P.ln()
    return val - Decimal(1)

def x_q(q, eps):
    Q = Decimal(q)
    num = Q**(Decimal(1) + eps) - 1
    den = Q**eps - 1
    return (num / den).ln() / Q.ln()

def run_experiment():
    print("STATUS: EXECUTED\n")
    print("Experiment: CA Staircase Integration and F_k Asymptotic")
    print("Code path: experiments/cycle44/ca_staircase_integration.py\n")
    
    start = time.time()
    
    primes = generate_primes(3000)
    epsilons = []
    
    for p in primes:
        for k in range(1, 20):
            eps = CA_critical_epsilon(p, k)
            epsilons.append((eps, p, k))
            
    epsilons.sort(key=lambda x: x[0], reverse=True)
    
    exponents = {p: 0 for p in primes}
    
    print(f"{'p_k':<5} | {'k_idx':<6} | {'F_k':<12} | {'F_k/theta':<12} | {'F_k/(P/lnP)':<15} | {'log n_k':<12} | {'psi(P_k)':<12}")
    print("-" * 95)
    
    for i in range(500):
        eps, p, k = epsilons[i]
        exponents[p] += 1
        
        active_primes = [q for q, a in exponents.items() if a > 0]
        p_k = max(active_primes) if active_primes else 2
        
        F_total = Decimal(0)
        theta_total = Decimal(0)
        log_n = Decimal(0)
        psi_P = Decimal(0)
        
        for q in active_primes:
            x_val = x_q(q, eps)
            frac = x_val - x_val.to_integral_value(rounding='ROUND_FLOOR')
            if abs(frac - Decimal(1)) < Decimal('1e-140'):
                frac = Decimal(0)
            
            F_total += frac * Decimal(q).ln()
            theta_total += Decimal(q).ln()
            log_n += Decimal(exponents[q]) * Decimal(q).ln()
            
            # compute psi(P_k) just using primes in active list
            # wait, psi(P_k) is sum_{q <= p_k} floor(log P_k / log q) * log q
            k_max = int(math.floor(math.log(p_k) / math.log(q)))
            psi_P += Decimal(k_max) * Decimal(q).ln()
            
        if (i+1) % 25 == 0 or i == 0 or i == 499:
            ratio_theta = float(F_total / theta_total) if theta_total > 0 else 0
            # asymptotic P/lnP
            P_lnP = float(p_k) / math.log(float(p_k)) if p_k > 1 else 0
            ratio_P_lnP = float(F_total) / P_lnP if P_lnP > 0 else 0
            
            print(f"{p_k:<5} | {i+1:<6} | {float(F_total):<12.5f} | {ratio_theta:<12.5f} | {ratio_P_lnP:<15.5f} | {float(log_n):<12.5f} | {float(psi_P):<12.5f}")

    print(f"\nRuntime: {time.time()-start:.4f} seconds")

if __name__ == "__main__":
    run_experiment()
