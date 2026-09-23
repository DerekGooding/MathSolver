import math
import cmath

def run_finite_field_control():
    print("=== COMPUTATIONAL EXPERIMENT: FINITE FIELD CONTROL ===")
    print("Goal: Compute Frobenius eigenvalues for an explicit curve over F_q and verify the Riemann Hypothesis (Purity) for it.")
    
    # We use the elliptic curve E: y^2 = x^3 + 2x + 3 over F_97
    p = 97
    a = 2
    b = 3
    print(f"Curve E: y^2 = x^3 + {a}x + {b} over F_{p}")
    
    # Count points
    points = 1 # point at infinity
    for x in range(p):
        rhs = (x**3 + a*x + b) % p
        # Check if rhs is a quadratic residue
        if rhs == 0:
            points += 1
        else:
            # Legendre symbol
            legendre = pow(rhs, (p-1)//2, p)
            if legendre == 1:
                points += 2
                
    print(f"Number of rational points N_p = {points}")
    
    # N_p = p + 1 - a_p => a_p = p + 1 - N_p
    a_p = p + 1 - points
    print(f"Trace of Frobenius a_p = {a_p}")
    
    # Hasse-Weil bound check: |a_p| <= 2 * sqrt(p)
    bound = 2 * math.sqrt(p)
    print(f"Hasse-Weil Bound: 2*sqrt(p) = {bound:.4f}")
    print(f"Is |a_p| <= 2*sqrt(p)? {abs(a_p) <= bound}")
    
    # The L-polynomial of E is L(t) = 1 - a_p*t + p*t^2
    # The eigenvalues of Frobenius are the reciprocals of the roots of L(t),
    # which are the roots of X^2 - a_p*X + p = 0
    
    # Discriminant Delta = a_p^2 - 4p
    Delta = a_p**2 - 4*p
    print(f"Discriminant of characteristic polynomial: {Delta}")
    
    root1 = (a_p + cmath.sqrt(Delta)) / 2
    root2 = (a_p - cmath.sqrt(Delta)) / 2
    
    print(f"Frobenius Eigenvalue 1 (alpha): {root1}")
    print(f"Frobenius Eigenvalue 2 (beta):  {root2}")
    
    mag1 = abs(root1)
    mag2 = abs(root2)
    expected_mag = math.sqrt(p)
    
    print(f"\nMagnitude of alpha: {mag1:.8f}")
    print(f"Magnitude of beta:  {mag2:.8f}")
    print(f"Expected sqrt(p):   {expected_mag:.8f}")
    
    # Check purity: |alpha| = sqrt(p)
    if math.isclose(mag1, expected_mag) and math.isclose(mag2, expected_mag):
        print("\nResult: PURITY VERIFIED. |alpha_i| = sqrt(q). The Riemann Hypothesis for this curve is true.")
        print("Interpretation: Over F_q, the geometric trace formula converts a global cohomological operator (Frobenius) into discrete eigenvalues whose magnitudes are strictly controlled by the Hodge index theorem (intersection theory on E x E).")
    else:
        print("\nResult: Purity failed (this should not happen).")

if __name__ == "__main__":
    run_finite_field_control()
