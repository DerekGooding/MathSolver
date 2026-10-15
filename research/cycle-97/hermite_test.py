import numpy as np
import scipy.linalg

# W = - d/dx (lambda^2 - x^2) d/dx + (2 pi lambda)^2 x^2
# In the normalized Hermite basis h_n(x):
# x h_n = sqrt((n+1)/2) h_{n+1} + sqrt(n/2) h_{n-1}
# d/dx h_n = sqrt(n/2) h_{n-1} - sqrt((n+1)/2) h_{n+1}

def build_W_hermite(M, lam):
    W = np.zeros((M, M))
    c2 = (2 * np.pi * lam)**2
    
    # We construct operators X and D
    X = np.zeros((M, M))
    D = np.zeros((M, M))
    for n in range(M):
        if n + 1 < M:
            X[n, n+1] = np.sqrt((n+1)/2)
            X[n+1, n] = np.sqrt((n+1)/2)
            
            D[n, n+1] = -np.sqrt((n+1)/2)
            D[n+1, n] = np.sqrt((n+1)/2)
            
    X2 = X @ X
    D2 = D @ D
    
    # W = - (lambda^2 D^2 - D X^2 D) + c^2 X^2
    # Wait, - d/dx (x^2) d/dx = - D X^2 D
    W = -lam**2 * D2 + D @ X2 @ D + c2 * X2
    return W

lam = np.sqrt(2)
M = 60
W_herm = build_W_hermite(M, lam)
eigs = scipy.linalg.eigvalsh(W_herm)

print("Negative eigenvalues in Hermite basis:")
neg_eigs = eigs[eigs < 0]
print(neg_eigs)

if len(neg_eigs) > 0:
    gamma_approx = np.sqrt(np.abs(neg_eigs))
    print("Approximated Riemann Zeros (sqrt of abs negative eigs):")
    print(np.sort(gamma_approx))
