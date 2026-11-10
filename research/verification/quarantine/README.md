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
