# PI1_FORMULATION.md: Four Distinct Metamathematical Questions

## Phase 2: Separating Logical Statuses

The metamathematical analysis of RH requires strict separation of four logically distinct questions. Collapsing these leads to fatal foundational errors.

### Question A: Is RH true in the standard model of arithmetic?
**Notation:** $\mathbb{N} \models RH$
**Meaning:** Does the formula $\forall n \, \varphi(n)$ evaluate to true when $n$ ranges exactly over the standard natural numbers $\{1, 2, 3, \ldots\}$? 

### Question B: Is RH provable in ZFC?
**Notation:** $ZFC \vdash RH$
**Meaning:** Does there exist a finite sequence of valid logical deductions starting from the axioms of ZFC and ending with the formula RH?
*(Note: If $ZFC \vdash RH$, and assuming ZFC is arithmetically sound, then $\mathbb{N} \models RH$.)*

### Question C: Is $\neg RH$ provable in ZFC?
**Notation:** $ZFC \vdash \neg RH$
**Meaning:** Does there exist a finite proof in ZFC ending with the negation of RH?

### Question D: Is RH independent of ZFC?
**Notation:** $ZFC \nvdash RH$ and $ZFC \nvdash \neg RH$
**Meaning:** There is no finite proof of RH, and no finite proof of $\neg RH$, from the axioms of ZFC. 

### Critical Distinctions
- **"Not known to be provable" $\neq$ "Independent".** Our current inability to find a proof has no bearing on whether a formal proof exists in the Platonic realm of formal deductions.
- **"$\Pi_1^0$" $\neq$ "Provable in ZFC".** The arithmetical complexity of a statement does not guarantee ZFC can decide it. Gödel's First Incompleteness Theorem guarantees the existence of true $\Pi_1^0$ statements that ZFC cannot prove.
- **Independence $\implies$ Truth.** *If* a $\Pi_1^0$ statement is independent of ZFC (and ZFC is arithmetically sound), then it must be true in the standard model. (See `PI1_WITNESS_ARGUMENT.md`). However, this implication cannot be reversed: truth does not imply independence.
