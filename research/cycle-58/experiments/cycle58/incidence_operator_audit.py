import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
import math

def compute_mobius(N):
    mu = np.ones(N + 1, dtype=int)
    is_prime = np.ones(N + 1, dtype=bool)
    is_prime[0:2] = False
    
    for p in range(2, int(N**0.5) + 1):
        if is_prime[p]:
            is_prime[p*p:N+1:p] = False
            
    primes = [p for p, p_is in enumerate(is_prime) if p_is]
    
    for p in primes:
        for i in range(p, N + 1, p):
            mu[i] *= -1
        for i in range(p*p, N + 1, p*p):
            mu[i] = 0
            
    return mu

def build_incidence_matrices(N, mu):
    # M[i-1, j-1] = mu(i/j) if j|i else 0
    # Z[i-1, j-1] = 1 if j|i else 0
    
    M_data = []
    M_row = []
    M_col = []
    
    Z_data = []
    Z_row = []
    Z_col = []
    
    for i in range(1, N + 1):
        for j in range(1, int(math.sqrt(i)) + 1):
            if i % j == 0:
                M_data.append(mu[i // j])
                M_row.append(i - 1)
                M_col.append(j - 1)
                
                Z_data.append(1.0)
                Z_row.append(i - 1)
                Z_col.append(j - 1)
                
                if j * j != i:
                    M_data.append(mu[j])
                    M_row.append(i - 1)
                    M_col.append((i // j) - 1)
                    
                    Z_data.append(1.0)
                    Z_row.append(i - 1)
                    Z_col.append((i // j) - 1)
                    
    M = sp.csr_matrix((M_data, (M_row, M_col)), shape=(N, N))
    Z = sp.csr_matrix((Z_data, (Z_row, Z_col)), shape=(N, N))
    return M, Z

def main():
    N = 4000
    print(f"Cycle 58: Divisor Incidence Operator Audit (N={N})")
    print("Testing the hypothesis that the operator norm of M_N implies RH cancellation.")
    print("-" * 80)
    
    mu = compute_mobius(N)
    M, Z = build_incidence_matrices(N, mu)
    
    # 1. Verification of Inverse
    # MZ should be Identity
    MZ = M.dot(Z)
    diff = (MZ - sp.eye(N)).nnz
    print(f"Inverse Verification (M*Z - I nnz): {diff} (0 means perfect algebraic inverse)")
    
    # 2. Frobenius Norm of M
    # sum_{d,n} mu(n/d)^2
    M_frob = math.sqrt((M.data ** 2).sum())
    
    # 3. Operator Norm (Largest Singular Value)
    print("Computing largest singular value...")
    u, s, vt = spla.svds(M, k=1, which='LM')
    op_norm = s[0]
    
    # 4. Partial Sum Bound Evaluation
    # M_N(N) = sum_{n<=N} mu(n). This is exactly the dot product 1^T * M * e_1
    # By Cauchy-Schwarz: |M_N(N)| <= ||1||_2 * ||M||_2 * ||e_1||_2
    # ||1||_2 = sqrt(N), ||e_1||_2 = 1
    actual_M_N = sum(mu[1:N+1])
    trivial_bound = math.sqrt(N) * op_norm * 1.0
    
    print("-" * 80)
    print(f"Frobenius Norm ||M||_F  : {M_frob:.2f}  (~ sqrt(N log N))")
    print(f"Operator Norm  ||M||_2  : {op_norm:.2f}")
    print(f"Actual Partial Sum M(N) : {actual_M_N}")
    print(f"Operator Bound          : {trivial_bound:.2f}")
    print(f"O(N) Scaling Line (N)   : {N}")
    
    print("-" * 80)
    print("Conclusion: The operator norm bound ||M||_2 <= ||M||_F ~ sqrt(N log N)")
    print("yields the trivial bound |M(N)| <= sqrt(N) * sqrt(N log N) = N sqrt(log N).")
    print("The exact incidence algebra mathematically misses the O(N^{1/2}) cancellation")
    print("because its spectral geometry is strictly determined by local divisor counting,")
    print("completely independent of the macroscopic phase cancellation of the primes.")

if __name__ == "__main__":
    main()
