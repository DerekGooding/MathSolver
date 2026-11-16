# Cover note draft (for the repository owner to adapt; nothing has been sent)

**Possible readers** (authors of the results Paper 18 builds on or compares with): the authors of Morrill–Platt 2021, Axler 2023, Büthe 2016, Platt–Trudgian 2021, and Mossinghoff–Trudgian–Yang 2024; or J.-L. Nicolas, for the Robin/Nicolas side. Choosing whether to contact anyone, and whom, is your decision.

---

Subject: Robin's inequality from partial RH verification — request for a check

Dear [name],

I am writing to ask whether you would be willing to look at a short note (7 pages) on Robin's inequality. Its claim builds directly on your work on [specific paper]. In brief:

- Using only RH verified to height $3\cdot10^{12}$ and published explicit estimates (Büthe; Mossinghoff–Trudgian–Yang), it proves Robin's inequality for every colossally abundant number with largest prime $x_1 \le 2.65\cdot10^{22}$. Hence the inequality holds for all $5040 < n \le 10^{1.15\times10^{22}}$, and for all 43-free $n$ (41-free via Solé–Planat).
- The key steps are an exact decomposition of $\log G(N_\varepsilon)$ in which the first-order Chebyshev error cancels, and the smoothed explicit formula for $\psi_1$. Zeros above the verified height enter only through $\sum 1/\gamma^2$.
- Every numerical inequality is certified in interval arithmetic, twice in mpmath (two independent derivations) and once in Arb. Every colossally abundant number with $x_1 \le 10^9$ is also checked exactly. A one-command reproduction takes about 5 minutes.

[One sentence about yourself and how the work was done.] The result has not been reviewed by anyone, and I would be grateful to learn either where it fails or whether it is already known. The manuscript and code are at [link]. The four points most worth checking are listed in its README.

With thanks,
[name]
