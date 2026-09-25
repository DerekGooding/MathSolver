import math
import numpy as np
from collections import defaultdict

def compute_liouville(N):
    # compute lambda(n) up to N
    lmbda = np.ones(N + 1, dtype=int)
    is_prime = np.ones(N + 1, dtype=bool)
    is_prime[0:2] = False
    
    for p in range(2, int(N**0.5) + 1):
        if is_prime[p]:
            is_prime[p*p:N+1:p] = False
            
    primes = [p for p, p_is in enumerate(is_prime) if p_is]
    
    # Fully multiplicative: lambda(p) = -1
    for p in primes:
        multiple = p
        while multiple <= N:
            for i in range(multiple, N + 1, multiple):
                lmbda[i] *= -1
            multiple *= p
            
    return lmbda

def compute_block_complexity(seq, k):
    """Count number of unique subwords of length k."""
    seen = set()
    for i in range(1, len(seq) - k + 1):
        word = tuple(seq[i:i+k])
        seen.add(word)
    return len(seen)

def main():
    N = 100000
    print(f"Generating Liouville sequence up to N = {N}...")
    lmbda = compute_liouville(N)
    
    # Create an artificial RH-violating oscillation wave
    # gamma = 14.134725 (first zero of zeta)
    # We create a multiplicative fake sequence that forces an oscillation
    # Let lambda_fake(p) = sign(cos(gamma * log(p)))
    # We extend it multiplicatively
    
    gamma = 14.134725
    lmbda_fake = np.ones(N + 1, dtype=int)
    
    is_prime = np.ones(N + 1, dtype=bool)
    is_prime[0:2] = False
    for p in range(2, int(N**0.5) + 1):
        if is_prime[p]:
            is_prime[p*p:N+1:p] = False
    primes = [p for p, is_p in enumerate(is_prime) if is_p]
    
    # Prime values
    p_vals = {}
    for p in primes:
        # Evaluate zero-entropy wave
        val = 1 if math.cos(gamma * math.log(p)) >= 0 else -1
        p_vals[p] = val
        
    for p in primes:
        multiple = p
        while multiple <= N:
            for i in range(multiple, N + 1, multiple):
                lmbda_fake[i] *= p_vals[p]
            multiple *= p
            
    # Synthetic RH-violating Liouville sequence
    lmbda_synthetic = lmbda * lmbda_fake
    
    print("-" * 80)
    print(f"{'Sequence':<20} | {'M(N) Partial Sum':<20} | {'Max |M(x)|':<20}")
    print("-" * 80)
    
    sums = {
        "Liouville (True)": lmbda,
        "Fake Wave": lmbda_fake,
        "Synthetic Violation": lmbda_synthetic
    }
    
    for name, seq in sums.items():
        partial = np.cumsum(seq[1:])
        M_N = partial[-1]
        max_M = np.max(np.abs(partial))
        print(f"{name:<20} | {M_N:<20} | {max_M:<20}")
        
    print("\nBlock Complexity (Local Entropy Approximation)")
    print("-" * 80)
    print(f"{'Sequence':<20} | {'k=4':<10} | {'k=8':<10} | {'k=12':<10}")
    print("-" * 80)
    
    for name, seq in sums.items():
        c4 = compute_block_complexity(seq, 4)
        c8 = compute_block_complexity(seq, 8)
        c12 = compute_block_complexity(seq, 12)
        print(f"{name:<20} | {c4:<10} | {c8:<10} | {c12:<10}")

if __name__ == "__main__":
    main()
