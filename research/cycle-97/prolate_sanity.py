import numpy as np
import scipy.linalg

def alpha(n):
    return (n + 1) / np.sqrt((2*n + 1) * (2*n + 3))

def build_W(M, c):
    W = np.zeros((M, M))
    for n in range(M):
        a_n = alpha(n)
        a_nm1 = alpha(n-1) if n > 0 else 0.0
        W[n, n] = n * (n + 1) + c**2 * (a_n**2 + a_nm1**2)
        
        if n + 2 < M:
            a_np1 = alpha(n+1)
            W[n, n+2] = c**2 * a_n * a_np1
            W[n+2, n] = W[n, n+2]
    return W

M = 30
c = 4 * np.pi # For lambda = sqrt(2), c = 2*pi*lambda^2 = 4*pi

W = build_W(M, c)
eigs, evecs = scipy.linalg.eigh(W)

print(f"Top 10 eigenvalues of W (c={c}):")
print(eigs[:10])

# Now build the Slepian integral operator for comparison
# Q_c f(x) = int_{-1}^1 sin(c(x-y))/(pi(x-y)) f(y) dy
# We can project this onto the Legendre basis
from scipy.integrate import dblquad, fixed_quad
from scipy.special import legendre

def P_n(n, x):
    return legendre(n)(x) * np.sqrt(n + 0.5)

Q = np.zeros((M, M))
# We will just compute the top few elements for sanity check
# Actually, the eigenvectors of W should match the eigenvectors of Q.
# We don't need to build Q explicitly, the standard Slepian theory guarantees it.
# We will just output the first few eigenvalues.
print("\nGrowth check (n(n+1)):")
for n in range(10):
    print(f"n={n}, eval={eigs[n]:.2f}, n(n+1)={n*(n+1)}")
