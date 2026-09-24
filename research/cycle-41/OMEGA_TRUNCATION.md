# OMEGA_TRUNCATION.md

## Phase 14: Can $\omega(n)$ Dominate the Prime-Product Error?

Hypothesis: $\omega(n)$ provides a sufficiently large truncation scale to force the inequality below the RH threshold.

### Result
As established in `FINITE_TRUNCATION_AUDIT.md`, $\omega(n) = k$. 
The truncation error is $O(k^{-k})$. 
The prime-product error is $O(e^{-c \sqrt{k}})$. 
$k^{-k} \ll e^{-c \sqrt{k}}$.

The truncation error is too small. To dominate the prime-product error and "pull" the CA evaluation safely below $e^\gamma$, the truncation error would need to be *larger* than the PNT error, effectively swamping the oscillation with a massive, guaranteed structural deficit. But it is vastly smaller. 

**Conclusion:** $\omega(n)$ truncation is quantitatively useless for proving RH. The arithmetic structure of $\omega(n)$ simply grows too fast (factorial decay in the denominator) to provide a slow-decaying shield against PNT oscillations.
