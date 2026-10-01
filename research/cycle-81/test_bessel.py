import numpy as np
from scipy.linalg import eigh

def get_primes(max_val):
    primes = []
    for p in range(2, int(np.exp(max_val))+1):
        is_prime = True
        for i in range(2, int(np.sqrt(p))+1):
            if p % i == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(p)
    return primes

def get_prime_powers(T):
    primes = get_primes(T)
    events = []
    for p in primes:
        k = 1
        while k * np.log(p) <= T:
            events.append((k * np.log(p), np.log(p) / (p**(k/2))))
            k += 1
    events.sort()
    return events

def test_decomposition(T, N):
    t = np.linspace(0, T, N)
    dt = T / N
    
    events = get_prime_powers(T)
    
    # Potential Energy Matrix
    M_T = np.zeros(N)
    for tk, ck in events:
        M_T += ck * (t >= tk)
        M_T += ck * (t <= T - tk)
    
    Potential = np.diag(M_T) * dt
    
    # Kinetic Energy Matrix
    Kinetic = np.zeros((N, N))
    for tk, ck in events:
        # D_k F(t) = F(t) - F(t-tk)
        # Shift operator
        shift = int(tk / dt)
        if shift == 0: continue
        Dk = np.eye(N) - np.diag(np.ones(N - shift), -shift)
        # only valid for t >= tk, so zero out top rows
        Dk[:shift, :] = 0
        Kinetic += ck * (Dk.T @ Dk) * dt
        
    # Continuous Matrix
    # K_c(F) = \int \int W_c(t-u) F(t) F(u) dt du
    # W_c(x) = e^{-|x|/2} / (1 - e^{-2|x|}) + 2 cosh(x/2)
    def W_c(x):
        abs_x = np.abs(x)
        abs_x = np.maximum(abs_x, 1e-5) # avoid div by zero at diagonal
        term1 = np.exp(-abs_x/2) / (1 - np.exp(-2*abs_x))
        term2 = 2 * np.cosh(x/2)
        return term1 + term2
        
    X, Y = np.meshgrid(t, t)
    W_mat = W_c(X - Y)
    Continuous = W_mat * (dt**2)
    
    # We want K_c + Kinetic >= Potential
    # So Matrix = K_c + Kinetic - Potential
    Matrix = Continuous + Kinetic - Potential
    
    # Since F(T) = 0, we drop the last row and column
    Matrix = Matrix[:-1, :-1]
    
    evals = eigh(Matrix, eigvals_only=True)
    print(f"T = {T}, N = {N}")
    print(f"Min eigenvalue: {evals[0]}")
    
    # Let's check the balance for a linear F
    F_lin = 1 - t[:-1]/T
    k_val = F_lin @ Continuous[:-1, :-1] @ F_lin
    kin_val = F_lin @ Kinetic[:-1, :-1] @ F_lin
    pot_val = F_lin @ Potential[:-1, :-1] @ F_lin
    print(f"F_lin: Cont={k_val:.4f}, Kinetic={kin_val:.4f}, Potential={pot_val:.4f}")
    print(f"Balance (Cont + Kin - Pot) = {k_val + kin_val - pot_val:.4f}")
    
test_decomposition(2.0, 400)
test_decomposition(4.0, 400)
