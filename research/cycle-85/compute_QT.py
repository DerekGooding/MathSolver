import numpy as np
from scipy.special import digamma
import matplotlib.pyplot as plt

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

def W_prime(xi_center):
    discrete_sum = 0
    for tk, ck in events:
        gx = np.exp(1j * xi_center * tk) * (T - tk)
        discrete_sum += 2 * ck * np.real(gx)
    return discrete_sum

def pole_term(xi_center):
    # f(t) = exp(i * xi_center * t)
    # hat_f(z) = int_0^T exp(i * xi_center * t) exp(-i z t) dt = (exp(i(xi_center - z)T) - 1) / i(xi_center - z)
    # Phi(1) = hat_f(i/2) * conj(hat_f(-i/2))
    # hat_f(i/2) corresponds to z = i/2 -> i(xi_center - i/2) = 1/2 + i xi_center
    val1 = (np.exp((0.5 + 1j * xi_center) * T) - 1) / (0.5 + 1j * xi_center)
    # conj(hat_f(-i/2)) -> hat_f(-i/2) has z = -i/2 -> i(xi_center + i/2) = -1/2 + i xi_center
    val2_conj = np.conj((np.exp((-0.5 + 1j * xi_center) * T) - 1) / (-0.5 + 1j * xi_center))
    phi1 = val1 * val2_conj
    return 2 * np.real(phi1)

def W_c_approx(xi_center):
    # Exact integral of |f_hat(xi)|^2 S_true(xi) dxi / 2pi
    # Since |f_hat(xi)|^2 is concentrated around xi_center with integral T
    # S_true(xi) = -0.5 * log(pi) + 0.5 * Re(digamma(0.25 + i xi/2))
    s = 0.25 + 1j * xi_center / 2
    gamma_term = 0.5 * np.real(digamma(s))
    s_true = -0.5 * np.log(np.pi) + gamma_term
    return s_true * T

def Q_T(xi_center):
    return pole_term(xi_center) + W_c_approx(xi_center) - W_prime(xi_center)

xi_vals = np.linspace(10, 20, 1000)
QT_vals = [Q_T(xi) for xi in xi_vals]
pole_vals = [pole_term(xi) for xi in xi_vals]
Wc_vals = [W_c_approx(xi) for xi in xi_vals]
Wp_vals = [W_prime(xi) for xi in xi_vals]

print(f"At gamma=14.1347: QT={Q_T(14.1347):.2f}, Pole={pole_term(14.1347):.2f}, W_c={W_c_approx(14.1347):.2f}, W_prime={W_prime(14.1347):.2f}")

plt.plot(xi_vals, QT_vals, label="Q_T[f]")
plt.plot(xi_vals, pole_vals, label="Pole Term", linestyle=':')
plt.plot(xi_vals, Wc_vals, label="W_c", linestyle=':')
plt.plot(xi_vals, [-w for w in Wp_vals], label="-W_prime", linestyle=':')
plt.axvline(x=14.1347, color='r', linestyle='--')
plt.axhline(y=0, color='k', linewidth=0.5)
plt.legend()
plt.title(f"Components of Q_T[f] for f(t)=exp(i xi t) at T={T}")
plt.savefig("QT_components.png")
