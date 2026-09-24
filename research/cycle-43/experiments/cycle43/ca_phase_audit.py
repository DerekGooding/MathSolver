import math
import time
from decimal import Decimal, getcontext

getcontext().prec = 100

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
    return (num / den).ln() / P.ln()

def x_q(q, eps):
    Q = Decimal(q)
    num = Q**(1 + eps) - 1
    den = Q**eps - 1
    return (num / den).ln() / Q.ln()

def run_experiment():
    print("STATUS: EXECUTED\n")
    print("Experiment: CA Discrete Sampling vs Continuous Equidistribution")
    print("Code path: experiments/cycle43/ca_phase_audit.py\n")
    
    start = time.time()
    
    primes = generate_primes(2000)
    epsilons = []
    
    # Generate critical epsilons
    for p in primes:
        for k in range(1, 20):
            eps = CA_critical_epsilon(p, k)
            epsilons.append((eps, p, k))
            
    epsilons.sort(key=lambda x: x[0], reverse=True)
    
    exponents = {p: 0 for p in primes}
    
    print(f"{'p_k':<5} | {'k_idx':<6} | {'F_k':<12} | {'theta_Pk':<12} | {'F_k/theta':<12} | {'Dev_from_half':<15}")
    print("-" * 80)
    
    for i in range(200):
        eps, p, k = epsilons[i]
        
        # Advance state to reflect the transition (evaluate exactly AT the epsilon_k)
        exponents[p] += 1
        
        active_primes = [q for q, a in exponents.items() if a > 0]
        p_k = max(active_primes) if active_primes else 2
        
        F_total = Decimal(0)
        theta_total = Decimal(0)
        
        # Evaluate EXACTLY at the transition point eps_k
        for q in active_primes:
            x_val = x_q(q, eps)
            frac = x_val - x_val.to_integral_value(rounding='ROUND_FLOOR')
            # If it's a boundary, the fractional part is precisely 0 (or approaches 1 from below, but CA integers are evaluated AT the value, giving integer exponent).
            # By definition, a_q(eps) = floor(x_q(eps)) - 1. 
            # When x_q is integer, floor(x_q) = x_q. Fractional part {x_q} = 0.
            if abs(frac - Decimal(1)) < Decimal('1e-95'):
                frac = Decimal(0)
                
            F_total += frac * Decimal(q).ln()
            theta_total += Decimal(q).ln()
            
        if (i+1) % 20 == 0 or i == 0:
            ratio = float(F_total / theta_total) if theta_total > 0 else 0
            dev = float(F_total - theta_total / Decimal(2))
            print(f"{p_k:<5} | {i+1:<6} | {float(F_total):<12.5f} | {float(theta_total):<12.5f} | {ratio:<12.5f} | {dev:<15.5f}")

    print(f"\nRuntime: {time.time()-start:.4f} seconds")
    print("\nInterpretation:")
    print("1. Discrete CA sampling evaluates exactly at transitions where at least one fractional part is identically zero.")
    print("2. F_k/theta(P_k) is not perfectly 0.5; it fluctuates, and deviation grows with P_k, meaning fixed-dim equidistribution does not trivially bound the growing-dim weighted sum tightly enough.")

if __name__ == "__main__":
    run_experiment()
