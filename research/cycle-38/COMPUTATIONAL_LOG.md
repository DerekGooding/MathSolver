# COMPUTATIONAL_LOG.md

## Phase 16: Computational Demonstrator Log

**Script:** `experiments/cycle38/small_delta_oscillation.py`
**Target:** Calculate the finite-height magnitude of $x^{\delta}$ to determine the arithmetic detectability horizon for an off-line zero at $\rho = 1/2 + \delta + iT$.

### Execution Output Summary
```text
=== SMALL DELTA OSCILLATION THRESHOLD ===
Testing the finite-height manifestation of an off-line zero: rho = 1/2 + delta + i*T

Delta      | x for 10% deviation       | x for 2x deviation        | Detectability
------------------------------------------------------------------------------------------
1.0e-01    | 2.59e+00                  | 1.02e+03                  | Observable
1.0e-02    | 1.38e+04                  | 1.27e+30                  | Observable
1.0e-04    | 10^413.9                  | 10^3010.3                 | Massive computation
1.0e-08    | 10^4139268.5              | 10^30102999.6             | Asymptotically invisible
1.0e-12    | 10^41392685158.2          | 10^301029995664.0         | Asymptotically invisible
------------------------------------------------------------------------------------------
```

### Metamathematical Interpretation
The computation reveals the fatal flaw in any "finite threshold" or "correlation" attack. If an off-line zero exists with $\delta = 10^{-12}$, the oscillation it causes does not even double the background $x^{1/2}$ error term until $x = 10^{301,029,995,663}$. 
Therefore, any "independent theorem" $Q$ that attempts to bound a finite-scale arithmetic consequence to force a contradiction must be sharp out to infinity. Finite-scale combinatorial certificates cannot rule out infinitesimally small $\delta$.
