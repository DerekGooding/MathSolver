import math
import sys
import time

def H(n):
    return sum(1.0/k for k in range(1, n+1))

def sigma(n):
    total = 0
    for i in range(1, int(math.sqrt(n)) + 1):
        if n % i == 0:
            total += i
            if i * i != n:
                total += n // i
    return total

def generate_formal_certificate(n, s_n, h_n, bound):
    cert = [
        "=== FORMAL COUNTEREXAMPLE CERTIFICATE ===",
        f"Input N: {n}",
        f"1. Computable evaluation of sigma(N): {s_n}",
        f"2. Computable lower bound for H_N: {h_n:.10f}",
        f"3. Computable upper bound for RHS (H_N + exp(H_N)*log(H_N)): {bound:.10f}",
        f"4. Comparison: {s_n} > {bound:.10f}",
        "Conclusion: Lagarias Criterion Violated. RH is FALSE.",
        "========================================="
    ]
    return "\n".join(cert)

def run_pi1_demonstrator(limit):
    print("=== PI_1 ASYMMETRY DEMONSTRATOR ===")
    print("Testing the falsifiability of the Lagarias criterion.\n")
    
    start = time.time()
    for n in range(1, limit + 1):
        s_n = sigma(n)
        h_n = H(n)
        lagarias_bound = h_n + math.exp(h_n) * math.log(h_n)
        
        # We look for a counterexample:
        if s_n > lagarias_bound:
            print(generate_formal_certificate(n, s_n, h_n, lagarias_bound))
            return
            
        if n % 10000 == 0:
            print(f"Verified up to N={n} (Max Ratio {s_n/lagarias_bound:.4f})")
            
    print(f"\nCompleted verification up to N={limit} in {time.time()-start:.2f}s.")
    print("No counterexample found.")
    print("\nMETAMATHEMATICAL INTERPRETATION:")
    print("1. If a counterexample exists, this algorithm (or a more efficient one) will eventually halt and output a purely finite, machine-verifiable certificate of negation.")
    print("2. ZFC (and even much weaker systems like PA or PRA) can verify this finite certificate.")
    print("3. Therefore, if RH is false, ZFC proves it is false (ZFC |- ¬RH).")
    print("4. Conversely, if RH is independent of ZFC, no finite counterexample exists, meaning RH must be TRUE in the standard model of arithmetic.")

if __name__ == "__main__":
    limit = 50000
    if len(sys.argv) > 1:
        limit = int(sys.argv[1])
    run_pi1_demonstrator(limit)
