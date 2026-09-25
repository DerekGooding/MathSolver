import mpmath
import numpy as np

def count_sign_changes(f, t_start, t_end, points=1000):
    t_vals = np.linspace(t_start, t_end, points)
    evals = [f(float(t)) for t in t_vals]
    
    changes = 0
    for i in range(1, len(evals)):
        if evals[i-1] * evals[i] < 0:
            changes += 1
    return changes

def main():
    print("Cycle 55: O-Minimal Tame Complexity Audit")
    print("Testing the hypothesis that cell-complexity (sign changes of Re/Im zeta)")
    print("is blind to horizontal zero displacements (Re(rho) > 1/2).")
    print("-" * 80)
    
    # mpmath configuration
    mpmath.mp.dps = 15
    
    T_max = 40.0
    
    # We will test Re(zeta(1/2 + it)) and Im(zeta(1/2 + it))
    # True zeta zero at t = 14.134725...
    rho_true = complex(0.5, 14.134725142)
    rho_true_conj = complex(0.5, -14.134725142)
    
    # Synthetic off-line zero
    rho_fake = complex(0.8, 14.134725142)
    rho_fake_conj = complex(0.8, -14.134725142)
    
    def zeta_re(t):
        s = complex(0.5, t)
        return float(mpmath.re(mpmath.zeta(s)))
        
    def zeta_im(t):
        s = complex(0.5, t)
        return float(mpmath.im(mpmath.zeta(s)))

    def synthetic_zeta_re(t):
        s = complex(0.5, t)
        z = complex(mpmath.zeta(s))
        # rational perturbation to move zero from 0.5 to 0.8
        perturbation = ((s - rho_fake)*(s - rho_fake_conj)) / ((s - rho_true)*(s - rho_true_conj))
        return (z * perturbation).real
        
    def synthetic_zeta_im(t):
        s = complex(0.5, t)
        z = complex(mpmath.zeta(s))
        perturbation = ((s - rho_fake)*(s - rho_fake_conj)) / ((s - rho_true)*(s - rho_true_conj))
        return (z * perturbation).imag

    print(f"{'Height T':<15} | {'Zeta Re Cells':<15} | {'Zeta Im Cells':<15} | {'Synth Re Cells':<15} | {'Synth Im Cells':<15}")
    print("-" * 80)
    
    for T in [10, 20, 30, 40]:
        true_re_cells = count_sign_changes(zeta_re, 0.1, T, points=2000)
        true_im_cells = count_sign_changes(zeta_im, 0.1, T, points=2000)
        
        synth_re_cells = count_sign_changes(synthetic_zeta_re, 0.1, T, points=2000)
        synth_im_cells = count_sign_changes(synthetic_zeta_im, 0.1, T, points=2000)
        
        print(f"{T:<15} | {true_re_cells:<15} | {true_im_cells:<15} | {synth_re_cells:<15} | {synth_im_cells:<15}")

if __name__ == "__main__":
    main()
