"""Function-field test of the candidate lemma.

Curve C/F_q, genus g, normalized Frobenius eigenvalues beta_j = alpha_j/sqrt(q) on H^1 (closed under
beta -> 1/beta and conjugation). Test sequences a_n, n = 0..N-1, fhat(z) = sum a_n z^n.

  Zero side      Q(a) = sum_j fhat(beta_j) fhat(1/beta_j)   (= sum |fhat(beta_j)|^2 if all |beta_j| = 1)
  Explicit form  Q = P + R,
     P(a) = 2 A B,  A = sum a_n q^{n/2},  B = sum a_n q^{-n/2}            (H^0, H^2: the "poles")
     R(a) = sum a_n a_m r_{n-m},  r_0 = 2g-2,  r_k = -N_|k| q^{-|k|/2}     (diagonal + point counts)
  with N_k = q^k + 1 - sum_j alpha_j^k.

Geometric reading: a <-> divisor class D = sum a_n Gamma_{F^n} on C x C,  P <-> 2 d1 d2,  R <-> -D^2.
Castelnuovo-Severi / Hodge index:  D^2 <= 2 d1 d2  <=>  Q >= 0,  and  R >= 0 on {A = B = 0}.
"""
import numpy as np, cmath, math
from scipy.linalg import eigh, null_space


def forms(betas, q, g, N):
    alphas = [b * math.sqrt(q) for b in betas]
    Nk = lambda k: (q ** k + 1 - sum(a ** k for a in alphas)).real
    r = [2 * g - 2] + [-Nk(k) * q ** (-k / 2) for k in range(1, N)]
    R = np.array([[r[abs(i - j)] for j in range(N)] for i in range(N)])
    A = np.array([q ** (n / 2) for n in range(N)]); B = np.array([q ** (-n / 2) for n in range(N)])
    P = np.outer(A, B) + np.outer(B, A)
    # independent zero-side check
    Z = np.zeros((N, N))
    for b in betas:
        v = np.array([b ** n for n in range(N)]); w = np.array([b ** (-n) for n in range(N)])
        Z += 0.5 * (np.outer(v, w) + np.outer(w, v)).real
    return P + R, R, A, B, Z


def report(name, betas, q, g, Ns):
    for N in Ns:
        Q, R, A, B, Z = forms(betas, q, g, N)
        Ns_ = null_space(np.vstack([A / np.linalg.norm(A), B / np.linalg.norm(B)]))
        eq, er = eigh(Q, eigvals_only=True), eigh(R, eigvals_only=True)
        ep = eigh(Ns_.T @ R @ Ns_, eigvals_only=True)
        tol = 1e-9 * max(1, abs(eq).max())
        print(f"{name:28s} N={N:3d}  |Q-Z|max={abs(Q - Z).max():.1e}  minQ={eq[0]: .3e}  "
              f"negR={(er < -tol).sum()}  minPrim={ep[0]: .3e}")


q = 101
a = 7  # integer with |a| <= 2 sqrt(101); an elliptic curve over F_101 with trace a exists (Deuring)
alpha = complex(a, math.sqrt(4 * q - a * a)) / 2
b = alpha / math.sqrt(q)
report("elliptic curve q=101 a=7", [b, b.conjugate()], q, 1, [4, 8, 12, 16])

q2 = 5
rh = [cmath.exp(1j * t) for t in (0.7, -0.7, 2.1, -2.1)]
report("genus-2 RH model q=5", rh, q2, 2, [4, 8, 12, 16])

for rad in (1.3, 1.05):
    bb = rad * cmath.exp(0.7j)
    fake = [bb, bb.conjugate(), 1 / bb, 1 / bb.conjugate()]
    report(f"fake (|beta|={rad}) q=5", fake, q2, 2, [4, 8, 12, 16, 24, 32])
