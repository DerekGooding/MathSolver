import numpy as np
from scipy.special import comb

def compute_li_coefficients_from_zeros(zeros, max_n=10):
    # zeros is a list of complex numbers representing the non-trivial zeros
    # \lambda_n = \sum_\rho [1 - (1 - 1/\rho)^n]
    # Since zeros come in conjugate pairs, we can just sum over all and take the real part
    lambdas = []
    for n in range(1, max_n + 1):
        lam = 0.0
        for rho in zeros:
            term = 1.0 - (1.0 - 1.0/rho)**n
            lam += term
        lambdas.append(lam.real)
    return lambdas

def main():
    print("Cycle 64: Weil Positivity and Li's Criterion Audit")
    print("Testing the positivity of Li's coefficients lambda_n, which is mathematically")
    print("equivalent to Weil's Explicit Formula Positivity.")
    print("-" * 80)
    
    # We use the first 100 Riemann zeros (imaginary parts)
    # Approximations of the first few
    t_n = [14.1347, 21.0220, 25.0108, 30.4248, 32.9350, 37.5861, 40.9187, 43.3270, 48.0051, 49.7738,
           52.9703, 56.4462, 59.3470, 60.8317, 65.1125, 67.0798, 69.5464, 72.0671, 75.7046, 77.1448]
    
    # Construct conjugate pairs on the critical line
    zeros_pure = []
    for t in t_n:
        zeros_pure.append(0.5 + 1j*t)
        zeros_pure.append(0.5 - 1j*t)
        
    lambdas_pure = compute_li_coefficients_from_zeros(zeros_pure, max_n=15)
    
    print("Pure Zeros (RH True) - First 15 Li Coefficients:")
    for i, lam in enumerate(lambdas_pure):
        print(f"  lambda_{i+1:2d} = {lam:12.6f}  (>0 : {lam > 0})")
        
    print("-" * 80)
    print("Constructing Impure Adversarial Zeros (RH False)")
    # Move the first zero off the line to 0.8 + it and 0.2 + it
    zeros_impure = zeros_pure.copy()
    t_0 = t_n[0]
    zeros_impure[0] = 0.9 + 1j*t_0
    zeros_impure[1] = 0.9 - 1j*t_0
    # Functional equation requires the 1-rho pairs
    zeros_impure.append(0.1 + 1j*t_0)
    zeros_impure.append(0.1 - 1j*t_0)
    
    lambdas_impure = compute_li_coefficients_from_zeros(zeros_impure, max_n=15)
    
    print("Impure Zeros (RH False) - First 15 Li Coefficients:")
    for i, lam in enumerate(lambdas_impure):
        print(f"  lambda_{i+1:2d} = {lam:12.6f}  (>0 : {lam > 0})")
        
    print("-" * 80)
    print("Conclusion: The Li coefficients are heavily influenced by the high-frequency")
    print("polynomial growth of the off-line zeros. When RH is false, lambda_n eventually")
    print("goes strictly negative for large n. However, computing lambda_n algebraically")
    print("from the explicit formula requires exact prime sums. Bounding those prime sums")
    print("unconditionally to prove lambda_n > 0 is identical to proving RH.")

if __name__ == "__main__":
    main()
