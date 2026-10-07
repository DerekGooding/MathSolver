# Cycle 92: From Negative Results to a Constructive Target (Weil-style positivity)

Status vocabulary: VERIFIED (named check exists) / REFUTED / UNRESOLVED. No RH proof is claimed anywhere in this report.

> **Corrections carried into this cycle.** Cycle 91's Task 1–2 table was not computed (those runs never produced output). Its Task 3 "Claim 3 VERIFIED" was a guess. Its Lean file contains a `sorry` and was never compiled. The Cycle 89/91 statement that the pole-orthogonal subspace gives an "escape" from circularity is unproven and withdrawn. This cycle also found that the Cycle 91 archimedean value (−42.1483) was off by 0.0023 (see §5.1). The details are in the correction block at the top of `cycle_91_report.md`.

## 0. Conventions (fixed, used by all code)
- `u = log x`. Real test function `f` supported in `[-a, a]`. Define `f̂(r) = ∫ f e^{iru} du` and `h = f̂(r) f̂(-r)`.
- `g = f * f̃` is the autocorrelation of `f`.
- Explicit formula (zeta): `Σ_γ h(γ) = h(i/2)+h(−i/2) − g(0)log π + (1/2π)∫h(r) Re ψ(¼+ir/2)dr − 2Σ Λ(n) n^{-1/2} g(log n)`.
- Archimedean term, evaluated in the u-domain (derived from the integral representation of ψ):
  `∫_0^∞ [g(0)e^{-2u}/u − 2e^{-u/2} g(u)/(1−e^{-2u})] du`.
- Split the arithmetic side as `Q = P + R`:
  - `P(f) = 2A(f)B(f)`, with `A = ∫f e^{-u/2} = f̂(i/2)` and `B = ∫f e^{u/2} = f̂(−i/2)`. These are the pole terms.
  - `R` is everything else: the log π, archimedean and prime terms.
- Primitive subspace: `V_a = ker A ∩ ker B` (codimension 2).

## 1. Dictionary

| Weil ingredient (curve C/F_q) | Number-field analogue | Status | Obstruction |
|---|---|---|---|
| Curve C, and C̄ = C⊗F̄_q | Spec Z ∪ {∞} (Arakelov); adele class space A_Q/Q^* (Connes 1999); arithmetic/scaling site (Connes–Consani) | partial | No single object carries both the geometry and the cohomology needed below |
| Surface C×C | "Spec Z ×_{F_1} Spec Z"; square of the arithmetic site | **missing** | No product with an intersection theory on which the Weil form is *defined* geometrically |
| Frobenius correspondences Γ_{F^n}, n∈Z | Scaling action ϑ(λ) of R_+^*; correspondences ↔ test functions f ∈ C_c^∞(R_+^*) | exists | — |
| Bidegrees (d₁,d₂) of D = Σ a_n Γ_n | (A(f), B(f)) = (f̂(i/2), f̂(−i/2)) | exists (VERIFIED: identical role in `ff_test_mp.py` and `weil_form.py`) | — |
| H⁰, H² contribution 2d₁d₂ (from the fibers h, v, which span a hyperbolic plane) | Pole term P = 2AB, a rank-2 form of signature (1,1) | exists (VERIFIED algebraically) | The "fiber classes" correspond to `e^{±u/2}`, which are **not** in the compactly supported test space. So there is no ample class H = h+v inside the space |
| Self-intersection −D² | R(f) = (Weil distribution) − (poles) | exists as a formula | Its only definition is the explicit formula. There is no independent geometric definition, so no geometric reason for any sign |
| Lefschetz fixed-point formula | Connes trace formula (semilocal: proven; global: open, needs a spectral realization) | partial | Removing the finite set of places S |
| Riemann–Roch on C×C (gives sections of nD when D²>0, which drives the Hodge index proof) | Arakelov arithmetic RR (Gillet–Soulé) on arithmetic surfaces; Connes–Consani RR-type results for Spec Z̄ (curve level, not surface level) | **missing** at surface level | No RR for the "square" that would produce sections from positivity of D² |
| NS(C×C) finite rank; the form factors through numerical equivalence | Test space is infinite-dimensional, and Q has no observed kernel | **dissimilar** (VERIFIED numerically: function-field Q has rank exactly 2g; zeta Q had min eigenvalue > 0 in every section computed) | Weil's proof works in a finite-rank lattice. The Z-side has no finite-rank quotient |
| Hodge index: signature (1, ρ−1) | "R has exactly one negative direction, and R ≥ 0 on V_a" (Lemma H below) | **missing** (RH-implied) | This is the load-bearing gap |
| \|a_q\| ≤ 2√q | RH | — | — |

## 2. Pinpoint: the candidate lemma

**Lemma H(a) (arithmetic Hodge index at scale a).**
- Space: `S_a = L²_ℝ([−a,a])`.
- Bilinear form: `R_a`, as in §0.
- Primitive subspace: `V_a = ker A ∩ ker B`.

Claims:
- **(H1)** `R_a ≥ 0` on `V_a`.
- **(H2)** `R_a` has exactly one negative eigenvalue on `S_a`.

**Relations.**

| Statement | Status |
|---|---|
| RH ⇒ H1(a) for all a (on V_a, R = Q = Σ_γ \|f̂(γ)\|²) | VERIFIED (one line) |
| RH ⇒ "≤ 1 negative" in H2(a) (because Q = R + P ≥ 0 and −P has exactly one negative direction) | VERIFIED (linear algebra) |
| H1(a) for all a ⇒ RH (converse) | UNRESOLVED. Expected via the standard Weil-criterion argument with a convolution kernel k satisfying k̂(±i/2)=0. Function-field fakes (§4) behave this way. Expert item 1 |
| H1(a) ⇔ Weil positivity Q_a ≥ 0 at fixed a | REFUTED as an equivalence. In the fake models at N=4, Q < 0 while H1 holds. H1 at fixed a is strictly weaker |
| Connes–Consani 2021 (Selecta 27) ⇒ H1(a) for 2a ≤ log 2 (support [2^{-1/2}, 2^{1/2}], where no primes enter) | VERIFIED as a consequence of their stated theorem (literature) |

So the global lemma, H1(a) for all a, is (expectedly) **equivalent to RH**. It is not a shortcut. It names the missing Hodge-index input precisely, but it does not supply it.

**The concrete, checkable lemma (deliverable).**

> **Lemma B (first prime window, S = {2, ∞}).** For `log 2 < 2a < log 3`, both `Q_a ≥ 0` on `S_a` and `R_a ≥ 0` on `V_a`.
>
> In this window the prime side consists of a single term, `−√2·log 2·g(log 2)`. Lemma B is the first case beyond Connes–Consani's purely archimedean window.

How Lemma B fares against the success criteria:
- **(a) Non-circular:** it involves only the archimedean factor and one Euler factor, with no zeros.
- **(b) Consistent with function fields:** the analogue follows from Hodge index (§4). It is not contradicted by Davenport–Heilbronn, which is also positive at these widths (§5.2), so it does not claim more than it can.
- **(c) Checkable:** a specialist can check the statement, whether it is known, and the numerics in under an hour. A proof is not expected in under an hour.

Status: **UNRESOLVED** (numerical evidence only, §5).

## 3. Connes check
- **Proven at finite places:**
  - The semilocal trace formula (Connes 1999).
  - Weil positivity for test functions supported in `[2^{-1/2}, 2^{1/2}]`, via comparison `W_∞(g*g*) ≥ Tr(ϑ(g) S ϑ(g)*)` with the projection S onto Sonin space, using prolate functions (Connes–Consani 2021).
  - A semilocal prolate operator. The semilocal Sonin space is stable as S grows, the positive spectrum tracks low zeros, and the negative spectrum gives UV behaviour (Connes–Consani–Moscovici, Ann. Funct. Anal. 15 (2024), art. 87).
- **Obstruction to removing the cutoff:** each enlargement of the support window adds prime-power point evaluations `g(log n)`. Nothing proven makes the Sonin comparison absorb them. The margin also shrinks with support: `minPrim` falls from about 1.9e-2 at width 1 to about 1.8e-5 at width 12 (§5). There is no uniform positivity to induct on.
- **Independence from the Cycle 85–91 circularity:** yes. Finite-window positivity statements never use the zero side, so the "prime error re-encodes the zero" circularity does not apply. What cannot be done is to go from all finite windows to RH without a uniform mechanism, and that uniform mechanism is exactly Lemma H.

## 4. Function-field test (`ff_test_mp.py`, 60 digits)

Setup:
- Normalized Frobenius eigenvalues β_j. Test sequences a_n (n < N).
- `P = 2AB` with `A = Σa_n q^{n/2}` and `B = Σa_n q^{-n/2}`.
- `R` has entries `r_0 = 2g−2` and `r_k = −N_k q^{−k/2}`.
- Under the dictionary: R ↔ −D², P ↔ 2d₁d₂.
- Independent zero-side check: `|Q − Σ_j f̂(β_j)f̂(1/β_j)| ≤ 7e-39` in every row.

| Model | N | min Q | negR | min R on V |
|---|---|---|---|---|
| Elliptic curve q=101, a=7 (exists by Deuring) | 4–24 | 0 (to 1e-38) | **1** | ≥ 0 (to 1e-40) |
| Genus-2 model with \|β\|=1, q=5 | 4–24 | ≥ 0 | **1** | ≥ 0 |
| Fake, \|β\|=1.3 | 4 / 8 / 24 | −0.66 / −7.4 / −1378 | 1 / 3 / 3 | +0.027 / −1.16 / −605 |
| Fake, \|β\|=1.05 | 4 / 8 / 24 | −0.022 / −0.22 / −6.95 | 1 / 3 / 3 | +0.084 / −0.040 / −4.64 |
| Fake, \|β\|=1.01 | 4 / 8 / 24 | −9e-4 / −9e-3 / −0.27 | 1 / 3 / 3 | +0.086 / −1.7e-3 / −0.18 |

**Result: VERIFIED (consistency).**
- In the RH-true geometric models, H1 and H2 hold. This is Castelnuovo–Severi, i.e. Hodge index on the span of {h, v, Γ_n}.
- In the RH-false fakes (the DH analogue), H1 fails once N ≥ 8, and the inertia jumps from 1 to 3 (1 + 2 negative directions from the off-line quadruple).
- H1 at small N survives while Q < 0, which confirms that H1 is weaker than Q ≥ 0 at a fixed window.

## 5. Number-field computations (`weil_form.py`, `sweep.py`, `threshold.py`)

Basis: M box functions on [−a,a]. Every entry is closed-form, or a single 1-D real integral, and no zeros are used.

Because step functions span a genuine subspace of L², **the sign of any eigenvalue is not a discretization artifact.** Under RH every section must have min Q ≥ 0, and any negative value above round-off would be a counterexample.

### 5.1 Validation
- f = 1 on width 12: float64 Q = 0.0584637841985, mpmath (30 digits) Q = 0.0584637841970.
- The pole term matches Cycle 91 to 15 digits.
- Zero side (2,900 zeros) is 0.0571, with an estimated tail of about 1.3e-3. That is consistent with 0.0585, so the Cycle 91 "RHS 0.0607" was a quadrature error of about 2.3e-3 in its r-domain archimedean integral. VERIFIED.
- Bug found and fixed this cycle: mpmath tanh-sinh lost accuracy at the u=0 cancellation (k=0 entry off by 1e-4). Gauss–Legendre fixes it. After the fix, mpmath and float64 agree to 10 digits on min eig(width 4, M=32) = 0.00168520743.

### 5.2 Signature versus truncation (evidence at these truncations only)

Zeta: for every width in {0.5, 0.69, 1, 1.5, 2, 3, 4, 6, 8} × M ∈ {8, 16, 32, 64}, and for widths 10 and 12 at M = 500 and 600:
- **negQ = 0, negR = 1, negPrim = 0** in every case.
- min Q ranges from 9.3e-6 to 5.7e-2. The negativity tolerance is 1e-9·max|eig|.
- min Q decreases as M grows (width 1: 0.0248 → 0.00125 from M=8 to M=64). No limit is claimed.
- Lemma B window (width 1.0, only n=2 present): min Q = 1.25e-3 and min R on V = 1.9e-2 at M=64.

**The negative-eigenvalue count of R stabilizes at exactly 1**, as H2 predicts.

Controls (same code path, conductor 5):

| Width | M | DH min Q (#neg) | χ₅ (real, even) min Q | Zeta min Q |
|---|---|---|---|---|
| 2 | 100 | +5.7e-4 (0) | +6.5e-4 | +3.7e-4 |
| 4 | 200 | +1.2e-4 (0) | +1.4e-4 | +8.6e-5 |
| 6 | 300 | **−1.39 (2)** | +5.3e-5 | +2.5e-5 |
| 8 | 400 | **−6.79 (2)** | +2.6e-5 | +1.3e-5 |
| 10 | 500 | **−17.9 (10)** | +1.7e-5 | +1.0e-5 |
| 12 | 600 | **−40.5 (13)** | +1.4e-5 | +9.3e-6 |

Reading the controls:
- The test is not vacuous: the RH-false DH form goes negative, with 2 negative directions first, matching one off-line quadruple.
- DH onset: negative at width 4.6035 with grid h = 0.01 (min Q = −0.94), but positive there with h = 0.04. So **the onset width is resolution-dependent**. This is consistent with a Nyquist limit: π/0.04 ≈ 78.5 is below the height of DH's first off-line zero, about 85.7 (a literature value, not recomputed here).
- DH conventions (q=5, Γ((s+1)/2)) are assumed. The χ₅ control, which uses the same path, stays positive, so the generic-L code is not manufacturing negatives.

**Adversarial observation.** DH and χ₅ both lack poles, so neither has the "hyperbolic plane" P. The thing that separates them is entirely in R, i.e. in the Euler product. The Hodge-index framing therefore locates the gap correctly (in R), but the pole/fiber structure is not what saves zeta.

## 6. Weakest step and three ways it fails

**Weakest step:** going from H1(a) at each finite window to all a. The dictionary relocates the problem precisely, but it supplies no analogue of the *proof* of Hodge index (ample class + Riemann–Roch on the surface).

Three most plausible failure modes:
1. **Lemma B is true but out of reach of the Connes–Consani method.** The n=2 term is a point evaluation of g, not a trace-class perturbation, and the Sonin trace term may not dominate it.
2. **No induction across windows.** Each new prime power is a fresh perturbation, and the primitive margin shrinks by about three orders of magnitude between widths 1 and 12. Even a proof of Lemma B may not generalize.
3. **The dictionary breaks at finite rank.** Weil's argument lives in finite-rank NS, where the function-field Q has rank 2g. The Z-side form is nondegenerate on an infinite-dimensional space, and the fiber classes `e^{±u/2}` lie outside the test space, so there is no ample class to anchor a Hodge-index proof.

## 7. Items for an external expert (Connes-program specialist or arithmetic geometer)
1. Is H1(a) for all a equivalent to RH, i.e. is Weil positivity restricted to `f̂(±i/2)=0` still a criterion? Reference: Weil 1952? Bombieri 2000?
2. Is Weil positivity already known for support windows with `log 2 < 2a < log 3` (Yoshida 1992 or later work)? If it is, Lemma B is not new.
3. Does the CCM semilocal Sonin space for S = {2, ∞} give `W_S(g*g*) ≥ Tr(ϑ(g) S_S ϑ(g)*)` on that window? That would prove Lemma B.
4. Is there an intersection-theoretic interpretation of R (for example on the square of the scaling site) under which P = 2AB is literally 2d₁d₂?
5. A convention and code review of `weil_form.py`, which computes the Weil form with no zeros (about 150 lines).

## 8. Not done / unresolved
- Lean: not attempted this cycle (no Lake project exists; Cycle 91's file is uncompiled and contains a `sorry`).
- Converse direction of H1: UNRESOLVED.
- Lemma B: numerical evidence only, at M ≤ 64 and grid h ≥ 0.016. No rigorous interval-arithmetic bound.
- DH onset width: only an upper bound (≤ 4.61 at h=0.01). Not converged in h.

## 9. Cycle 93 target
Prove or refute, with rigorous interval arithmetic on the box basis plus an explicit tail bound for the complement, that `R_a ≥ 0` on `V_a` for 2a = 1.0 (the S = {2,∞} window). Also send expert items 1–3 before starting.
