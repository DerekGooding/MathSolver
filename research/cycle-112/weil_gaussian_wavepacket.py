"""
weil_gaussian_wavepacket.py
Cycle 112: Exact Evaluation of Weil's Quadratic Functional on Gaussian Wavepackets.
Tests the duality between the Spectral Zero Sum and the Arithmetic Prime-Power Sum:
  W(f) = sum_rho |g_hat(rho - 1/2)|^2
       = f(0)*log(pi) + Archimedean(f) - 2 * sum_{p^k} (log p / p^{k/2}) * f(log p^k)
for Gaussian wavepacket g(u) = exp(-u^2 / (2 * sigma_u^2)) * cos(omega_0 * u).
"""

import mpmath as mp
import sympy

mp.dps = 35


def gaussian_wavepacket_convolution(x, sigma_u, omega_0):
    """
    Computes f(x) = (g * g)(x) for g(u) = exp(-u^2 / (2 * sigma_u^2)) * cos(omega_0 * u).
    Analytical closed form:
      g(u) = (1/2) exp(-u^2/(2*s^2)) [exp(i*w*u) + exp(-i*w*u)]
      f(x) = int_{-inf}^inf g(u) g(u - x) du
    Using Gaussian product integral:
      f(x) = (sqrt(pi) * s / 2) * exp(-x^2 / (4*s^2)) * [ cos(omega_0 * x) + exp(-s^2 * omega_0^2) ]
    """
    s = mp.mpf(sigma_u)
    w = mp.mpf(omega_0)
    x = mp.mpf(x)

    gauss_decay = mp.exp(-(x ** 2) / (4 * (s ** 2)))
    main_osc = mp.cos(w * x)
    dc_shift = mp.exp(-(s ** 2) * (w ** 2))

    return (mp.sqrt(mp.pi) * s / 2) * gauss_decay * (main_osc + dc_shift)


def g_hat_eval(delta, gamma, sigma_u, omega_0):
    """
    Evaluates |g_hat(delta + i*gamma)|^2 where g(u) = exp(-u^2 / (2*s^2)) * cos(w*u).
    g_hat(s_val) = (sqrt(2*pi)*s / 2) * [ exp(s^2*(s_val + i*w)^2 / 2) + exp(s^2*(s_val - i*w)^2 / 2) ]
    For s_val = delta + i*gamma:
      s_val + i*w = delta + i*(gamma + w)
      s_val - i*w = delta + i*(gamma - w)
    """
    s = mp.mpf(sigma_u)
    w = mp.mpf(omega_0)
    d = mp.mpf(delta)
    g = mp.mpf(gamma)

    # Let z_plus = (s^2 / 2) * (d + i*(g + w))^2
    #     z_minus = (s^2 / 2) * (d + i*(g - w))^2
    # Then g_hat = (sqrt(2*pi)*s / 2) * (exp(z_plus) + exp(z_minus))
    z_plus = (s ** 2 / 2) * mp.mpc(d, g + w) ** 2
    z_minus = (s ** 2 / 2) * mp.mpc(d, g - w) ** 2

    val = (mp.sqrt(2 * mp.pi) * s / 2) * (mp.exp(z_plus) + mp.exp(z_minus))
    return mp.fabs(val) ** 2


def compute_prime_sum(sigma_u, omega_0, p_max=100000):
    """
    Computes 2 * sum_{p^k <= p_max} (log p / p^{k/2}) * f(log p^k).
    """
    s = mp.mpf(sigma_u)
    w = mp.mpf(omega_0)
    total_prime = mp.mpf(0)

    # Primes up to p_max
    primes = list(sympy.sieve.primerange(2, p_max))
    for p in primes:
        lp = mp.log(p)
        pk = p
        k = 1
        while pk <= p_max:
            x_k = k * lp
            f_val = gaussian_wavepacket_convolution(x_k, s, w)
            term = (lp / mp.sqrt(pk)) * f_val
            total_prime += 2 * term
            pk *= p
            k += 1

    return total_prime


def archimedean_integral(sigma_u, omega_0):
    """
    Computes the Archimedean gamma contribution to Weil's explicit formula:
      f(0)*log(pi) + int_0^infty [ (f(x) + f(-x)) / (2*sinh(x/2)) - 2*f(0)*exp(-x) / x ] dx
    For symmetric f(x):
      int_0^infty [ f(x)/sinh(x/2) - 2*f(0)*e^-x / x ] dx + f(0)*log(pi)
    """
    s = mp.mpf(sigma_u)
    w = mp.mpf(omega_0)
    f0 = gaussian_wavepacket_convolution(0, s, w)

    # Numerical quadrature on [0, 50 * s]
    def integrand(x):
        if x == 0:
            return 0
        fx = gaussian_wavepacket_convolution(x, s, w)
        sinh_half = mp.sinh(x / 2)
        # As x -> 0, fx/sinh(x/2) ~ f0/(x/2) = 2*f0/x, which cancels with 2*f0*e^-x / x ~ 2*f0/x
        return fx / sinh_half - 2 * f0 * mp.exp(-x) / x

    # Near zero Taylor expansion of integrand to avoid numerical singularity:
    # fx = f0 * (1 - x^2/(4*s^2) - w^2*x^2/2 + ...)
    # sinh(x/2) = x/2 * (1 + x^2/24 + ...)
    # fx/sinh(x/2) = (2*f0/x) * [ 1 - x^2 * (1/(4*s^2) + w^2/2 + 1/24) ]
    # 2*f0*e^-x / x = (2*f0/x) * [ 1 - x + x^2/2 ]
    # difference at x->0: 2*f0 * [ 1 - x * (1/4s^2 + w^2/2 + 13/24) ] -> 2*f0
    integral_val = mp.quad(integrand, [0, 20 * s], maxdegree=10)
    return f0 * mp.log(mp.pi) + integral_val


def main():
    print("=" * 85)
    print("CYCLE 112: WEIL'S QUADRATIC FUNCTIONAL ON GAUSSIAN WAVEPACKETS")
    print("=" * 85)

    # Test parameters:
    # sigma_u = 1.0 (width in log-space), omega_0 = 14.134725 (first Riemann zero gamma_1)
    sigma_u = mp.mpf("1.0")
    omega_0 = mp.mpf("14.13472514173469379045725198356247027078")

    f0 = gaussian_wavepacket_convolution(0, sigma_u, omega_0)
    print(f"Parameters: sigma_u = {float(sigma_u)}, omega_0 = {float(omega_0):.6f} (gamma_1)")
    print(f"Convolution origin: f(0) = {float(f0):.12e}")

    # 1. Arithmetic Prime Sum
    prime_sum = compute_prime_sum(sigma_u, omega_0, p_max=50000)
    print(f"Prime-power sum S_primes(f) = {float(prime_sum):.12e}")

    # 2. Archimedean Integral
    arch_val = archimedean_integral(sigma_u, omega_0)
    print(f"Archimedean contribution A(f) = {float(arch_val):.12e}")

    # Total Arithmetic / Geometric Weil Functional:
    # W(f) = A(f) - S_primes(f)
    W_arith = arch_val - prime_sum
    print(f"Arithmetic Weil functional W_arith = A(f) - S_primes = {float(W_arith):.12e}")

    # 3. Spectral Sum over first 20 Riemann zeros (each zero has multiplicity 2: +gamma and -gamma)
    # Zeros of Riemann zeta:
    gamma_zeros = [
        "14.13472514173469379",
        "21.02203963877155499",
        "25.01085758014568876",
        "30.42487612585951321",
        "32.93506158773918969",
        "37.58617815882567725",
        "40.91871901214749519",
        "43.32707328091499952",
        "48.00515088116715973",
        "49.77383247767230218",
    ]

    spectral_sum = mp.mpf(0)
    for g_str in gamma_zeros:
        g_val = mp.mpf(g_str)
        # Sum over rho = 1/2 + i*gamma and rho = 1/2 - i*gamma
        term_pos = g_hat_eval(0, g_val, sigma_u, omega_0)
        term_neg = g_hat_eval(0, -g_val, sigma_u, omega_0)
        spectral_sum += term_pos + term_neg

    print(f"Spectral sum over first 10 zero pairs = {float(spectral_sum):.12e}")

    # 4. Impact of a Hypothetical Off-Line Zero Quartet:
    # Suppose rho_0 = 1/2 + delta_0 + i*gamma_0 exists with delta_0 = 0.1 at gamma_0 = omega_0
    for delta_test in [0.0, 0.05, 0.1, 0.2]:
        val_off = (
            g_hat_eval(delta_test, omega_0, sigma_u, omega_0)
            + g_hat_eval(delta_test, -omega_0, sigma_u, omega_0)
            + g_hat_eval(-delta_test, omega_0, sigma_u, omega_0)
            + g_hat_eval(-delta_test, -omega_0, sigma_u, omega_0)
        )
        print(f"Quartet at delta={delta_test:.2f}, gamma=gamma_1: sum |g_hat|^2 = {float(val_off):.12e}")

    print("=" * 85)


if __name__ == "__main__":
    main()
