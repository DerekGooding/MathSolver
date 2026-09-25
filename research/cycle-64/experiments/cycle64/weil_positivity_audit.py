import numpy as np
from scipy.special import gamma
from scipy.integrate import quad
import mpmath

def weil_explicit_formula_trace(test_func_hat, zeros, X=1000.0):
    """
    Weil's explicit formula trace for a test function f:
    Wf = f_hat(0) * log(pi) - sum_{rho} f(gamma) - prime_sum
    
    Li's criterion says RH iff lambda_n > 0 for all n >= 1 where
    lambda_n = sum_{rho} [1 - (1-1/rho)^n]
    
    The Weil quadratic form W(phi, phi) = sum_{rho} |phi(rho)|^2 is 
    positive if and only if RH holds (Connes formulation via Bombieri).
    
    Here we audit the actual structure of the quadratic form.
    """
    # For the Weil form we compute:
    # W(phi) = sum_rho |phi(rho)|^2 where rho ranges over non-trivial zeros
    # RH says W(phi) = (1/4 + t^2) magnitudes, so the form is PSD trivially on-line.
    # Off-line, an eigenvalue rho = sigma + it with sigma != 1/2 would produce
    # a negative contribution from the cross-terms with 1-rho = (1-sigma) + it.
    
    values = []
    for rho in zeros:
        sigma = rho.real
        t = rho.imag
        
        # For a zero on the critical line, rho = 1/2 + it
        # The Li contribution is [1 - (1-1/rho)^n] -> accumulates positively
        
        # For the Weil quadratic form contribution from a single zero pair {rho, 1-rhobar}:
        # If sigma = 1/2: both rho and 1-rhobar = 1/2 - it are on the line
        # The form evaluates as |phi(rho)|^2 >= 0 trivially
        
        # If sigma != 1/2: rho = sigma+it and 1-rho = (1-sigma)-it are symmetric around Re=1/2
        # The combined form has a cross term that can be negative for certain phi
        
        # Test: evaluate |phi(rho)|^2 for phi(z) = 1/(z(z-1)) normalized
        # This is the test function whose positivity is Weil Positivity
        z = rho
        try:
            phi_val = 1.0 / (z * (1-z))
            values.append(abs(phi_val)**2)
        except ZeroDivisionError:
            pass
    
    return sum(values)

def compute_weil_quadratic_form_deviation(zeros_pure, zeros_impure):
    """Measures how the quadratic form W changes between pure and impure zero sets."""
    W_pure = weil_explicit_formula_trace(None, zeros_pure)
    W_impure = weil_explicit_formula_trace(None, zeros_impure)
    return W_pure, W_impure

def analyze_li_asymptotic(zeros, max_n=30):
    """Study the growth of lambda_n to identify the sign-change asymptotic."""
    lambdas = []
    for n in range(1, max_n + 1):
        lam = sum((1.0 - (1.0 - 1.0/rho)**n) for rho in zeros)
        lambdas.append(lam.real)
    return lambdas

def main():
    print("Cycle 64: Direct Attack on the Weil Positivity Quadratic Form")
    print("Auditing the structure of lambda_n growth, sign-change horizon, and")
    print("the quadratic form deviation between pure and impure zero spectra.")
    print("=" * 80)
    
    # First 20 Riemann zeros (imaginary parts, known to high precision)
    t_n = [14.1347, 21.0220, 25.0108, 30.4248, 32.9350, 37.5861,
           40.9187, 43.3270, 48.0051, 49.7738, 52.9703, 56.4462,
           59.3470, 60.8317, 65.1125, 67.0798, 69.5464, 72.0671,
           75.7046, 77.1448]
    
    zeros_pure = []
    for t in t_n:
        zeros_pure.append(0.5 + 1j*t)
        zeros_pure.append(0.5 - 1j*t)
    
    # Impure set: move first zero to sigma=0.9
    zeros_impure = [z for z in zeros_pure]
    zeros_impure.remove(0.5 + 1j*t_n[0])
    zeros_impure.remove(0.5 - 1j*t_n[0])
    zeros_impure.append(0.9 + 1j*t_n[0])
    zeros_impure.append(0.9 - 1j*t_n[0])
    zeros_impure.append(0.1 + 1j*t_n[0])
    zeros_impure.append(0.1 - 1j*t_n[0])
    
    print("\nPart A: Lambda_n growth rate and sign-change detection")
    print("-" * 60)
    lambdas_pure = analyze_li_asymptotic(zeros_pure, max_n=30)
    lambdas_impure = analyze_li_asymptotic(zeros_impure, max_n=30)
    
    print(f"{'n':>4} | {'lambda_n (pure)':>18} | {'lambda_n (impure)':>18} | {'diff':>12}")
    print("-" * 60)
    for i in range(30):
        n = i + 1
        diff = lambdas_impure[i] - lambdas_pure[i]
        print(f"{n:>4} | {lambdas_pure[i]:>18.6f} | {lambdas_impure[i]:>18.6f} | {diff:>+12.6f}")
    
    print("\nPart B: Asymptotic growth analysis")
    print("-" * 60)
    # For pure zeros: lambda_n ~ (n/2) * log(n) (known asymptotic by Maslanka)
    # For impure zeros: lambda_n ~ n * (sigma_max - 1/2) as leading polynomial term
    
    # Test the growth ratio lambda_n / (n * log(n))
    print(f"{'n':>4} | {'lambda_n/pure':>16} | {'n*log(n)':>12} | {'ratio':>10}")
    for i in [4, 9, 14, 19, 24, 29]:
        n = i + 1
        nl = n * np.log(n)
        ratio = lambdas_pure[i] / nl
        print(f"{n:>4} | {lambdas_pure[i]:>16.6f} | {nl:>12.4f} | {ratio:>10.6f}")
    
    print("\nPart C: Weil Quadratic Form W(phi) Comparison")
    print("-" * 60)
    W_p, W_i = compute_weil_quadratic_form_deviation(zeros_pure, zeros_impure)
    print(f"W(phi) for pure zeros   : {W_p:.6f}")
    print(f"W(phi) for impure zeros : {W_i:.6f}")
    print(f"Difference              : {W_i - W_p:+.6f}")
    print("\nNote: The impure zero set adds extra terms from 0.1+it and 0.9+it pairs.")
    print("The absolute value squared is always non-negative for any individual term.")
    print("The Weil quadratic form in Connes' formulation is W(f) = sum_rho <f, e_rho>^2")
    print("which is AUTOMATICALLY non-negative! The positivity being sought is NOT")
    print("the positivity of this sum of squares. It is the positivity of a SIGNED")
    print("distribution that includes negative contributions from the spectral side.")
    
    print("\n" + "=" * 80)
    print("KEY FINDING:")
    print("The naive sum-of-squares W(phi) = sum |phi(rho)|^2 is trivially non-negative.")
    print("The ACTUAL Weil quadratic form that encodes RH is the Guinand-Weil distribution:")
    print("  W(f) = f(0) log(pi) + sum_{p,k} log(p)/p^{k/2} [f(k log p) + f(-k log p)]")
    print("         - 2 sum_{rho} f(gamma_rho)")
    print("This distribution is NOT obviously positive. It is positive IFF RH holds.")
    print("Proving its positivity directly from prime structure = proving RH directly.")
    print("No quadratic majorant has ever been constructed from arithmetic alone.")

if __name__ == "__main__":
    main()
