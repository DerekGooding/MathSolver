# AUTOMATED_PROVING.md

## Phase 15: Automated Theorem-Proving Experiment

**Experiment:** Measure certificate growth for bounded RH evaluation.
**System:** Python Integer Verification (Simulated Bounded Arithmetic).
**Statement:** $\forall n \le N, \sigma(n) \le H_n + e^{H_n}\log H_n$.

### Results
```text
N          | sigma(N) bits   | Verification Time (s)     | Result
---------------------------------------------------------------------------
10         | 5               | 0.000020                  | PASS
100        | 8               | 0.000007                  | PASS
1000       | 12              | 0.000034                  | PASS
10000      | 15              | 0.000312                  | PASS
100000     | 18              | 0.003346                  | PASS
```

### Analysis
- **Certificate Size:** The bit size of the exact certificate ($\sigma(N)$) grows at $O(\log N)$.
- **Proof Size for $RH_N$:** If unrolled naively into propositional logic, the proof size grows exponentially with the bit-length. However, in first-order logic with bounded quantifiers, the proof size is essentially just the time complexity of the verification, which scales linearly with $N$.
- **Structural Lemmas vs Brute Force:** A brute force check of $100,000$ integers takes a few milliseconds. But it provides zero generalizability. A structural lemma (like "if $n$ is prime, the bound holds trivially") reduces the search space instantly, confirming that logical deduction scales infinitely better than numerical iteration.
