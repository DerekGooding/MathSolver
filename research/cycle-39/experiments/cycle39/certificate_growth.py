import math
import sys
import time

def compute_sigma(n):
    total = 0
    for i in range(1, int(math.sqrt(n)) + 1):
        if n % i == 0:
            total += i
            if i * i != n:
                total += n // i
    return total

def run_certificate_experiment():
    print("=== AUTOMATED PROVING & CERTIFICATE GROWTH EXPERIMENT ===")
    print("Goal: Measure the bit-complexity of verifying the Lagarias inequality for finite N.\n")
    
    test_values = [10, 100, 1000, 10000, 100000]
    
    print(f"{'N':<10} | {'sigma(N) bits':<15} | {'Verification Time (s)':<25} | {'Result'}")
    print("-" * 75)
    
    for n in test_values:
        start_time = time.perf_counter()
        
        # We measure the computational complexity of the certificate
        # 1. Compute sigma(N)
        s_n = compute_sigma(n)
        s_n_bits = s_n.bit_length()
        
        # 2. Compute H_n (using float approximation for speed in this demo,
        # but a formal certificate would use exact rationals).
        h_n = sum(1.0/k for k in range(1, n+1))
        
        # 3. Check Lagarias
        lagarias_bound = h_n + math.exp(h_n) * math.log(h_n)
        is_valid = s_n <= lagarias_bound
        
        end_time = time.perf_counter()
        
        runtime = end_time - start_time
        
        print(f"{n:<10} | {s_n_bits:<15} | {runtime:<25.6f} | {'PASS' if is_valid else 'FAIL'}")
        
    print("-" * 75)
    print("\nMETAMATHEMATICAL INTERPRETATION:")
    print("The size of the arithmetic certificate (bits) to verify RH_N grows very slowly (polynomially).")
    print("However, verifying a billion integers provides ZERO proof length toward the infinite theorem.")
    print("Proof complexity of the universal statement FORALL n P(n) is decoupled from the computational complexity of P(n).")
    print("STATUS: EXECUTED")

if __name__ == "__main__":
    run_certificate_experiment()
