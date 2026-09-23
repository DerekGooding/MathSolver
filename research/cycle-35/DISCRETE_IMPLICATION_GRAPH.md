# DISCRETE_IMPLICATION_GRAPH.md

## Phase 2: Mapping the Logical Dependencies

```mermaid
graph TD
    RH <--> ExplicitFormula[Riemann-Weil Explicit Formula]
    ExplicitFormula <--> Chebyshev[Bounds on Chebyshev psi/theta]
    Chebyshev <--> MertensTheorems[Mertens' Asymptotic Theorems]
    
    MertensTheorems <--> Robin[Robin's Criterion: sigma limit]
    Robin <--> Lagarias[Lagarias' Criterion: sigma harmonic]
    
    MertensTheorems <--> Nicolas[Nicolas' Criterion: phi primorials]
    
    ExplicitFormula <--> FranelLandau[Farey Sequence Discrepancy]
    
    MertensConjecture[Mertens Conjecture M(x)] -->|Implies| RH
    MertensConjecture -->|FALSE| Disproved[Disproved 1985]
```

### Interpretation of the Graph
The graph reveals a profound structural truth: **The discrete criteria are not independent derivations of RH.**
The proofs of the equivalences (Robin $\iff$ RH, Nicolas $\iff$ RH, Lagarias $\iff$ RH) pass entirely through the Chebyshev function $\psi(x)$ and the Riemann-Weil explicit formula. 

There is no path of the form:
`New Discrete Theorem P` $\rightarrow$ `Lagarias` $\rightarrow$ `RH`.
The only known path is:
`RH` $\rightarrow$ `Explicit Formula` $\rightarrow$ `Chebyshev bounds` $\rightarrow$ `Lagarias`.

**Conclusion:** The known discrete criteria are *downstream* consequences of the continuous analytic structure of the zeros. They are representational translations of the explicit formula, not independent logical origins.
