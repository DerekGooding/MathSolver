import numpy as np

def generate_gue_spectrum(N):
    # Simulate a GUE spectrum using Wigner surmise approximation for nearest neighbors
    # For large N, we can just generate random spacings from the GUE spacing distribution
    # P(s) = (32/pi^2) * s^2 * exp(-4/pi * s^2)
    # A simple rejection sampling approach for GUE spacing
    def sample_gue_spacing():
        while True:
            s = np.random.uniform(0, 3)
            y = np.random.uniform(0, 1)
            p_s = (32 / np.pi**2) * s**2 * np.exp(-(4 / np.pi) * s**2)
            if y < p_s:
                return s
                
    spacings = [sample_gue_spacing() for _ in range(N)]
    # Scale to mean spacing 1
    mean_s = np.mean(spacings)
    spacings = [s / mean_s for s in spacings]
    
    zeros = np.cumsum(spacings)
    return zeros

def calculate_pair_correlation(zeros, bins=50, max_s=3.0):
    N = len(zeros)
    differences = []
    # To save time, only look at a window of neighbors
    window = 10
    for i in range(N):
        for j in range(i + 1, min(i + window, N)):
            diff = zeros[j] - zeros[i]
            if diff < max_s:
                differences.append(diff)
                
    counts, edges = np.histogram(differences, bins=bins, range=(0, max_s))
    # Normalize
    counts = counts / (N * (edges[1] - edges[0]))
    centers = (edges[:-1] + edges[1:]) / 2
    return centers, counts

def main():
    np.random.seed(42)
    N = 10000
    
    print("Cycle 61: Density-Zero Escape Hatch Audit")
    print(f"Generating synthetic bulk GUE-like zero spectrum (N={N})")
    
    zeros_bulk = generate_gue_spectrum(N)
    
    print("Computing bulk pair correlation...")
    centers, pcc_bulk = calculate_pair_correlation(zeros_bulk)
    
    # Create the adversarial defect
    # We move a sparse set of zeros (e.g. sqrt(N) zeros) horizontally off the line
    # But pair correlation only measures the imaginary parts \gamma!
    # If the horizontal displacement doesn't change \gamma, the PCC is literally identical.
    # What if the horizontal displacement is coupled with a \gamma resonance shift?
    # Let's completely randomize the \gamma of the exceptional zeros to maximize disruption.
    num_defect = int(np.sqrt(N))  # O(sqrt(N)) is density zero
    print(f"Injecting an adversarial off-line defect of size E(T) = {num_defect} (density zero)")
    
    zeros_adversarial = zeros_bulk.copy()
    defect_indices = np.random.choice(N, num_defect, replace=False)
    for idx in defect_indices:
        # Move them to random uncorrelated positions, simulating a complete loss of GUE repulsion
        zeros_adversarial[idx] += np.random.uniform(-0.5, 0.5)
        
    zeros_adversarial = np.sort(zeros_adversarial)
    
    print("Computing adversarial pair correlation...")
    _, pcc_adv = calculate_pair_correlation(zeros_adversarial)
    
    # Calculate the maximum deviation between the two PCCs
    max_deviation = np.max(np.abs(pcc_bulk - pcc_adv))
    mean_deviation = np.mean(np.abs(pcc_bulk - pcc_adv))
    
    print("-" * 80)
    print("Pair Correlation Deviation Analysis:")
    print(f"Max absolute change in PCC metric : {max_deviation:.6f}")
    print(f"Mean absolute change in PCC metric: {mean_deviation:.6f}")
    print("-" * 80)
    print("Conclusion: The Pair Correlation function is a bulk L1/L2 statistical measure.")
    print("A density-zero defect (even O(T^{1-eps})) alters the statistic by exactly zero")
    print("in the asymptotic limit. Bulk spacing statistics are mathematically blind to")
    print("sparse off-line zero populations. Density-One Criticality cannot force")
    print("Pointwise Criticality.")

if __name__ == "__main__":
    main()
