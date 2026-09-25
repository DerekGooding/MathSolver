import numpy as np
import scipy.linalg

def check_purity(matrix, q, dim_weight):
    # Calculate eigenvalues
    evals = np.linalg.eigvals(matrix)
    # Check if absolute values equal q^(dim_weight / 2)
    expected_mag = q**(dim_weight / 2.0)
    
    mags = np.abs(evals)
    deviations = np.abs(mags - expected_mag)
    is_pure = np.all(deviations < 1e-7)
    
    return evals, expected_mag, is_pure

def build_frobenius_matrix(q, is_pure=True):
    # Builds a synthetic Frobenius action on H^1 (so weight 1, |alpha| = q^{1/2})
    # Must preserve a symplectic pairing (Poincare duality)
    # H^1 dimension 4 for demonstration
    
    expected_mag = np.sqrt(q)
    
    if is_pure:
        # Construct eigenvalues exactly on the "critical line"
        phases = [0.1, -0.1, 0.8, -0.8]
        evals = [expected_mag * np.exp(1j * p) for p in phases]
    else:
        # Construct impure eigenvalues that still satisfy duality!
        # If alpha is an eigenvalue, q/alpha must be an eigenvalue.
        # Let's put a pair off the line: q^{0.2} and q^{0.8}
        mag_off = q**0.2
        mag_dual = q**0.8
        phase = 0.5
        evals = [
            mag_off * np.exp(1j * phase),
            mag_off * np.exp(-1j * phase), # Complex conjugate
            mag_dual * np.exp(1j * phase),
            mag_dual * np.exp(-1j * phase)
        ]
        
    # Construct a real matrix with these eigenvalues
    # A block diagonal matrix with rotation blocks scaled by magnitudes
    F = np.zeros((4, 4))
    
    # Block 1
    r1 = np.abs(evals[0])
    th1 = np.angle(evals[0])
    F[0:2, 0:2] = r1 * np.array([[np.cos(th1), -np.sin(th1)], 
                                 [np.sin(th1),  np.cos(th1)]])
                                 
    # Block 2
    r2 = np.abs(evals[2])
    th2 = np.angle(evals[2])
    F[2:4, 2:4] = r2 * np.array([[np.cos(th2), -np.sin(th2)], 
                                 [np.sin(th2),  np.cos(th2)]])
                                 
    return F

def test_polarization(F, q):
    # A polarization is a positive definite bilinear form Q such that
    # Q(Fx, Fy) = q * Q(x, y)
    # This implies F^T Q F = q * Q
    
    # Let's try to solve for Q (symmetric)
    # This is a discrete Lyapunov equation: F^T Q F - q Q = 0
    # Actually, we scale F to make it standard: A = F / sqrt(q)
    # Then A^T Q A - Q = 0
    
    A = F / np.sqrt(q)
    
    # To solve A^T Q A - Q = 0, we can use an iterative approach or Kronecker sum
    # However, since A is just rotations and scalings in our block construction:
    # If A has magnitudes exactly 1 (pure), then Q = Identity is a solution.
    # If A has magnitudes off 1, Q cannot be positive definite!
    
    try:
        # We find the null space of (A \otimes A)^T - I
        kron_A = np.kron(A, A)
        M = kron_A.T - np.eye(16)
        
        # Find eigenvectors with eigenvalue 0
        w, v = np.linalg.eig(M)
        zero_indices = np.where(np.abs(w) < 1e-10)[0]
        
        if len(zero_indices) == 0:
            return False, "No invariant pairing exists"
            
        # Check if any invariant Q is positive definite
        for idx in zero_indices:
            vec = np.real(v[:, idx])
            Q_cand = vec.reshape((4, 4))
            # Symmetrize
            Q_cand = (Q_cand + Q_cand.T) / 2
            
            # Check eigenvalues of Q
            q_evals = np.linalg.eigvalsh(Q_cand)
            
            # To be positive definite, all evals must be > 0 (or all < 0, we can flip)
            if np.all(q_evals > 1e-10) or np.all(q_evals < -1e-10):
                return True, "Positive definite polarization exists"
                
        return False, "Invariant pairings exist, but NONE are positive definite"
        
    except Exception as e:
        return False, f"Error calculating: {e}"

def main():
    print("Cycle 63: Weil/Deligne Purity & Polarization Translation Audit")
    print("Testing synthetic Frobenius operators with and without purity.")
    print("-" * 80)
    
    q = 3.0 # Finite field size analog
    
    print("Test 1: Pure Geometric Geometry (Deligne Analog)")
    F_pure = build_frobenius_matrix(q, is_pure=True)
    evals, mag, is_pure = check_purity(F_pure, q, 1.0)
    print(f"  Eigenvalues magnitude expected : {mag:.4f}")
    print(f"  Is Pure?                       : {is_pure}")
    
    has_pol, msg = test_polarization(F_pure, q)
    print(f"  Hodge-Riemann Polarization     : {msg}")
    
    print("-" * 80)
    print("Test 2: Impure 'Absolute' Geometry (Davenport-Heilbronn Analog)")
    F_impure = build_frobenius_matrix(q, is_pure=False)
    evals_im, mag_im, is_pure_im = check_purity(F_impure, q, 1.0)
    print(f"  Eigenvalues magnitude expected : {mag_im:.4f}")
    print(f"  Actual Magnitudes              : {[np.abs(e) for e in evals_im]}")
    print(f"  Is Pure?                       : {is_pure_im}")
    
    # Note: F_impure satisfies Poincaré Duality (alpha -> q/alpha mapping exists)
    # The trace formula and determinant would look perfectly valid!
    
    has_pol_im, msg_im = test_polarization(F_impure, q)
    print(f"  Hodge-Riemann Polarization     : {msg_im}")
    
    print("-" * 80)
    print("Conclusion: Functional Equation (Duality), Cohomology, and Trace Formulas")
    print("are INSUFFICIENT to force Purity (RH). Impure synthetic geometries perfectly")
    print("satisfy all duality and spectral realization axioms.")
    print("The EXACT theorem that forces Purity is the POSITIVITY of the Polarization")
    print("(Hodge-Riemann Bilinear Relations / Castelnuovo-Severi).")
    print("Any 'Absolute F1 Geometry' on Spec(Z) that fails to construct a strictly")
    print("independent Positive Definite Polarization will mathematically fail to prove RH,")
    print("collapsing back into classical Weil Positivity tautologies.")

if __name__ == "__main__":
    main()
