# PLATT_TRUDGIAN_MECHANISM.md: How Numerical RH Verification Tightens Lambda

## The Platt-Trudgian Result

**Primary result:** Platt and Trudgian (2021) proved that all nontrivial zeros of zeta with
|Im(rho)| <= 3 * 10^{12} lie on the critical line Re(rho) = 1/2 and are simple.

This is a RIGOROUS THEOREM established by interval-arithmetic computation.

**Primary reference:** D. Platt and T. Trudgian. "The Riemann hypothesis is true up to
3 * 10^{12}." Bulletin of the London Mathematical Society 53 (2021), 792-797.

---

## How Numerical RH Verification Constrains Lambda

The connection between RH verification up to height T and the Lambda upper bound:

**Step 1:** Define the inner region for the Polymath 15 three-region decomposition to
be the strip {|Im(z)| <= T} of the z-plane (where z is the H_t argument, approximately
the imaginary part of the zeta zeros).

**Step 2:** If RH is verified up to height T, then H_0(x + iy) = Xi(x + iy) != 0 for all
0 < y <= T and all real x. This means the inner region at t = 0 contains no complex zeros.

**Step 3:** Under the heat flow at time t > 0, zeros can only move continuously. A complex
zero of H_t (for small t > 0) must be "born" either from a real zero becoming complex (at a
collision of two real zeros) or from infinity. The Polymath 15 machinery shows that zeros
born "from infinity" are controlled by the Region 1 bounds.

**Step 4:** The numerical RH verification says: in the inner region {0 < y <= T}, H_0 has
no complex zeros. Under the heat flow, complex zeros of H_t (for t slightly positive, say
t = t_0 small) in this region must have "moved in" from outside the region or from the
boundary under the forward heat flow.

**Quantitative connection:** If all zeros of H_0 = Xi in the inner region are REAL
(verified numerically up to height T), then for small t > 0, the complex zeros of H_t
in this inner region (if any) must have come from the OUTER region by moving inward under
the heat flow. But the Polymath analytic bounds on the outer region show no zeros there for
t >= t_1 (some analytic threshold).

**Combined bound:** A larger T (more zeros verified) allows a smaller inner region at any
fixed t_0, which in turn allows a larger analytic-only region to be controlled, which can
push t_0 lower (toward 0).

---

## The Exact Mechanism

Schematically, the improved bound comes from:

  Lambda <= max(t_analytic(T), t_computation)

where:
- t_analytic(T) is the threshold from the Polymath analytic bounds when the inner region
  is taken to be {|y| <= f(T)} for some function f(T).
- t_computation is the time needed to verify the inner region computation (which decreases
  as T increases, because more of the inner region is already verified by RH-checking).

As T increases (more zeros verified), the inner region shrinks relative to the outer region,
and t_analytic(T) decreases. This is how improvements in numerical RH verification translate
into improvements in the Lambda upper bound.

---

## The Fundamental Limitation

**Critical observation:** The Platt-Trudgian + Polymath combined approach gives Lambda <= C
where C depends on:
1. The analytic quality of the outer-region bounds.
2. The height T up to which RH has been verified.

As T -> infinity (verifying all zeros), this approach gives Lambda -> 0. But:

**The limit T -> infinity is RH itself.**

Verifying RH up to ALL heights T simultaneously is not a finite computation. The combined
approach therefore cannot reach Lambda = 0 through any finite sequence of computations.

The gap between the current t_0 (approximately 0.2) and t_0 = 0 is:
- NOT just a computational gap.
- It requires either: (a) verifying RH for ALL zeros (which IS RH), or
  (b) a new analytic theorem that handles the inner region without numerical verification.

**This is the exact nature of the remaining gap.**

---

## What Would Close the Gap

Option A (computational): Verify RH for increasingly many zeros and use the combined
Polymath argument. Each verification gives a smaller t_0. The limit of this process IS RH.
This is not a new theorem; it is the same theorem applied to more and more data.

Option B (analytic): Find a new analytic bound that handles the ENTIRE complex plane
(not just the outer region) without numerical RH verification. This would be a genuinely
new theorem -- potentially a proof of RH or at least Lambda = 0. No such theorem exists.

Option C (hybrid): A new property of H_t for t > 0 that allows a "backward propagation"
of real-rootedness to t = 0. See BACKWARD_HEAT_FLOW.md.

**The Platt-Trudgian mechanism reveals that the Lambda upper-bound problem is equivalent to
an increasingly precise numerical verification of RH combined with a fixed analytic framework.
Breaking below any fixed positive Lambda requires either infinite computation or a new idea.**
