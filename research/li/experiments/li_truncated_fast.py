import mpmath
import sympy

mpmath.mp.dps = 50

def compute_li_truncated(N, P):
    # Precompute derivatives of log zeta_P(x) at x=1 up to order N
    # D^m f(1) = \sum_{p \le P} \sum_{k=1}^\infty (-k \log p)^m p^{-k} / k
    # for m=0: \sum p^{-k}/k
    
    primes = list(sympy.primerange(2, P+1))
    
    D_f = [mpmath.mpf(0)] * (N + 1)
    
    for p in primes:
        logp = mpmath.log(p)
        # We need to sum over k until p^-k is negligible
        k = 1
        term = mpmath.mpf(1)
        while term > 1e-60:
            pk = mpmath.power(p, -k)
            term = pk / k
            if term < 1e-60:
                break
            
            # Add to D_f[m]
            base = pk / k
            for m in range(N + 1):
                # (-k log p)^m
                if m == 0:
                    val = base
                else:
                    val = base * ((-k * logp)**m)
                D_f[m] += val
            k += 1

    # Now compute D^j [x^{j-1} f(x)]_{x=1}
    # = \sum_{m=0}^j \binom{j}{m} (D^{j-m} x^{j-1})_{x=1} D_f[m]
    # Note: D^k (x^p) at x=1 is p! / (p-k)! if k <= p else 0
    def D_poly(power, derivs):
        if derivs > power: return mpmath.mpf(0)
        return mpmath.fac(power) / mpmath.fac(power - derivs)
        
    def D_j_xf(j):
        total = mpmath.mpf(0)
        for m in range(j + 1):
            coef = mpmath.binomial(j, m)
            poly_term = D_poly(j - 1, j - m)
            total += coef * poly_term * D_f[m]
        return total

    # Now compute lambda_n
    lambdas = []
    for n in range(1, N + 1):
        term1 = mpmath.mpf(1)
        term2 = - (mpmath.mpf(n) / 2) * (mpmath.euler + mpmath.log(4 * mpmath.pi))
        
        term3 = mpmath.mpf(0)
        for j in range(1, n + 1):
            coef = mpmath.binomial(n, j) * ((-1)**(j-1)) / mpmath.fac(j-1)
            term3 += coef * D_j_xf(j)
            
        lambdas.append(term1 + term2 + term3)
        
    return lambdas

if __name__ == "__main__":
    import sys
    N = 10
    Ps = [10, 100, 1000, 10000]
    for P in Ps:
        lambdas = compute_li_truncated(N, P)
        print(f"--- P = {P} ---")
        for n, lam in enumerate(lambdas):
            print(f"lambda_{n+1}^({P}) = {lam}")

