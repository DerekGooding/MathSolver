import math
import sys

def H_bound(n):
    # Standard evaluation
    return sum(1.0/k for k in range(1, n+1))

def sigma_standard(n):
    total = 0
    for i in range(1, int(math.sqrt(n)) + 1):
        if n % i == 0:
            total += i
            if i * i != n:
                total += n // i
    return total

def run_nonstandard_demonstrator():
    print("=== CONCEPTUAL NONSTANDARD MODEL DEMONSTRATOR ===")
    print("Goal: Demonstrate the difference between finite standard verification and a nonstandard internal counterexample.\n")
    
    print("--- 1. Standard Initial Segment Verification ---")
    limit = 1000
    for n in range(1, limit + 1):
        s_n = sigma_standard(n)
        h_n = H_bound(n)
        lagarias_bound = h_n + math.exp(h_n) * math.log(h_n)
        
        if s_n > lagarias_bound:
            print(f"STANDARD COUNTEREXAMPLE FOUND AT N={n}")
            return
    print(f"Verified Lagarias inequality for all standard integers 1 <= n <= {limit}.")
    print("No standard counterexample exists in this range.\n")
    
    print("--- 2. Conceptualizing the Nonstandard Integer 'c' ---")
    print("Assume M is a nonstandard model of PA. M contains the standard integers {1, 2, 3...},")
    print("plus nonstandard elements c > n for all standard n.")
    
    # We symbolically represent a nonstandard integer 'c'
    print("\nLet c = [omega_M] (a nonstandard integer).")
    print("To the standard universe, c is not a finite integer. We cannot run a Python 'for' loop up to c.")
    print("Inside M, c behaves like a finite integer. It has a prime factorization, and sigma_M(c) is defined.")
    
    print("\n--- 3. Internal Violation ---")
    print("Suppose M |= (sigma(c) > H_c + e^{H_c} log H_c).")
    print("This means INSIDE the model M, the algorithm computing sigma(c) yields a value exceeding the bound.")
    print("Does this contradict our Python loop?")
    print("NO. Our Python loop only checked standard integers. 'c' is strictly greater than any integer our Python loop could ever reach in finite time.")
    
    print("\n--- 4. Metamathematical Conclusion ---")
    print("Finite computational verification (like the loop above) can NEVER rule out the existence of a nonstandard counterexample.")
    print("Therefore, proving that ZFC cannot prove RH is NOT equivalent to finding a number in Python.")
    print("It requires a logical consistency proof constructing (or proving the existence of) M.")
    print("STATUS: EXECUTED (Conceptual Demonstrator)")

if __name__ == "__main__":
    run_nonstandard_demonstrator()
