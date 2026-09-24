import math

def run_small_delta_simulation():
    print("=== SMALL DELTA OSCILLATION THRESHOLD ===")
    print("Testing the finite-height manifestation of an off-line zero: rho = 1/2 + delta + i*T\n")
    
    deltas = [1e-1, 1e-2, 1e-4, 1e-8, 1e-12]
    
    print(f"{'Delta':<10} | {'x for 10% deviation':<25} | {'x for 2x deviation':<25} | {'Detectability at finite scale'}")
    print("-" * 90)
    
    for delta in deltas:
        # We want x^delta to be a specific multiplier.
        # x^delta = M => delta * ln(x) = ln(M) => x = exp(ln(M) / delta)
        
        # 1.1x deviation (10% growth over the x^(1/2) baseline)
        try:
            ln_M_10 = math.log(1.1)
            x_10 = math.exp(ln_M_10 / delta)
            if x_10 > 1e100:
                x_10_str = f"10^{math.log10(1.1)/delta:.1f}"
            else:
                x_10_str = f"{x_10:.2e}"
        except OverflowError:
            x_10_str = f"10^{math.log10(1.1)/delta:.1f}"
            
        # 2x deviation
        try:
            ln_M_2 = math.log(2.0)
            x_2 = math.exp(ln_M_2 / delta)
            if x_2 > 1e100:
                x_2_str = f"10^{math.log10(2.0)/delta:.1f}"
            else:
                x_2_str = f"{x_2:.2e}"
        except OverflowError:
            x_2_str = f"10^{math.log10(2.0)/delta:.1f}"
            
        # Detectability label
        if delta >= 1e-2:
            det = "Observable in standard bounds"
        elif delta >= 1e-4:
            det = "Requires massive computation"
        else:
            det = "Asymptotically invisible at any computable scale"
            
        print(f"{delta:<10.1e} | {x_10_str:<25} | {x_2_str:<25} | {det}")
        
    print("-" * 90)
    print("\nMETAMATHEMATICAL INTERPRETATION:")
    print("If an off-line zero exists with delta = 10^-12, the oscillation it causes")
    print("does not even double the background x^(1/2) error term until x = 10^(301029995663).")
    print("Therefore, any 'independent theorem' Q that attempts to bound a finite-scale")
    print("arithmetic consequence to force a contradiction MUST be sharp out to infinity.")
    print("Finite-scale correlation or arithmetic thresholds cannot eliminate small-delta zeros.")
    print("STATUS: EXECUTED")

if __name__ == "__main__":
    run_small_delta_simulation()
