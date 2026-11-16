# Robin's inequality from partial verification of the Riemann Hypothesis (Paper 18, draft)

**Status:** draft for expert review. Not submitted and not externally reviewed. The proofs are informal (paper-level), and every numerical inequality is certified in interval arithmetic.

- [`robin_height.pdf`](robin_height.pdf): the manuscript (7 pages).
- [`robin_height.tex`](robin_height.tex): its source, compiled with Tectonic 0.17.
- [`code/`](code/): everything needed to reproduce it.

## What is claimed

All results use RH verified to height $3\cdot10^{12}$ (Platt–Trudgian 2021) together with published explicit estimates. No unproved hypothesis is used.

| Result | Published benchmark it is compared with |
|---|---|
| Robin's inequality $\sigma(n) < e^\gamma n\log\log n$ for all $5040 < n \le 10^{1.151\times10^{22}}$ | $n \le 10^{10^{13.11485}}$ (Morrill–Platt 2021, Thm 13) |
| The same for every 43-free $n > 5040$ (41-free via Solé–Planat) | 21-free (Axler 2023) |
| $\sigma(n) < e^\gamma n\log\log n\cdot\exp(\min(8.1\cdot10^{-14},\,4.7\cdot10^{-12}/\log\log n))$ for every $n>5040$ | Axler 2023 Thm 1.3, $1+0.0094243/(\log\log n)^3$; ours is sharper while $\log\log n<4.48\cdot10^4$ |
| Nicolas' inequality for every primorial with $p_k \le 1.89\cdot10^{23}$ | none found |
| Lagarias' and the Kaneko–Lagarias inequality over the same range (corollary of Robin) | follows from any Robin height |
| Horizon: RH to height $T$ ⇒ the above up to $x_1 \approx 2.4\,(T/\log T)^2$ | conditional table, not a claim |

## Method in one paragraph

For a colossally abundant number $N_\varepsilon$, $\log G(N_\varepsilon)$ splits exactly into a primorial bracket, a prime-square layer, and a $\log\log$ shift. In the primorial bracket, the first-order Chebyshev error cancels between the Mertens product and $\log\log\vartheta$. The remaining integral is handled through Ingham's explicit formula for $\psi_1$. There every zero contributes $O(x^{\beta-1}/|\rho(\rho-1)|)$: zeros below $3\cdot10^{12}$ are on the line, and above that only $\beta<1$ (or the Mossinghoff–Trudgian–Yang zero-free region) is used. The favourable drift $-2(\sqrt2-1)/(\sqrt{x_1}\log x_1)$ wins until the high-zero tail catches up, at $x_1\approx2.65\cdot10^{22}$.

## Inputs

| Input | Checked against the source? |
|---|---|
| Platt–Trudgian, RH to $3\cdot10^{12}$ | abstract and main statement |
| Büthe 2016 Thm 2 ($|\vartheta(x)-x|\le\sqrt x\log^2x/8\pi$) | yes, theorem text |
| Morrill–Platt Lemma 6 (Dusart-based bound for $\log x\ge55$) | yes, lemma text |
| Mossinghoff–Trudgian–Yang 2024 zero-free region | yes, abstract |
| Trudgian 2014 $N(T)$ remainder | yes, Cor. 1 (our constants are larger, so conservative) |
| Robin 1984 Prop. 1 (successive CA numbers) | via Nicolas–Sondow 2013 and Nazardonyavi–Yakubovich 2014; original not available as text |
| Rosser–Schoenfeld (4.20), Ingham Thm 28, $\sum_\rho 1/\rho(1-\rho)$ | standard, not re-read; the bounds built on them are validated against exact values up to $x\approx10^{10}$ |

No external computation of colossally abundant numbers is used. All 50,852,490 of them with $x_1\le10^9$ are checked exactly here; the Briggs and Morrill–Platt ranges serve only as cross-checks.

## Reproduce

```
cd code
pip install -r requirements.txt     # mpmath, numpy, python-flint
python reproduce.py                 # about 5 minutes; exits non-zero if any check fails
```

| Script | What it certifies |
|---|---|
| `robin_ca_exact_enumeration.py` | every CA number with $x_1\le10^9$; every $n\in(5040,55440]$ |
| `robin_ca_height_cert.py` | Theorem 1 box cover $[2\cdot10^8, 1.430\cdot10^{22}]$ |
| `robin_ca_height_crosscheck.py` | an independently coded, $\psi$-based derivation of the same cover |
| `robin_height_extensions.py` | zero-free region to $2.650\cdot10^{22}$; Theorem 3; horizon |
| `robin_tfree_independent_audit.py` | the Solé–Planat t-free reduction and its error budget (41-free) |
| `robin_tca_extremal_cert.py` | Attack R2: $t$-CA extremal hull & 43-free unconditional theorem |
| `robin_zero_density_sliced_cert.py` | Attack R4 closed-form horizon & Probe C2 two-zone zero-density (conditional) |
| `robin_nicolas_cert.py` | Theorem 4 |
| `robin_ca_exact_control.py` | exact CA numbers at $x_1\approx10^8,10^9,10^{10}$ against every bound piece |
| `robin_arb_crosscheck.py` | the main inequalities re-evaluated in Arb (a second interval library) |
| `robin_lagarias_corollary.py` | Corollary: Lagarias / Kaneko–Lagarias (small $n$ directly) |

## Points a reviewer should check first

1. The exact decomposition $\log G=P+S-D$, and the cancellation of $\Delta/L$ in $P$ (Prop. 3.1).
2. The zero-sum bound for $J$: termwise integration and the uniform-in-$X$ domination.
3. The high-zero tail, the only term that limits the height.
4. The box-cover monotonicity and endpoints ("Details of the proof", (a)–(d)).

## Known limitations

- Both derivations and all certificates were written by the same project. The Arb re-evaluation guards against arithmetic-library errors, not against a shared mathematical error.
- The novelty search (2024–2026 literature) found no prior result of this kind, but it was not exhaustive.
- A cancellation identity equivalent to the one in Prop. 3.1 appeared earlier in an unreviewed pull request (`teal-sea/zeta-lab` #270).
