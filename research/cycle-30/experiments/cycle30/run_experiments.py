import mpmath
import math
import sys

mpmath.mp.dps = 50

def run_exp1():
    print("=== EXPERIMENT 1: FINITE EULER-FACTOR PERTURBATION ===")
    print("Goal: Test if removing small Euler factors from zeta shifts the non-trivial zeros.")
    
    # 1. Find the first non-trivial zero of zeta
    guess = mpmath.mpc(0.5, 14.13472514)
    rho_1 = mpmath.findroot(mpmath.zeta, guess, solver='muller')
    print(f"Original zeta zero (rho_1): {rho_1}")
    
    # 2. Define perturbed zeta: zeta_S(s) = zeta(s) * (1 - 2^{-s})
    def zeta_S2(s):
        return mpmath.zeta(s) * (1 - 2**(-s))
        
    def zeta_S2357(s):
        return mpmath.zeta(s) * (1 - 2**(-s)) * (1 - 3**(-s)) * (1 - 5**(-s)) * (1 - 7**(-s))
        
    # 3. Find root of perturbed zetas
    rho_S2 = mpmath.findroot(zeta_S2, guess, solver='muller')
    print(f"Zero of zeta_{{2}}(s) near guess: {rho_S2}")
    
    rho_S2357 = mpmath.findroot(zeta_S2357, guess, solver='muller')
    print(f"Zero of zeta_{{2,3,5,7}}(s) near guess: {rho_S2357}")
    
    diff = mpmath.fabs(rho_1 - rho_S2357)
    print(f"Difference in location: {diff}")
    
    # 4. Find the new zeros introduced
    # The new zeros for p=2 are at s = 2 * pi * i * k / log(2)
    s_new_2 = mpmath.mpc(0, 2 * mpmath.pi / mpmath.log(2))
    val = zeta_S2(s_new_2)
    print(f"New zero added at p=2 factor: {s_new_2}")
    print(f"zeta_{{2}} evaluated at this new zero: {val}")
    print("Interpretation: Multiplying by finite Euler factors leaves the original zeros exactly unmodified, and only adds new zeros strictly on the imaginary axis (Re(s)=0). Finite Euler perturbations CANNOT move existing zeros horizontally.\n")

def is_prime(n):
    if n < 2: return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0: return False
    return True

def run_exp2():
    print("=== EXPERIMENT 2: PHASE ALIGNMENT TEST ===")
    t1 = 14.134725141734693790
    print(f"Testing phase alignment sum(p^{{-1/2 - i t}}) at t = {t1}")
    
    primes = [n for n in range(2, 20000) if is_prime(n)]
    
    cutoffs = [10, 100, 1000, 10000]
    for Y in cutoffs:
        phase_sum = mpmath.mpc(0, 0)
        for p in primes:
            if p > Y:
                break
            # p^{-1/2 - i t}
            term = p**(-0.5) * mpmath.exp(-1j * t1 * mpmath.log(p))
            phase_sum += term
        print(f"Y = {Y:5d} : sum = {phase_sum} (magnitude {mpmath.fabs(phase_sum)})")
        
    print("Interpretation: The partial sums oscillate and do not converge absolutely. Phase alignment at exact primes produces a logarithmically divergent/oscillating trajectory, not a stable finite certificate.\n")

def run_exp3():
    print("=== EXPERIMENT 3: EXPLICIT FORMULA TRUNCATION ===")
    # Evaluate sum_{p^k <= Y} Lambda(p^k) p^{-k/2} cos(t * log p)
    t1 = 14.134725141734693790
    print(f"Evaluating truncated explicit formula near t = {t1}")
    
    def von_mangoldt(n):
        if n < 2: return 0
        for p in range(2, int(math.sqrt(n)) + 2):
            if n % p == 0:
                # check if n is a power of p
                tmp = n
                while tmp % p == 0:
                    tmp //= p
                if tmp == 1:
                    return math.log(p)
                else:
                    return 0
        # n is prime
        return math.log(n)
        
    cutoffs = [10, 100, 1000, 10000]
    for Y in cutoffs:
        f_val = 0.0
        for n in range(2, Y + 1):
            L = von_mangoldt(n)
            if L > 0:
                f_val += (L / math.sqrt(n)) * math.cos(t1 * math.log(n))
        print(f"Y = {Y:5d} : truncated sum = {f_val}")
    print("Interpretation: The finite sum slowly builds the delta-function singularity at the zero, but any finite truncation fails to perfectly localize Re(s)=0.5 independently of the infinite tail.\n")

if __name__ == "__main__":
    run_exp1()
    run_exp2()
    run_exp3()
