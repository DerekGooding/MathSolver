# CONSISTENCY_REQUIREMENTS.md

## The Consistency Requirement for Independence

### The Half-Independence Fallacy
Suppose we miraculously proved:
$$ Con(ZFC) \implies Con(ZFC + \neg RH) $$
This would prove that ZFC cannot prove RH ($ZFC \nvdash RH$).
However, this **does not** mean RH is independent of ZFC. 
If RH is false in the standard model, then ZFC trivially proves $\neg RH$ (by computing the finite counterexample). 
In that case, $ZFC + \neg RH$ is just $ZFC$ (because the counterexample is a theorem). Thus, proving $ZFC \nvdash RH$ does not guarantee independence; it could just mean RH is false!

### The Full Independence Requirement
To prove genuine independence (ZFC can neither prove nor refute RH), one must establish **two** relative consistency results:
1. $Con(ZFC) \implies Con(ZFC + \neg RH)$ 
2. $Con(ZFC) \implies Con(ZFC + RH)$

### The $\Pi_1^0$ Shortcut
Because RH is a $\Pi_1^0$ statement, the requirements collapse in a specific way:
- If ZFC is sound (its theorems about integers are true in the standard model), then proving $Con(ZFC + \neg RH)$ actually forces RH to be **true** in the standard model (otherwise ZFC would prove it false, making $ZFC + RH$ inconsistent). 
- If RH is true in the standard model, then $Con(ZFC + RH)$ is trivially true (since the standard model satisfies it).
- Therefore, for $\Pi_1^0$ statements, proving independence reduces entirely to proving that a nonstandard model containing a false witness $c$ is consistent with ZFC.

**The Barrier:** We currently have no mathematical mechanism to prove $Con(ZFC + \neg RH)$ for an arithmetic statement that is true in the standard model, other than self-referential Gödelian statements (like Con(ZFC)) or highly specific Diophantine equations (Matiyasevich). We do not know how to do it for natural analytic bounds like RH.
