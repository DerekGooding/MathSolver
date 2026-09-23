import math
import sys

def sum_of_divisors(n):
    total = 0
    for i in range(1, int(math.isqrt(n)) + 1):
        if n % i == 0:
            total += i
            if i != n // i:
                total += n // i
    return total

def harmonic_number(n):
    return sum(1.0 / i for i in range(1, n + 1))

def check_lagarias_instance(n):
    """
    Checks the Lagarias criterion for a single n:
    sigma(n) <= H_n + exp(H_n) * log(H_n)
    Strict inequality for n > 1.
    """
    if n == 1:
        sigma_1 = 1
        H_1 = 1.0
        rhs = H_1 + math.exp(H_1) * math.log(H_1) # 1 + e*0 = 1
        return sigma_1 <= rhs, sigma_1, rhs
        
    sigma_n = sum_of_divisors(n)
    H_n = harmonic_number(n)
    rhs = H_n + math.exp(H_n) * math.log(H_n)
    
    return sigma_n < rhs, sigma_n, rhs

def run_proof_search_demonstrator(max_n):
    print(f"=== PI_1 BOUNDED PREDICATE VERIFICATION DEMONSTRATOR ===")
    print(f"Testing Lagarias criterion up to n = {max_n}")
    
    for n in range(1, max_n + 1):
        is_valid, lhs, rhs = check_lagarias_instance(n)
        if not is_valid:
            print(f"\n[!] COUNTEREXAMPLE FOUND AT n = {n}")
            print(f"LHS (sigma) = {lhs}")
            print(f"RHS (bound) = {rhs}")
            print("ZFC verifies this finite computation. Therefore ZFC |- ¬RH.")
            sys.exit(0)
            
        if n % 1000 == 0 or n == 1:
            print(f"Verified instance n = {n} | {lhs} <= {rhs:.4f}")
            
    print(f"\nNo counterexample found up to n = {max_n}.")
    print("If RH is false, a finite 'n' exists. ZFC can evaluate the bounded predicate for any standard finite 'n'.")
    print("Therefore, if RH is FALSE, ZFC proves ¬RH. (Assuming ZFC is arithmetically sound).")

if __name__ == "__main__":
    run_proof_search_demonstrator(5000)
