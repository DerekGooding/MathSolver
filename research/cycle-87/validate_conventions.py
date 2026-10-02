import mpmath as mp
import sympy

mp.dps = 40

def f_hat(z, z0, T):
    denom = z0 - mp.j * z
    if mp.almosteq(denom, 0):
        return mp.mpc(T)
    return (mp.exp(denom * T) - mp.mpf(1)) / denom

def h_hat(z, z0, T):
    return f_hat(z, z0, T) * mp.conj(f_hat(mp.conj(z), z0, T))

def validate_explicit_formula(z0, T):
    print(f"Validating for z0 = {z0}, T = {T}")
    lhs = mp.mpc(0)
    for i in range(1, 2000):
        gamma = mp.zetazero(i).imag
        term1 = h_hat(-gamma, z0, T)
        term2 = h_hat(gamma, z0, T)
        lhs += term1 + term2
    
    print(f"LHS (first 2000 pairs of zeros): {lhs}")

    pole = h_hat(mp.j / -2.0, z0, T) + h_hat(mp.j / 2.0, z0, T)
    print(f"Pole term: {pole}")

    def h_eval(x):
        a = mp.fmax(0, x)
        b = mp.fmin(T, T+x)
        if a >= b: return mp.mpc(0)
        two_re_z0 = z0 + mp.conj(z0)
        if mp.almosteq(two_re_z0, 0):
            return mp.exp(-mp.conj(z0)*x) * (b - a)
        return mp.exp(-mp.conj(z0)*x) * (mp.exp(two_re_z0 * b) - mp.exp(two_re_z0 * a)) / two_re_z0

    primes = list(sympy.primerange(2, int(mp.exp(T)) + 1))
    prime_sum = mp.mpc(0)
    for p in primes:
        k = 1
        while k * mp.log(p) <= T:
            x = k * mp.log(p)
            ck = mp.log(p) / mp.power(p, k / 2.0)
            prime_sum += ck * (h_eval(x) + h_eval(-x))
            k += 1
    
    print(f"Prime sum: {prime_sum}")

    def arch_integrand(xi):
        H = 0.5 * mp.log(mp.pi) - 0.5 * mp.digamma(0.25 + mp.j * xi / 2.0)
        return h_hat(xi, z0, T) * mp.conj(H) / (2 * mp.pi)
    
    arch_val = mp.quad(arch_integrand, [-1000, 1000])
    print(f"Archimedean term (approx): {arch_val}")

    rhs = pole - prime_sum + arch_val
    print(f"RHS (approx): {rhs}")
    print(f"Difference: {lhs - rhs}")

z0_1 = mp.mpc(1.5, 2.5)
validate_explicit_formula(z0_1, 5.0)
