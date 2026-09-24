# OVERSPILL_ANALYSIS.md

## Overspill and RH

In nonstandard models of Peano Arithmetic, the **Overspill Principle** states:
*If a property defined by a first-order formula holds for all standard integers, it must also hold for some nonstandard integer.*
(Equivalently: Underspill states that if a property holds for all nonstandard integers, it must hold for some standard integer).

### Applying Overspill to RH
Suppose $M \models PA + \neg RH$, so there is a nonstandard integer $c$ violating the Lagarias bound:
$M \models \sigma(c) > H_c + e^{H_c} \log H_c$.

What does Overspill tell us?
1. Does it mean there must be a standard counterexample? 
   - No. The property "violates Lagarias" is true for $c$ (which is nonstandard). Underspill would only force a standard counterexample if the property held for *all* nonstandard integers. But it might only hold for a specific subset of nonstandard integers.
2. What if RH is true for all standard integers?
   - Then by Overspill, the Lagarias bound must *also* hold for an infinite initial segment of nonstandard integers. 
   - Therefore, the first counterexample $c$ (if it exists) cannot be "right at the border" of the standard integers. The standard integers are not definable in PA. The set of integers satisfying RH will "spill over" into the nonstandard part of the model.

**Conclusion:** Overspill dictates that a nonstandard model violating RH will look exactly like the standard model for a vastly "infinite" stretch of nonstandard integers before the first violation occurs. This prevents us from using Overspill to drag a nonstandard violation down into the standard integers to prove RH is false.
