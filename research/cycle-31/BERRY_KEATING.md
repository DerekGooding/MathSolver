# BERRY_KEATING.md: The $H = xp$ Test

## Phase 5: The Berry-Keating Operator

**The Proposal:** The Riemann zeros are the eigenvalues of the classical Hamiltonian $H = xp$, symmetrically ordered as $H = \frac{1}{2}(x p + p x) = -i\hbar(x \partial_x + \frac{1}{2})$.

### The Spectral Problem
On $L^2(\mathbb{R})$, the operator $H = -i(x \partial_x + 1/2)$ has a **continuous spectrum** covering the entire real line. The eigenfunctions are $x^{-1/2 + iE}$, which are not normalizable in $L^2(\mathbb{R})$.

To obtain a discrete spectrum, one must confine the system by imposing boundary conditions. Berry and Keating proposed a semiclassical confinement: $|x| \ge l_x$, $|p| \ge l_p$.

### Semiclassical Success (Level 1 & 2)
By calculating the volume of the classically allowed phase space, Berry and Keating derived the asymptotic number of states:
$$ N_{BK}(E) \sim \frac{E}{2\pi} \log\left(\frac{E}{2\pi e}\right) $$
This matches the smooth (Weyl) term of the Riemann-von Mangoldt counting formula perfectly. (Experiment 2 verified this). Furthermore, quantum chaotic quantization suggests the local statistics should match the GUE ensemble (Level 2).

### The Exact Zero Failure (Level 3 & 4)
The semiclassical approximation fails to yield the exact discrete zeros. To get the exact ordinates $\gamma$, one must impose exact boundary conditions. 

**The Circularity:**
What boundary condition selects the Riemann zeros? One could require that the wavefunctions vanish at boundaries defined by the explicit formula or the primes. However, as demonstrated in Experiment 1, any generic boundary condition (e.g., truncation in a standard basis) yields generic, roughly equally-spaced eigenvalues. 
To force the eigenvalues to be the Riemann zeros, one must bake the zeros (or the full explicit formula) directly into the domain of the operator. 

If the domain definition requires the explicit formula, the self-adjointness of the operator on that domain reduces to the positivity of the Weil quadratic form. 

### Conclusion
The Berry-Keating $H=xp$ model is a powerful heuristic for the *density* and *statistics* of the zeros (due to its scale-invariance and chaotic classical limit). It does **not** provide an independent mathematical mechanism for calculating the exact zeros, nor does it prove they are real, because the boundary conditions required to generate the exact zeros are RH-equivalent.
