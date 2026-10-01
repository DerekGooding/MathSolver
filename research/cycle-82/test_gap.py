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
        shift = int(tk / dt)
        if shift == 0: continue
        Dk = np.eye(N) - np.diag(np.ones(N - shift), -shift)
        # only valid for t >= tk, so zero out top rows
        Dk[:shift, :] = 0
        Kinetic += ck * (Dk.T @ Dk) * dt
        
    # Continuous Matrix W_c
    # In time domain, W_c(x) is a distribution.
    # W_c(x) = e^{-|x|/2} / (1 - e^{-2|x|}) + 2 cosh(x/2)
    def W_c(x):
        abs_x = np.abs(x)
        abs_x = np.maximum(abs_x, 1e-4) # Regularize singularity
        # We know the singularity is 1/(2|x|)
        term1 = np.exp(-abs_x/2) / (1 - np.exp(-2*abs_x))
        term2 = 2 * np.cosh(x/2)
        return term1 + term2
        
    X, Y = np.meshgrid(t, t)
    Continuous = W_c(X - Y) * (dt**2)
    
    # We must add the singularity 1/(2|x|) properly.
    # Integral of 1/(2|x|) over [-dt/2, dt/2] is infinite, but we can regularize it
    # Actually, in the frequency domain W_c is bounded from below.
    # We will just see if the regularized matrix has positive evalues.
    
    Matrix = Continuous + Kinetic - Potential
    
    evals = eigh(Matrix, eigvals_only=True)
    print(f"T = {T}, N = {N}")
    print(f"Min eigenvalue of (K - V): {evals[0]}")

test_decomposition(2.0, 400)
test_decomposition(4.0, 800)
test_decomposition(8.0, 1600)
test_decomposition(12.0, 2400)
