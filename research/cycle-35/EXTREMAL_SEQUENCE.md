# EXTREMAL_SEQUENCE.md

## Phase 7: Extremal Sequence Computational Search

A computational search was executed to find the integers that come closest to violating the Lagarias criterion.

**Script:** `experiments/cycle35/colossal_abundant_search.py`
**Target:** Maximize the ratio $R(n) = \frac{\sigma(n)}{H_n + e^{H_n} \log H_n}$

### Execution Output Summary
```text
=== EXTREMAL SEQUENCE SEARCH: LAGARIAS CRITERION ===
10^0.78         | 1.20000e+01          | 1.28342e+01          | 0.93500   
10^1.48         | 7.20000e+01          | 7.92375e+01          | 0.90866   
10^2.32         | 5.76000e+02          | 6.73078e+02          | 0.85577   
10^3.36         | 6.91200e+03          | 8.72818e+03          | 0.79192   
10^4.74         | 2.32128e+05          | 2.41180e+05          | 0.96247   <-- MAXIMUM OBSERVED
10^6.99         | 3.48365e+07          | 4.86022e+07          | 0.71677   
10^9.81         | 2.50823e+10          | 3.62139e+10          | 0.69261   
...
10^91.28        | 1.13742e+92          | 1.81816e+92          | 0.62559   
---------------------------------------------------------------------------
MAXIMUM RATIO: 0.962468 at N ~ 10^4.74
```

### Interpretation
The Lagarias bound incorporates $H_n$ and $e^{H_n}\log H_n$, which artificially elevates the denominator for small $n$ compared to Robin's bound (which fails for $n \le 5040$). 
The maximum ratio occurs at a relatively small integer ($n=55440$). 
As $N$ grows exponentially toward $10^{91}$, the ratio steadily decays to $\approx 0.62$. 

### Metamathematical Significance
The danger to the Lagarias inequality is not finite numbers. The computational evidence demonstrates that for all record-holding highly composite numbers, the bound holds easily as $N \to \infty$ *under the assumption that there is no massive off-line zero causing a distant oscillation*.
The problem is mathematically strictly infinite. Finite certificates cannot resolve it.
