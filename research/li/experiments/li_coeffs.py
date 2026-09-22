import mpmath
import sys

# Set precision
mpmath.mp.dps = 100

def xi(s):
    # xi(s) = 1/2 * s * (s-1) * pi^(-s/2) * Gamma(s/2) * zeta(s)
    # At s=1, xi(1) = 1/2
    if s == 1:
        return mpmath.mpf(0.5)
    return 0.5 * s * (s - 1) * mpmath.pi**(-s/2) * mpmath.gamma(s/2) * mpmath.zeta(s)

def d_log_xi_d_s(s):
    # derivative of log xi(s)
    # = 1/s + 1/(s-1) - 1/2 log pi + 1/2 psi(s/2) + zeta'(s)/zeta(s)
    # at s=1, we use limits or Taylor series.
    pass

# We can compute lambda_n directly using mpmath.taylor or differences
# lambda_n = 1/(n-1)! d^n/ds^n [s^(n-1) log xi(s)] at s=1
# A better way is using Maclaurin series of log xi(1/(1-z))
# Actually, let lambda_n be computed via:
# log xi(1/(1-z)) = - \sum_{n=1}^\infty \lambda_n / n z^n
# Wait, Li (1997) shows that if we define
# g(z) = \xi(1/(1-z)), then lambda_n = \frac{1}{(n-1)!} \frac{d^n}{dz^n} [ z^{n-1} \log g(z) ] |_{z=0}
# No, log g(z) = \log \xi(1/(1-z)) = \log \xi(1) + \sum_{n=1}^\infty c_n z^n
# Then \lambda_n = n c_n ?
# Let's check Li's paper:
# \lambda_n = \sum_\rho [1 - (1 - 1/\rho)^n]
# \frac{d}{dz} \log \xi(1/(1-z)) = \sum_\rho \frac{1}{1/(1-z) - \rho} \frac{1}{(1-z)^2} ...
# Actually, \log \xi(1/(1-z)) - \log \xi(1) = \sum_\rho \log \left( \frac{1/(1-z) - \rho}{1 - \rho} \right)
# = \sum_\rho \log \left( 1 - \frac{z}{1-\rho} \right) - \log(1-z)
# Wait, \lambda_n is related to Taylor coefficients of log \xi(1/(1-z)).
# Let f(z) = \xi(1/(1-z)).
# \log f(z) = \log f(0) + \sum_{n=1}^\infty a_n z^n.
# We know f(0) = \xi(1) = 1/2.
# Then \lambda_n = - n a_n. (or similar).
# Let's compute Taylor coefficients of log \xi(1/(1-z)) around z=0 using mpmath.

def compute_li_coeffs(N):
    # We want Taylor coefficients of log(xi(1/(1-z))) at z=0.
    # log(xi(s)) = log(1/2) + log(s) + log(s-1) - s/2 log(pi) + log(Gamma(s/2)) + log(zeta(s))
    # Note: zeta(s) has a pole at s=1. log(s-1) + log(zeta(s)) is well-behaved near s=1.
    # At s = 1/(1-z), s-1 = z/(1-z).
    # So s(s-1) = z / (1-z)^2.
    # log(1/2 * s * (s-1) * zeta(s)) = log(1/2) + log(z) - 2 log(1-z) + log(zeta(1/(1-z)))
    # Since zeta(s) ~ 1/(s-1) as s->1, zeta(1/(1-z)) ~ (1-z)/z.
    # So z/(1-z) * zeta(1/(1-z)) ~ 1 as z->0.
    
    # We can evaluate log(xi(1/(1-z))) numerically for small z and use Cauchy's integral formula,
    # or just compute the derivatives using mpmath.diff or mpmath.taylor.
    # mpmath.diff is not very stable for high n.
    # Cauchy integral formula is better.
    
    def F(z):
        if z == 0:
            return mpmath.log(mpmath.mpf('0.5'))
        s = 1 / (1 - z)
        # to avoid pole exactly at z=0, we already handled z=0.
        term1 = mpmath.log(mpmath.mpf('0.5'))
        term2 = mpmath.log(s) + mpmath.log(s-1) + mpmath.log(mpmath.zeta(s))
        term3 = - (s / 2) * mpmath.log(mpmath.pi)
        term4 = mpmath.loggamma(s / 2)
        return term1 + term2 + term3 + term4

    # We want Taylor series of F(z).
    # F(z) = F(0) + \sum_{n=1}^N a_n z^n
    # lambda_n = n * a_n. (Wait, let's verify: \sum (1 - (1-1/\rho)^n) )
    # Let's do a simple check.
    # For rho, log(1 - z / (1 - 1/\rho)) = - \sum_{n=1}^\infty \frac{1}{n} z^n / (1 - 1/\rho)^n
    # So if F(z) = F(0) - \sum_{n=1}^\infty \frac{\lambda_n}{n} z^n, then \lambda_n = - n a_n.
    
    # Let's use numerical differentiation via mpmath.taylor
    coeffs = mpmath.taylor(F, 0, N)
    
    lambdas = []
    for n in range(1, N+1):
        lambdas.append(- n * coeffs[n])
        
    return lambdas

lambdas = compute_li_coeffs(20)
for n, lam in enumerate(lambdas):
    print(f"lambda_{n+1} = {mpmath.nstr(lam, 15)}")

