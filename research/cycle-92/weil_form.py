"""
Cycle 92: finite-section Weil quadratic form.

CONVENTIONS (same as Cycle 91 convention sheet):
  u = log x (additive variable).  f real, supported in [-a, a].
  fhat(r) = int f(u) e^{iru} du,  h(r) = fhat(r) fhat(-r) = |fhat(r)|^2 (r real),
  g = f * f~  (autocorrelation), so g(u) = (1/2pi) int h(r) e^{-iru} dr.

  Zeta:  sum_gamma h(gamma) = h(i/2)+h(-i/2) - g(0) log(pi)
                             + (1/2pi) int h(r) Re psi(1/4 + ir/2) dr
                             - 2 sum_n Lambda(n) n^{-1/2} g(log n)

  Archimedean term rewritten in the u-domain using
     psi(z) = int_0^inf ( e^{-t}/t - e^{-zt}/(1-e^{-t}) ) dt :
     (1/2pi) int h(r) Re psi(c + ir/2) dr
        = int_0^inf [ g(0) e^{-2u}/u - 2 e^{-2cu} g(u)/(1-e^{-2u}) ] du ,  c = 1/4 (zeta), 3/4 (odd chars)

  General self-dual real-coefficient degree-1 L with conductor q, gamma factor
  Gamma((s+kappa)/2):  no pole term, g(0) log(q/pi), c = (1+2 kappa)/4, prime coefficients c(n)
  from -L'/L = sum c(n) n^{-s}.

BASIS: M boxes of width w = 2a/M.  Box autocorrelations are triangles, so g(0),
prime and pole terms are closed form; the archimedean term is one 1-D integral per offset k.
Q(f) = c^T Q c ;  ||f||^2 = w |c|^2, so Rayleigh quotients use Q/w.
"""
import math
import bisect
import mpmath as mp


# ---------------------------------------------------------------- arithmetic
def von_mangoldt_table(N):
    lam = [0.0] * (N + 1)
    sieve = list(range(N + 1))
    for p in range(2, N + 1):
        if sieve[p] == p:  # prime
            for m in range(p, N + 1, p):
                if sieve[m] == m:
                    sieve[m] = p
            pk = p
            while pk <= N:
                lam[pk] = math.log(p)
                pk *= p
    return lam


def log_deriv_coeffs(a, N):
    """c(n) with -L'/L = sum c(n) n^-s, from a(n) (a(1)=1): a(n) log n = sum_{d|n} c(d) a(n/d)."""
    c = [0.0] * (N + 1)
    divs = [[] for _ in range(N + 1)]
    for d in range(1, N + 1):
        for m in range(2 * d, N + 1, d):
            divs[m].append(d)
    for n in range(2, N + 1):
        s = a[n] * math.log(n)
        for d in divs[n]:
            if d > 1:
                s -= c[d] * a[n // d]
        c[n] = s
    return c


# ---------------------------------------------------------------- triangles
def tri(x, w):
    return max(w - abs(x), 0.0)


def Gk(u, k, w):
    """symmetrized box autocorrelation for offset k >= 0"""
    return 0.5 * (tri(u - k * w, w) + tri(u + k * w, w))


# ---------------------------------------------------------------- float64 backend
def weil_matrix_float(a, M, kind="zeta", coeffs=None, q=1.0, kappa=0):
    from scipy.integrate import quad
    from scipy.special import exp1
    import numpy as np

    w = 2 * a / M
    t = [-a + i * w for i in range(M)]
    Nmax = int(math.exp(2 * a)) + 1
    if kind == "zeta":
        cn = von_mangoldt_table(Nmax)
        cpar, logterm, poles = 0.25, -math.log(math.pi), True
    else:
        cn = coeffs
        cpar, logterm, poles = (1 + 2 * kappa) / 4.0, math.log(q / math.pi), False

    def arch_kernel(u, gu):
        return -2 * math.exp(-2 * cpar * u) * gu / (1 - math.exp(-2 * u))

    logs = [math.log(n) for n in range(2, Nmax + 1) if cn[n] != 0.0]
    wts = [2 * cn[n] / math.sqrt(n) for n in range(2, Nmax + 1) if cn[n] != 0.0]

    T = []
    for k in range(M):
        if k == 0:
            f0 = lambda u: w * math.exp(-2 * u) / u + arch_kernel(u, w - u)
            val = quad(f0, 0, w, limit=200)[0] + w * exp1(2 * w)
            g0 = w
        else:
            fk = lambda u: arch_kernel(u, 0.5 * tri(u - k * w, w))
            val = quad(fk, (k - 1) * w, (k + 1) * w, limit=200)[0]
            g0 = 0.0
        prime = 0.0
        lo, hi = max((k - 1) * w, 0.0), (k + 1) * w
        i0, i1 = bisect.bisect_right(logs, lo), bisect.bisect_left(logs, hi)
        for idx in range(i0, i1):
            prime += wts[idx] * Gk(logs[idx], k, w)
        T.append(logterm * g0 + val - prime)

    Q = np.zeros((M, M))
    A = np.array([2 * (math.exp(-ti / 2) - math.exp(-(ti + w) / 2)) for ti in t])
    B = np.array([2 * (math.exp((ti + w) / 2) - math.exp(ti / 2)) for ti in t])
    for i in range(M):
        for j in range(M):
            Q[i, j] = T[abs(i - j)]
    P = np.outer(A, B) + np.outer(B, A) if poles else np.zeros((M, M))
    return Q + P, Q, A, B, w, T


# ---------------------------------------------------------------- mpmath backend (zeta only)
def weil_matrix_mp(a, M, dps=30):
    mp.mp.dps = dps
    a = mp.mpf(a)
    w = 2 * a / M
    t = [-a + i * w for i in range(M)]
    Nmax = int(mp.floor(mp.e ** (2 * a))) + 1
    lam = von_mangoldt_table(Nmax)

    def kern(u, gu):
        return -2 * mp.e ** (-u / 2) * gu / (1 - mp.e ** (-2 * u))

    def trim(x):
        return max(w - abs(x), mp.mpf(0))

    T = []
    for k in range(M):
        if k == 0:
            val = mp.quad(lambda u: w * mp.e ** (-2 * u) / u + kern(u, w - u), [0, w],
                          method="gauss-legendre") + w * mp.e1(2 * w)
            g0 = w
        else:
            val = mp.quad(lambda u: kern(u, trim(u - k * w) / 2), [(k - 1) * w, k * w, (k + 1) * w])
            g0 = 0
        prime = mp.mpf(0)
        for n in range(2, Nmax + 1):
            if lam[n] == 0.0:
                continue
            ln = mp.log(n)
            gv = (trim(ln - k * w) + trim(ln + k * w)) / 2
            if gv > 0:
                p = 2
                while n % p:
                    p += 1
                prime += 2 * mp.log(p) / mp.sqrt(n) * gv
        T.append(-mp.log(mp.pi) * g0 + val - prime)

    A = [2 * (mp.e ** (-ti / 2) - mp.e ** (-(ti + w) / 2)) for ti in t]
    B = [2 * (mp.e ** ((ti + w) / 2) - mp.e ** (ti / 2)) for ti in t]
    R = mp.matrix(M, M)
    Q = mp.matrix(M, M)
    for i in range(M):
        for j in range(M):
            R[i, j] = T[abs(i - j)]
            Q[i, j] = R[i, j] + A[i] * B[j] + A[j] * B[i]
    return Q, R, A, B, w, T
