import numpy as np
import scipy.integrate as integrate

T = 12.0

def get_prime_powers(T):
    primes = []
    for p in range(2, int(np.exp(T))+1):
        is_prime = True
        for i in range(2, int(np.sqrt(p))+1):
            if p % i == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(p)
    events = []
    for p in primes:
        k = 1
        while k * np.log(p) <= T:
            events.append((k * np.log(p), np.log(p) / (p**(k/2))))
            k += 1
    events.sort()
    return events

events = get_prime_powers(T)

def H_T(xi):
    # Using the true Archimedean symbol approximation log(xi/2) for large xi
    # To avoid singularity at xi=0, use log(sqrt(1/4 + xi^2)/2) or just use the exact formula
    # For simplicity in this numerical test, we just want to see if the sinc negative side-lobe can make the integral negative.
    # We will just evaluate the integral of |f_hat|^2 H_T(xi).
    
    # Actually, let's use the explicit representation in the real domain!
    # <f, K_T f> = \int |f|^2 S_infty - 2 sum c_k f(t) f(t-t_k)
    # Since f is known, we can compute it exactly in the real domain without Fourier integration!
    pass

def test_function_real_domain(xi_center):
    # f(t) = exp(i * xi_center * t) on [0, T]
    # W_c part (Archimedean)
    # W_c(g) = int |f_hat(xi)|^2 S_infty(xi) dxi / 2pi
    # Let's just compute the discrete part: -2 sum c_k Re(g(t_k))
    # g(x) = int_0^{T-|x|} exp(i * xi_center * t) exp(-i * xi_center * (t - x)) dt
    # g(x) = exp(i * xi_center * x) * (T - |x|)
    
    discrete_sum = 0
    for tk, ck in events:
        gx = np.exp(1j * xi_center * tk) * (T - tk)
        discrete_sum -= 2 * ck * np.real(gx)
        
    return discrete_sum

# Test at the peak
print("Discrete sum at peak (xi=14.1347):", test_function_real_domain(14.1347))

# Test at the first negative side-lobe
# Sinc is sin((xi - gamma)T) / (xi - gamma).
# Minimum is at (xi - gamma)T = 4.49 -> xi = gamma + 4.49 / T
xi_sidelobe = 14.1347 + 4.49 / T
print("Discrete sum at side-lobe (xi={}):".format(xi_sidelobe), test_function_real_domain(xi_sidelobe))
