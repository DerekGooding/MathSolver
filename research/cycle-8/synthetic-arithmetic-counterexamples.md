# Synthetic Arithmetic Counterexamples

## Constructing Dirichlet series with Euler products/functional equations and testing for off-line zeros

To test the boundaries of Arithmetic Phase Rigidity, we can attempt to construct synthetic Dirichlet series. A true counterexample to GRH within the expected framework would require both an Euler Product and a Functional Equation.

### 1. The Davenport-Heilbronn Function
The Davenport-Heilbronn zeta function is a classic synthetic construction:
$$ f(s) = \frac{1-i\kappa}{2} L(s, \chi) + \frac{1+i\kappa}{2} L(s, \overline{\chi}) $$
where $\chi$ is a non-real Dirichlet character modulo 5. 
- **Functional Equation:** Yes, it satisfies a symmetric functional equation similar to the Riemann zeta function.
- **Euler Product:** No, it is a linear combination of functions with Euler products, which destroys the global Euler product.
- **Zeros:** It has infinitely many zeros off the critical line (e.g., $\Re(s) > 1$).
- **Takeaway:** This demonstrates that a functional equation alone is insufficient to enforce phase rigidity.

### 2. Epstein Zeta Functions
For a positive-definite quadratic form $Q(x,y)$, the Epstein zeta function is defined as:
$$ Z_Q(s) = \sum_{(x,y) \neq (0,0)} Q(x,y)^{-s} $$
- **Functional Equation:** Yes.
- **Euler Product:** Generally no, unless the class number of the associated imaginary quadratic field is 1.
- **Zeros:** When the class number is $>1$, these functions are known to have zeros off the critical line in the region $1/2 < \Re(s) < 1$.

### 3. Perturbed Euler Products
Suppose we take $\zeta(s) = \prod (1 - p^{-s})^{-1}$ and perturb a single prime factor, e.g., changing the factor for $p=2$ to $(1 - c \cdot 2^{-s})^{-1}$. 
- **Euler Product:** Yes, by definition.
- **Functional Equation:** No. The global functional equation relies on the exact gamma factors and the exact sequence of all prime coefficients. A local perturbation destroys the global symmetry.
- **Zeros:** The perturbed function $\zeta_{pert}(s)$ will typically have off-line zeros, as the exact cancellation on the line is lost.

### Conclusion
It is currently impossible to synthetically construct a Dirichlet series that possesses both a strict Euler product (satisfying the Ramanujan bound) and a standard functional equation (with Gamma factors) that exhibits off-line zeros. The constraints are mutually exclusive for anything outside the expected properties of the Selberg class.
