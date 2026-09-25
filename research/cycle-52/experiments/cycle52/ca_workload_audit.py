import math
from scipy.optimize import root_scalar
import numpy as np

def f(x):
    return math.log(1 + 1/x) / math.log(x)

def find_threshold(p, k):
    # E(p,k) = log(1 + 1 / (p + p^2 + ... + p^k)) / log(p)
    geom_sum = sum(p**i for i in range(1, k+1))
    target = math.log(1 + 1/geom_sum) / math.log(p)
    
    # f(x) is monotonically decreasing. f(2) = log(1.5)/log(2) approx 0.584
    # As x -> infinity, f(x) -> 0.
    def obj(x):
        return f(x) - target
        
    try:
        # Bracket search
        a, b = 2.0, 3.0
        while obj(b) > 0:
            a = b
            b *= 2.0
            
        res = root_scalar(obj, bracket=[a, b], method='brentq', xtol=1e-12)
        return res.root
    except ValueError:
        return None

def main():
    X_max = 50000.0
    events = []
    
    # Generate events
    for p in range(2, int(X_max * 1.5)):
        # Check if p is prime
        is_prime = True
        for d in range(2, int(math.isqrt(p)) + 1):
            if p % d == 0:
                is_prime = False
                break
        if not is_prime:
            continue
            
        # For each prime, find k thresholds
        k = 1
        while True:
            x_pk = find_threshold(p, k)
            if x_pk is None or x_pk > X_max:
                break
            events.append((x_pk, p, k, math.log(p)))
            k += 1

    # Sort events by threshold x
    events.sort(key=lambda item: item[0])
    
    print(f"Total events found up to X = {X_max}: {len(events)}")
    
    # Calculate Phi_CA and D_CA
    phi = 0.0
    
    # Also calculate psi(X)
    def psi(x):
        res = 0.0
        for p in range(2, int(x)+1):
            is_prime = True
            for d in range(2, int(math.isqrt(p)) + 1):
                if p % d == 0:
                    is_prime = False
                    break
            if is_prime:
                k_max = int(math.log(x) / math.log(p))
                res += k_max * math.log(p)
        return res

    # Verify normal form at a few points
    check_points = [100, 500, 1000, 5000, 10000, 20000, 50000]
    idx = 0
    
    print(f"{'X':<10} | {'Phi_CA(X)':<15} | {'D_CA(X)':<15} | {'X - psi(X) - (sqrt(2)-1)sqrt(X)':<35} | {'Error':<15}")
    print("-" * 100)
    
    for pt in check_points:
        while idx < len(events) and events[idx][0] <= pt:
            phi += events[idx][3]
            idx += 1
            
        D_ca = pt - phi
        psi_val = psi(pt)
        normal_form = pt - psi_val - (math.sqrt(2)-1)*math.sqrt(pt)
        error = D_ca - normal_form
        
        print(f"{pt:<10} | {phi:<15.5f} | {D_ca:<15.5f} | {normal_form:<35.5f} | {error:<15.5f}")

if __name__ == "__main__":
    main()
