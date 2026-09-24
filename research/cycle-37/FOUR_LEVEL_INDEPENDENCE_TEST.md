# FOUR_LEVEL_INDEPENDENCE_TEST.md

## The Four Levels of Independence Claims

The following statements are progressively stronger. Confusing them is the source of almost all false claims about RH independence.

### S1: $M \models PA + \neg RH$
- **Meaning:** There is a nonstandard model of Peano Arithmetic containing a counterexample to the Lagarias inequality.
- **Equivalent to:** $Con(PA + \neg RH)$.
- **Status:** Unknown. 

### S2: $M \models ZFC + \neg RH$
- **Meaning:** There is a nonstandard model of Zermelo-Fraenkel set theory containing a counterexample to the Lagarias inequality. 
- **Equivalent to:** $Con(ZFC + \neg RH)$.
- **Status:** Unknown. 
- **Relationship to S1:** S2 implies S1, because any model of ZFC contains a model of PA (its integers). S1 does not imply S2 (a model of PA might not be expandable to a model of ZFC).

### S3: $Con(ZFC + \neg RH)$
- **Meaning:** ZFC cannot prove RH.
- **Equivalent to:** S2 (by Gödel's Completeness Theorem).
- **Status:** Unknown.

### S4: RH is independent of ZFC
- **Meaning:** $Con(ZFC + \neg RH)$ AND $Con(ZFC + RH)$. ZFC can neither prove nor refute RH.
- **Status:** Unknown. 
- **Relationship to S3:** S4 implies S3. For $\Pi_1^0$ statements (assuming ZFC is arithmetically sound), S3 implies S4. (Because if ZFC cannot prove RH, then RH cannot be false in the standard model, so RH is true, making $ZFC+RH$ consistent).

### The Crucial Takeaway
Model theory tells us that **if** RH is independent (S4), then S2 and S1 must be true. Nonstandard counterexamples must exist. 
However, you cannot prove S4 by simply *defining* a nonstandard integer and claiming it violates Lagarias. To prove S4, you must mathematically construct the model $M$ (or prove its existence via compactness/forcing), demonstrating that adding $\neg RH$ to ZFC does not yield a contradiction. No such construction exists.
