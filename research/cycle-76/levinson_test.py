import numpy as np
import math

def run_levinson_test(dt, max_T):
    N = int(max_T / dt)
    t = np.arange(1, N+1) * dt
    
    # Archimedean term: W_arch(t) = -e^{t/2} / (2 sinh t)
    # Wait, the exact W_arch(t) for Weil formula (Fourier transform of Gamma)
    # Let's use W_arch(t) = - e^{t/2} / (2 sinh t) for t > 0
    # or W_arch(t) = - e^{-t/2} / (2 sinh t) ?
    # From Weil 1952, the continuous part of the explicit formula is:
    # (e^{t/2} + e^{-t/2}) - e^{t/2} / (e^t - e^{-t}) - e^{-t/2} / (e^t - e^{-t})
    # Actually, the most standard form is W_arch(t) = -1 / (2 sinh |t|) or similar.
    # Let's use -e^{-t/2} / (1 - e^{-2t}) which is -e^{t/2} / (2 sinh t)
    
    # We must be careful about the singularity at t=0. 
    # For a toeplitz matrix, rho_0 = 1.
    rho = np.zeros(N)
    
    # Evaluate W_arch
    # Avoid t=0 by starting at t[0]=dt
    W_arch = -np.exp(t/2) / (np.exp(2*t) - 1) 
    
    # Actually, W_arch(t) = - e^{-t/2} / (1 - e^{-2t}) = - e^{t/2} / (e^{2t} - 1).
    rho = W_arch * dt
    
    # Add primes
    primes = [
        (math.log(2), -math.log(2)/math.sqrt(2)),
        (math.log(3), -math.log(3)/math.sqrt(3)),
        (math.log(4), -math.log(2)/2.0),
        (math.log(5), -math.log(5)/math.sqrt(5)),
        (math.log(7), -math.log(7)/math.sqrt(7))
    ]
    
    for pt, c in primes:
        if pt < max_T:
            idx = int(round(pt / dt)) - 1
            if 0 <= idx < N:
                rho[idx] += c
                
    # Levinson recursion
    r = np.zeros(N)
    E = 1.0
    a = np.zeros(N)
    
    # We want to check if any |r| >= 1
    max_r = 0.0
    
    for i in range(N):
        delta = rho[i]
        for j in range(i):
            delta -= a[j] * rho[i - 1 - j]
            
        r[i] = delta / E
        max_r = max(max_r, abs(r[i]))
        
        if abs(r[i]) >= 1.0:
            print(f"STRING SNAPPED at t = {t[i]:.4f} with r = {r[i]:.4f}")
            return r
            
        # Update predictor coefficients
        a_new = np.zeros(i + 1)
        a_new[i] = r[i]
        for j in range(i):
            a_new[j] = a[j] - r[i] * a[i - 1 - j]
        a[:i+1] = a_new
        
        E *= (1 - r[i]**2)
        
    print(f"dt = {dt:.5f}, max_r = {max_r:.4f}. String survived up to T = {max_T}!")
    return r

def run_test(use_arch):
    dt = 0.005
    max_T = 2.0
    N = int(max_T / dt)
    t = np.arange(1, N+1) * dt
    
    rho = np.zeros(N)
    if use_arch:
        W_arch = np.exp(t/2) / (np.exp(2*t) - 1)
        # Also add the pole term! 
        # The full explicit formula data q(t) = W_poles + W_arch + W_primes
        W_poles = 2 * np.cosh(t/2)
        rho += (W_arch + W_poles) * dt
        
    primes = [
        (math.log(2), math.log(2)/math.sqrt(2)),
        (math.log(3), math.log(3)/math.sqrt(3)),
        (math.log(4), math.log(2)/2.0),
        (math.log(5), math.log(5)/math.sqrt(5)),
        (math.log(7), math.log(7)/math.sqrt(7))
    ]
    
    for pt, c in primes:
        if pt < max_T:
            idx = int(round(pt / dt)) - 1
            if 0 <= idx < N:
                rho[idx] += c
                
    r = np.zeros(N)
    E = 1.0
    a = np.zeros(N)
    max_r = 0.0
    
    for i in range(N):
        delta = rho[i]
        for j in range(i):
            delta -= a[j] * rho[i - 1 - j]
        r[i] = delta / E
        max_r = max(max_r, abs(r[i]))
        
        if use_arch and (0.68 < t[i] < 0.71):
            print(f"t={t[i]:.4f} rho={rho[i]:.4f} delta={delta:.4f} E={E:.4f} r={r[i]:.4f}")
        if abs(r[i]) >= 1.0:
            print(f"[{'WITH' if use_arch else 'NO'} ARCH] STRING SNAPPED at t = {t[i]:.4f} with r = {r[i]:.4f}")
            return
            
        a_new = np.zeros(i + 1)
        a_new[i] = r[i]
        for j in range(i):
            a_new[j] = a[j] - r[i] * a[i - 1 - j]
        a[:i+1] = a_new
        E *= (1 - r[i]**2)
        
    print(f"[{'WITH' if use_arch else 'NO'} ARCH] max_r = {max_r:.4f}. Survived!")

run_test(False)
run_test(True)
