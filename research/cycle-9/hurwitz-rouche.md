# Hurwitz/Rouche Guarantees

Rouché's theorem provides a way to locate zeros of analytic functions. If $|g(z)| < |f(z)|$ on a contour $C$, then $f(z)$ and $f(z) + g(z)$ have the same number of zeros inside $C$.

When applying this to a sequence $f_n \to f$, we set $g(z) = f_n(z) - f(z)$. If the convergence is uniform on $C$, then for large $n$, $|f_n(z) - f(z)| < |f(z)|$ on $C$ (assuming $f$ has no zeros on $C$). This forces $f_n$ to have the same number of zeros inside $C$ as $f$.

If $f_n$ are zero-free (like finite Euler products), this requires that $|f_n(z) - f(z)| \ge |f(z)|$ on ANY contour surrounding a zero of $f$. This is a quantitative measure of how badly the approximation fails near the zeros of $\zeta(s)$.
