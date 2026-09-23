# CLAIMED_INDEPENDENCE_AUDIT.md: Adversarial Audit of Online Claims

## Phase 16: Auditing the Preprints

Periodically, preprints appear claiming to prove that RH is independent of ZFC, or deriving RH's truth *from* its claimed independence.

### The Standard Logical Fallacy
Many of these manuscripts follow this exact flawed logical chain:
1. "Assume RH is independent of ZFC." (Unproved premise)
2. "RH is a $\Pi_1^0$ statement." (True)
3. "If a $\Pi_1^0$ statement is independent, it must be true." (True metatheorem)
4. "Therefore, RH is true." (Valid deduction *from* the unproved premise)

**The Failure:** The authors then circularly claim they have proved RH. They have merely proved the conditional: *If* RH is independent, *then* it is true. They have provided absolutely zero evidence that RH is actually independent.

### The "Model Theory" Fallacy
Other manuscripts claim to construct a model where $\neg RH$ holds using compactness, thereby proving $ZFC \nvdash RH$.
- **The Failure:** To use compactness to construct a model of $ZFC + \neg RH$, one must prove that every finite subset of the theory $ZFC + \neg RH$ is consistent. This is identically equivalent to assuming $ZFC \nvdash RH$. Thus, the "proof" assumes the conclusion.

### Conclusion
There are no credible, non-circular manuscripts currently claiming ZFC-independence for RH. All audited claims either confuse consistency with soundness, assume the conclusion to build a model, or mistakenly treat the conditional "Independence $\implies$ Truth" as a proof of independence itself.
