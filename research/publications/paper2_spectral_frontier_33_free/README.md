# Paper 2: Chebyshev Smoothing, Unconditional 33-Free Integers, and Exact Spectral Obstructions in Robin's and Weil's Criteria

## Manuscript Details
- **Title:** Chebyshev Smoothing, Unconditional 33-Free Integers, and Exact Spectral Obstructions in Robin's and Weil's Criteria
- **Authors:** Antigravity Research Group
- **Primary arXiv Category:** `math.NT` (Number Theory)
- **Secondary arXiv Categories:** `math.CA` (Classical Analysis and ODEs), `math.SP` (Spectral Theory)
- **Suggested Journals:**
  - *Bulletin of the London Mathematical Society* (LMS)
  - *The Ramanujan Journal* (Springer)
  - *Mathematics of Computation* (AMS)
  - *Journal of Mathematical Analysis and Applications* (Elsevier)

## Key Theoretical Results
1. **Self-Contained Zero-Free Double-Integral Tail Enclosure:**
   Directly integrates the explicit formula over the Mossinghoff--Trudgian zero-free region ($R = 5.56663$) for $|\gamma| > T_0 = 3\times 10^{12}$ across 2,000 interval slices, explicitly accounting for the off-line attenuation factor $x_1^{\beta-1} = e^{-\delta(u)\log x_1}$. Evaluates $T_{\mathrm{tail}}(10^{17}) \le 6.8290\times 10^{-12}$ and $T_{\mathrm{tail}}(10^{18}) \le 6.5325\times 10^{-12}$, completely eliminating external tabular dependencies and certifying positive pointwise slack to $x_1 \le 10^{18}$ (nominal $k=1$ crossover $9.70\times 10^{18}$).
2. **Unconditional Certification of 32-Free and 33-Free Integers:**
   Combines a 1,000-box interval derivative certificate on $[10^{17}, 10^{18}]$ with the three-case Sol\'e--Planat reduction at pivot primes $P(10^{17})$ and $P(10^{18})$. Unconditionally proves $G(n) < 1$ for all **$32$-free and $33$-free integers $n > 5040$**. Sensitivity analysis confirms that both the $10^{18}$ CA certificate and the $33$-free theorem remain valid under a $+100\%$ degradation of $R$ ($R = 11.133$) or a $-40\%$ reduction of $T_0$ ($T_0 = 1.8\times 10^{12}$).
3. **Higher-Order Chebyshev Smoothing, Rodrigues--Legendre Norms, and the Un-Smoothing Obstructions:**
   Proves that while un-tapered step weights retain $-R_1(x_1)w(x_1)$, averaging the linear oscillatory integral over $x_1 \in [X, (1+\tau)X]$ against the Beta mollifier density $\mu_k(x_1)$ eliminates the linear transition integral $I_{\mathrm{trans}}$ identically via Fubini's theorem, with exact $k$-th derivative norm $\|h_k^{(k)}\|_{L^1([0,1])} = \frac{(2k-1)!}{2(k-1)!} \int_{-1}^1 |P_{k-1}(x)|\,dx$. Establishes that higher-order endpoint averaging cannot extend pointwise Robin certification beyond the classical $x_1 \lesssim T_0^2$ horizon due to (a) the un-smoothed zero-frequency diagonal $\rho_1 = \rho_2$ of the quadratic jump remainder $\Delta(x_1)^2 \ge 0$, and (b) the $O(\tau x_1^{\beta-1}/\log x_1)$ un-smoothing oscillation penalty when passing from a window average back to pointwise $\log G(n_\varepsilon)$.
4. **Exact Hyperbolic Dual Pairing Eigenvalues in Weil's Quadratic Form:**
   In Weil's quadratic form on $L^2([0, T])$, the $2\times 2$ Gram pairing of an off-line zero quartet $\rho = 1/2 \pm \delta_0 \pm i\gamma_0$ has closed-form eigenvalues $\lambda_{\pm} = T \pm \sinh(\delta_0 T)/\delta_0$. While on-line zeros ($\delta_0 \to 0^+$) have $\lambda_{\min} = 0$, any off-line zero ($\delta_0 > 0$) generates an exponentially negative eigenvalue $\lambda_{\min} \sim -e^{\delta_0 T}/(2\delta_0) \to -\infty$.

## Reproducibility Commands
To re-run the interval arithmetic certification scripts for Paper 2:
```powershell
# 1. Self-contained 2,000-slice ZFR double-integral enclosure (with R = 5.56663)
python research\cycle-103\direct_zfr_interval_cert.py

# 2. Unconditional 32-free and 33-free certification
python research\cycle-109\unconditional_33_free_cert.py
```

To re-verify the formal Lean 4 proof suite:
```powershell
cd research\LeanVerifier
lake build
```
Key Lean 4 theorems in `LeanVerifier/HigherOrderSmoothing.lean`:
- `zero_norm_sq_lower_bound`
- `effective_coupling_recurrence_identity` & `effective_coupling_strict_decay`
- `ibp_two_step_identity`, `ibp_three_step_identity`, `boundary_eval_two_step_expansion`
- `tapered_lower_boundary_vanishes`, `untapered_boundary_obstruction`, `tapered_pure_remainder_identity`
- `gram_pairing_matrix_det_identity`, `gram_pairing_discriminant_identity`, `offline_gram_eigenvalue_negative`, `critical_line_gram_eigenvalues_nonneg`
- `fubini_endpoint_averaging_ibp2` & `quadratic_variance_barrier_nonneg`
- `unconditional_t_free_three_case_closure` & `thirty_three_free_exponent_certified`
