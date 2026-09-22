# Intersection Explicit Formula

To concretely compute the Arithmetic Intersection Bridge, we deploy the explicit formula for $\langle \widehat{Z_1}, \widehat{Z_2} \rangle$:

$$ \langle \widehat{Z_1}, \widehat{Z_2} \rangle = \sum_{p} i_p(Z_1, Z_2) \log p + \sum_{v | \infty} G_v(Z_1, Z_2) $$

Where:
- $i_p(Z_1, Z_2)$ is the local intersection multiplicity at the finite prime $p$.
- $G_v(Z_1, Z_2)$ is the Green's current evaluation at the Archimedean place $v$, taking into account the metrics chosen on the corresponding line bundles.

This formula acts as the operational core for Cycle 19, enabling exact evaluations in our solver.
