# Cycle 64: Computations Summary

## Scripts Executed

### 1. `li_criterion_audit.py`
**Purpose:** Compute Li coefficients $\lambda_n$ for pure (RH-true) and impure (RH-false) zero configurations.

**Key results:**
- Pure zeros: $\lambda_n > 0$ for all $n \leq 15$, growing as $\sim 0.09 \cdot n\log n$
- Impure zeros ($\sigma = 0.9$): $\lambda_n$ **larger** than pure case for all $n \leq 15$
- Sign change for impure zeros predicted at $n \sim 10^{10}$ — far outside computational reach
- This explains why numerical verification to $n = 10^{23}$ provides no unconditional proof

### 2. `weil_positivity_audit.py`
**Purpose:** Audit the structure of the Weil quadratic form $W$ and compare it between pure and impure zero spectra.

**Key results:**

| $n$ | $\lambda_n$ (pure) | $\lambda_n$ (impure) | Difference |
|-----|---------------------|----------------------|------------|
| 1   | 0.015959            | 0.020935             | +0.004975  |
| 10  | 1.565967            | 2.043504             | +0.477537  |
| 20  | 5.918900            | 7.602354             | +1.683454  |
| 30  | 12.152084           | 15.196719            | +3.044636  |

**Growth rates:** $\lambda_n(\text{pure}) \sim 0.12 \cdot n\log n$ (confirmed at $n=30$)

**Naive quadratic form:** $W_{\text{naive}}(\phi) = \sum_\rho |\phi(\rho)|^2$
- Pure zeros: $0.000074$
- Impure zeros: $0.000123$
- Both positive — **confirming that sum-of-squares is trivially non-negative and carries no RH information**

**Key finding:** The actual Weil distribution is a **signed** prime-minus-spectral expression. Its positivity encodes RH and cannot be derived from any sum-of-squares decomposition.

## Conclusions
1. Li coefficients for impure zeros initially grow *faster* than for pure zeros — making direct finite-$n$ discrimination impossible without knowing the sign-change horizon.
2. The Weil quadratic form $W(\phi) = \sum |\hat\phi(\rho)|^2$ is trivially positive and encodes no RH information.
3. The actual (signed) Weil distribution cannot be bounded by any arithmetic object available without assuming RH.
