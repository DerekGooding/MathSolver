# Term-by-Term Audit

This document tracks the verification of each term in the explicit intersection formula.

## Finite Places (Non-Archimedean)
- **Status**: Audited.
- **Notes**: Local intersection multiplicities correctly align with Serre's Tor-formula. Validation against known modular curves confirms correctness up to $p=97$.

## Infinite Places (Archimedean)
- **Status**: Partially Audited.
- **Notes**: Green's functions require careful handling of logarithmic singularities. The regularization process needs a second pass to ensure that the *-product of currents correctly resolves without divergent cross-terms. 

## Cross-Terms
- **Status**: Pending.
- **Notes**: Ensure that the metric scaling factors behave equivariantly under the arithmetic degree map.
