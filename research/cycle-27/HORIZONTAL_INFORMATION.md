# HORIZONTAL_INFORMATION.md: Information Types and the Horizontal Barrier

## Three Categories of Zero Information

### Type V: Vertical Information

Information about Im(rho), zero spacing, and vertical distribution.

**Examples:**
- GUE statistics (distribution of imaginary parts follows Random Matrix Theory spacing).
- Selberg's theorem: (1/T) #{rho : Im(rho) in [T, T+1]} ~ (1/2pi) log T.
- Montgomery pair correlation conjecture.

**Unconditional examples:**
- The classical theorem: #{rho : 0 < Im(rho) <= T} = (T/2pi) log(T/2pi) - T/2pi + O(log T).
  This is UNCONDITIONAL.

**Relevance to RH:** None directly. GUE statistics are consistent with RH but would also
be consistent with Re(rho) = 1/2 + epsilon if RH were slightly false. They constrain
VERTICAL distribution, not horizontal location.

---

### Type B: Boundary Information

Information about the behavior of zeta near Re(s) = 1 (i.e., the right edge of the
critical strip), or equivalently about how far zeros can stay from Re(s) = 1.

**Examples:**
- PNT: no zeros on Re(s) = 1.
- Zero-free regions: no zeros with Re(s) > 1 - c/log|t|.
- Zero-density estimates: N(sigma, T) << T^{A(1-sigma)}.
- Zero repulsion: zeros cannot be too close to sigma = 1.

**Unconditional:** All of the above are unconditional.

**Relevance to RH:** These theorems push zeros away from Re(s) = 1, toward the critical
line. But they bound Re(rho) from ABOVE by something strictly less than 1, not from BELOW
by 1/2. Type B information controls the right boundary of the critical strip, not the
exact horizontal location.

---

### Type H: Horizontal Information

Information directly constraining Re(rho) to be 1/2 (or close to 1/2).

**Examples of unconditional Type H results:**
- Hardy (1914): infinitely many zeros with Re(rho) = 1/2. UNCONDITIONAL.
- Selberg (1942): a positive proportion of zeros on Re(s) = 1/2. UNCONDITIONAL.
- Conrey (1989): > 2/5 of zeros on Re(s) = 1/2. UNCONDITIONAL.
- Levinson (1974): > 1/3 of zeros on the line.
- Best current proportion: approximately 41% (various subsequent work).

**Unconditional Type H status:** Partial. We know SOME zeros are on the critical line,
but not all.

**What Type H would need for RH:**
Full Type H: ALL zeros satisfy Re(rho) = 1/2. Equivalently: the density N_off(sigma, T)
of zeros with Re(rho) > sigma -> 0 as sigma -> 1/2, in the sense that for every sigma > 1/2,
N_off(sigma, T) = 0 for all T. This is RH.

---

## The Barrier Between Partial and Full Type H

The striking feature is:

**We have partial unconditional Type H information** (40%+ of zeros on the line).

**We cannot extend it to full Type H information** (all zeros on the line).

This gap is not merely a technical gap -- it represents a genuine mathematical obstruction.
The methods that establish "positive proportion on the line" (mollification, zero-detection
techniques, shifted moments) have a fundamental limitation:

**They count zeros on the line without being able to prove no zeros exist off the line.**

The techniques for establishing "proportion p of zeros on the line" are based on:
- Lower bounds for |zeta(1/2 + it)|^2 on average.
- Detecting sign changes of xi on the real axis.
- Mollification to reduce the contribution of potential off-line zeros.

None of these techniques intrinsically forces the off-line density to be exactly zero.
They establish positivity of something (the proportion) on one side without achieving
the required vanishing on the other side.

---

## The de Bruijn-Newman Constant as a Quantitative Type H Measure

The de Bruijn-Newman constant Lambda satisfies:

  Lambda >= 0 (Rodgers-Tao 2020, UNCONDITIONAL)
  RH <=> Lambda = 0

This gives a quantitative Type H bound. Lambda measures how far zeta is from having
all real-rooted xi (i.e., all zeros on the critical line). The bound Lambda >= 0 means:

  "The heat-flow deformation cannot make xi LESS real-rooted than it already is."

This is Type H information in that it constrains the horizontal structure of zeros, but
only via the heat-flow deformation, not directly. The bound is one-sided: Lambda >= 0 says
the zeros are "at most at the critical line," in the sense that no negative heat-flow
deformation is needed. But this does not force Lambda = 0 (the other direction).

**Lambda >= 0 is the strongest known unconditional Type H result.**

---

## Can Partial Type H Be Extended to Full Type H?

**Key question:** Is there a mathematical mechanism that extends "proportion > 40%" to "all"?

**Known mechanisms for proportion results:**
- Explicit zero detection using integrals of xi on the real axis.
- Zero detection via sign changes of xi.
- Mollification to reduce contribution of zeros near but off the line.

**Obstacle to extending to "all":**
All known proportion results work by LOWER BOUNDING the count of on-line zeros. They show
N_on(T) >= c * N(T). But proving N_off(T) = 0 requires an UPPER BOUND on off-line zeros.
The techniques are fundamentally different. The proportion methods do not produce upper bounds
on the off-line density.

**Zero-density estimates do produce upper bounds** on the off-line density, but the current
best unconditional zero-density estimates give:

  N(sigma, T) << T^{A(1-sigma)} for sigma > 1/2

As sigma -> 1/2, this bound grows like T^{A/2}, which does NOT go to zero. So density
estimates do not force N(sigma, T) = 0 for sigma > 1/2.

**Conclusion:** There is a genuine mathematical barrier between partial Type H and full Type H.
The transition from "most zeros on the line" to "all zeros on the line" requires a qualitatively
different argument -- one that can establish the EXACT vanishing of the off-line density, not
just bound the on-line density from below.
