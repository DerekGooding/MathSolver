# Quarantined Scripts: Overclaimed 38-Free Through 60-Free Robin Certificates

## Reason for Quarantine

These scripts (`unconditional_38_free_cert.py` through `unconditional_60_free_cert.py`) have been formally quarantined following the **10-Point External Red-Team Forensic Audit (2026)** (`research/publications/RED_TEAM_FORENSIC_AUDIT_2026.md`, Attack #10).

### Key Audit Findings
1. **Un-Smoothing Quadratic Variance Barrier (Paper 2 Remark 3.5):**
   First-order Chebyshev smoothing encounters an analytical crossover limit at $x_1^* \approx 4.7 \times 10^{18}$, where the zero-free tail $T_{\mathrm{tail}} \approx 6.5 \times 10^{-12}$ overtakes the Ramanujan negative drift.
2. **Lack of Uniform Non-CA Verification Beyond $10^{18}$:**
   Extending dynamic pivots beyond $34$-free ($P \gg 10^{19}$) requires independent non-Colossally Abundant (non-CA) verification across the entire interval between consecutive CA numbers, which was not established unconditionally.
3. **Surviving Unconditional Status:**
   - **21-Free & 26-Free:** Unconditionally proven at the fixed $p_N = 29\,996\,208\,012\,611$ breakpoint via boundary-jump cancellation and $\psi_1$ integration by parts (`research/verification/audit_26_free.py`).
   - **33-Free:** Unconditionally certified up to $x_1 = 10^{18}$ via the 1,000-box Colossally Abundant certificate and the self-contained zero-free region double-integral tail (`research/verification/unconditional_33_free_cert.py`, `research/verification/direct_zfr_interval_cert.py`).
   - **Claims $\ge 38$-Free:** Quarantined and retracted as unconditional claims.

---

## Additions on 2026-11-13 (certificate-suite audit)

`run_all_certificates.py` runs every script in `research/verification/` and fails on any non-zero exit. The scripts below were moved here because they cannot pass honestly.

### A. Bound certificates that no longer reproduce their own claims
Each script's own assertion fails with the current code: the computed ceiling exceeds the claimed one. The claims are **RETRACTED** (see `STATUS.md`, 0.3).

| Script | Claimed | Computed |
|---|---|---|
| `unconditional_mollified_repulsion_cert.py` (S1) | $\Lambda_{\mathrm{dBN}} \le 0.155300$ | 0.167194 |
| `unconditional_subvacuum_dbn_cert.py` | $\le 0.154608$ | 0.155615 |
| `subvacuum_fredholm_stieltjes_cert.py` (Paper 5) | $\le 0.093969$ target | 0.096834 |
| `multislice_stieltjes_optimization_cert.py` (S4) | $\le 0.075116$ | 0.076915 |
| `higher_littlewood_moment_cert.py` (B2) | $\le 0.071968$ | 0.073601 |
| `discrete_stieltjes_step_minorant_cert.py` (Attack A–D) | damping minorant $> 1$ | 0.918217 |

Do not "fix" these by moving the targets to the new outputs: that would mint new, unaudited claims from the same model framework.

### B. Scripts depending on the quarantined 38- to 60-free modules
`cycle187`, `cycle192`, `cycle195`, `cycle200`, `cycle201`, `cycle206`, `cycle207`, `cycle212`, `cycle213`, `cycle220`, `cycle221` red-team suites; `superabundant_asymptotic_sieve_cert.py`, `superabundant_partitioned_integer_program_cert.py`, `superabundant_rigidity_cert.py`, `rh_attack_falsification_suite.py`. They import `unconditional_38_free_cert` (or the 58/60-free variants) and inherit the retraction.

### C. Superseded claim
`red_team_attack_suite.py`: Attack 5 declares the 36-free theorem "100% RIGOROUS AND VERIFIED", contradicting the audited scope (33/34-free for $x_1 \le 2\times10^{18}$). It also could not report failure.
