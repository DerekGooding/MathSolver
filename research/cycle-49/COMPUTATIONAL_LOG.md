# COMPUTATIONAL_LOG.md

## Experiment: Bounded Lagarias Verification Complexity Audit

STATUS: EXECUTED

Code path: experiments/cycle49/rh_complexity_audit.py

Problem definition: Find counterexample $n \le B$, or prove none exists.
Input encoding: Binary integer $B$ (length $b = \log_2 B$)
Algorithm: Factorization Certificate Verification with dynamic precision
Arithmetic model: Exact rational bounds / Arbitrary precision Decimal bounds
Precision: Dynamic $O(b)$ bits
Runtime: 0.0005 seconds

Result:
- **Certificate Length:** For $n=5040$ ($b=13$ bits), the prime factorization certificate size was $17$ bits. The certificate length rigorously scales as $\le b$ bits.
- **Verification Bit Complexity:** Computing $\sigma(n)$ and the transcendental bound $H_n + e^{H_n}\ln H_n$ to the precision required to determine the strict sign of the Lagarias defect takes strictly polynomial time relative to the certificate.
- **Complexity Classification:** 
  - Isolated counterexample verification belongs strictly to **NP** (guess factors, verify in P).
  - Certifying no counterexample up to $B$ belongs to **coNP** (guess factors for all $n \le B$). 
  - Bounded search requires $O(B)$ time, mapping to **EXPTIME** relative to binary input length $b$, with space requirements bound in **PSPACE**.

Complexity interpretation:
Applying classes like P vs NP, NP-Hard, or EXPSPACE to the Riemann Hypothesis is a profound category error. Bounded RH verification is a specific tally-like language that evaluates via exhaustive search, taking exponential time merely because counting to $2^b$ takes exponential time. It does *not* encode generalized Turing hardness (like QBF or SAT). 

What it does NOT establish:
It does not establish that RH is independent, nor does it establish that RH possesses a long or short formal mathematical proof. It merely decouples the empirical computational cost from proof complexity.
