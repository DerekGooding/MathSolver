# COMPUTATIONAL_LOG.md

## Phase 15: Computational Search

**Script:** `experiments/cycle36/pi1_demonstrator.py`
**Target:** Demonstrate the finite falsifiability of the Lagarias inequality to prove the $\Pi_1^0$ asymmetry.

### Execution Output Summary
```text
=== PI_1 ASYMMETRY DEMONSTRATOR ===
Testing the falsifiability of the Lagarias criterion.

Verified up to N=10000 (Max Ratio 0.5957)
Verified up to N=20000 (Max Ratio 0.5878)

Completed verification up to N=20000 in 6.66s.
No counterexample found.

METAMATHEMATICAL INTERPRETATION:
1. If a counterexample exists, this algorithm (or a more efficient one) will eventually halt and output a purely finite, machine-verifiable certificate of negation.
2. ZFC (and even much weaker systems like PA or PRA) can verify this finite certificate.
3. Therefore, if RH is false, ZFC proves it is false (ZFC |- ¬RH).
4. Conversely, if RH is independent of ZFC, no finite counterexample exists, meaning RH must be TRUE in the standard model of arithmetic.
```

### Does this rule out Independence?
No. The demonstrator checks standard integers $N=1, 2, 3 \ldots$. If RH is independent of ZFC, the demonstrator will run forever without finding a counterexample (because RH is true in the standard model). The counterexample would exist only in a nonstandard model of arithmetic, which this physical python script (running in the standard universe) can never reach.
