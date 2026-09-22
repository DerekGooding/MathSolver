import numpy as np

def test_off_line_domination():
    L_vals = [10, 50, 100, 200]
    sigma = 0.1 # Small off-line perturbation
    t = 1.0 # Some fixed distance from the zero
    
    print(f"Testing exponential domination for off-line zero (sigma={sigma}) at distance t={t}")
    for L in L_vals:
        # Critical line zero contribution at t=0
        crit_contrib = L 
        
        # Off-line zero contribution at t
        z = t + 1j * sigma
        Lz2 = L * z / 2.0
        off_line_contrib = L * np.real((np.sin(Lz2) / Lz2)**2)
        
        print(f"L = {L:3d} | Critical max = {crit_contrib:7.1f} | Off-line = {off_line_contrib:15.1f}")
        
if __name__ == "__main__":
    test_off_line_domination()
