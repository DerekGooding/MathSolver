import mpmath

mpmath.mp.dps = 50

def compute_lambda_n_P(n, P):
    # prime_term_P = \sum_{j=1}^n \binom{n}{j} \frac{(-1)^{j-1}}{(j-1)!} D^j [ x^{j-1} \log \zeta_P(x) ]_{x=1}
    # Let log_zeta_P(x) = \sum_{p \le P} \sum_{k=1}^\infty \frac{p^{-kx}}{k}
    # Actually, we can just compute it using mpmath.taylor on log_zeta_P(x)
    pass

def log_zeta_P(x, P, max_k=1000):
    val = mpmath.mpf(0)
    import sympy
    for p in sympy.primerange(2, P+1):
        # -log(1 - p^-x)
        val -= mpmath.log(1 - p**(-x))
    return val

def D_j_log_zeta_P_term(j, P):
    # We need D^j [ x^{j-1} \log \zeta_P(x) ] at x=1
    # Let f(x) = x^{j-1} \log \zeta_P(x)
    # This can be computed using numerical derivatives or exact formulas.
    # Since we use mpmath, we can use mpmath.diff
    def f(x):
        return (x**(j-1)) * log_zeta_P(x, P)
    return mpmath.diff(f, 1, j)

def lambda_P(n, P):
    term1 = mpmath.mpf(1)
    term2 = - (mpmath.mpf(n) / 2) * (mpmath.euler + mpmath.log(4 * mpmath.pi))
    
    term3 = mpmath.mpf(0)
    for j in range(1, n+1):
        coef = mpmath.binomial(n, j) * ((-1)**(j-1)) / mpmath.factorial(j-1)
        deriv = D_j_log_zeta_P_term(j, P)
        term3 += coef * deriv
        
    return term1 + term2 + term3

if __name__ == "__main__":
    n = 10
    print(f"n = {n}")
    for P in [10, 100, 1000, 10000]:
        val = lambda_P(n, P)
        print(f"P={P}: {val}")

