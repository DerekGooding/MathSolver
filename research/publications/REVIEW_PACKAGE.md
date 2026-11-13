# Peer Review & External Audit Package: Papers 1, 2 and 18

This package is prepared for independent external review by researchers in **analytic number theory**, **computational number theory**, and **explicit estimates for prime-counting functions**.

> [!IMPORTANT]
> **Start with Paper 18** ([`paper18_robin_height/`](paper18_robin_height/)). It is the strongest candidate and supersedes the height claims of Papers 1–2. It claims Robin's inequality for all $5040 < n \le 10^{6.23\times10^{21}}$, from RH verified to $3\cdot10^{12}$ plus $\beta<1$, and hence for 40-free integers. Its README lists the four points to check first. Reproduce with:
> ```
> python research/verification/robin_ca_height_cert.py        # main box cover (~20 s)
> python research/verification/robin_ca_height_crosscheck.py  # independent derivation (~35 s)
> python research/verification/robin_ca_exact_control.py      # exact CA numbers to 1e10 (~1 min)
> python research/verification/robin_tfree_independent_audit.py
> ```

---

## 1. Executive Summary of Contributions

| Paper | Central Result | Previous Literature Record | Numerical Margin | Certification Script |
| :--- | :--- | :--- | :--- | :--- |
| **Paper 1** | Robin's inequality $\sigma(n) < e^\gamma n \log\log n$ holds unconditionally for all **26-free integers** $n > 5040$. | 21-free (Axler, Ramanujan J. 2023; reproved by Assani–Chester–Paschal, Integers 2026) | $1.67 \times 10^{-9}$ (paper); $2.90 \times 10^{-9}$ (independent re-derivation) | [`audit_26_free.py`](file:///c:/Users/dgooding/source/repos/MathSolver/research/cycle-100/audit_26_free.py)<br>[`robin_tfree_independent_audit.py`](file:///c:/Users/dgooding/source/repos/MathSolver/research/verification/robin_tfree_independent_audit.py) |
| **Paper 2** | **SUSPENDED as stated.** Survives only as 34-free for $x_1 \le 2\times10^{18}$, which rests on a colossally-abundant certification to $2\times10^{18}$ that has not been audited (see `STATUS.md`). | 21-free (Axler 2023) | 33-free: $1.02 \times 10^{-10}$<br>35-free: $1.46 \times 10^{-11}$<br>36-free: $6.83 \times 10^{-14}$ | [`unconditional_36_free_cert.py`](file:///c:/Users/dgooding/source/repos/MathSolver/research/cycle-116/unconditional_36_free_cert.py)<br>[`papers12_independent_recheck.py`](file:///c:/Users/dgooding/source/repos/MathSolver/research/verification/papers12_independent_recheck.py) |

---

## 2. Core Mathematical Innovations

### Innovation 1: The Boundary-Jump Cancellation Principle (Paper 1)
In previous literature (e.g. Morrill & Platt 2021), decomposing the prime sum at the computational zero verification threshold $p_N = 29\,996\,208\,012\,611$ introduced an uncanceled step jump $\Delta(p_N) / \log p_N \approx 4.51 \times 10^{-7}$, which formed an impassable ceiling halting progress at 20-free integers.

We discovered that evaluating the difference between the actual prime sum $P(x)$ and its continuous integral benchmark eliminates the zeroth-order jump:
$$(M_0 + \Delta/L - I) - (M_0 + u) = (\Delta/L - u) - I.$$
The remainder is purely quadratic: $R_{\mathrm{nonlin}} \le \frac{\delta_0^2}{2L}(1 + 1/L) \le 7.12 \times 10^{-13}$, suppressing the error by a factor of over **$600\,000\times$**.

### Innovation 2: Closed-Form 2D Stieltjes Enclosure for Prime-Square Drift (Paper 2)
In Colossally Abundant numbers, the second prime factor $p^2 \le x$ causes a drift term in the denominator $\log\log n_\epsilon$. We derived an exact closed-form integration by parts:
$$\int \frac{d\theta(t)}{t^2 \log t} = \frac{\theta(t)}{t^2 \log t} + \int \frac{(2\log t + 1)\theta(t)}{t^3 \log^2 t} dt,$$
reducing the second prime drift to exponential integrals $E_1(y)$ with zero truncation loss.

---

## 3. How to Reproduce All Results

Prerequisites: Python 3.10+ with `mpmath` and `numpy`.

```powershell
# 1. Run the clean-room independent re-verification suite (dual precision 60 and 120 dps):
python research\verification\papers12_independent_recheck.py

# 2. Run the original Paper 1 interval arithmetic audit:
python research\cycle-100\audit_26_free.py

# 3. Run the original Paper 2 36-free 2,000-box certificate:
python research\cycle-116\unconditional_36_free_cert.py
```

---

## 4. Key Questions for the External Reviewer

1. **Validity of Büthe's Bound at $p_N$:** Does Eq. (7.4) of Büthe (2016) hold unconditionally for $\theta(x)$ at $p_N = 29\,996\,208\,012\,611$? (We verify that Büthe's theorem is unconditional up to $B = 2.169 \times 10^{25}$).
2. **Morrill & Platt Tail Constants:** Does the piecewise $m_0$ bound from Table 1 of Morrill & Platt (2021) extend unconditionally to infinity as applied in our `C1_refined` integral?
3. **The 36-Free Frontier Sensitivity:** While 26-free (margin $1.8\times 10^{-4}$), 33-free (margin $1.0\times 10^{-10}$), and 35-free (margin $1.5\times 10^{-11}$) have substantial numerical safety cushions, 36-free holds by a narrow margin of $6.83 \times 10^{-14}$. Is this margin considered acceptable for publication as a computational frontier, or should 35-free be the stated headline theorem?
