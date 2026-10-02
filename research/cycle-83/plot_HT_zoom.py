import numpy as np
import matplotlib.pyplot as plt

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

def plot_HT_zoom(T):
    events = get_prime_powers(T)
    xi = np.linspace(10, 20, 2000)
    
    HT = np.log(np.pi) - 0.5 / np.cosh(np.pi * xi)
    for tk, ck in events:
        HT -= 2 * ck * np.cos(xi * tk)
        
    plt.plot(xi, HT, label=f"H_T(xi)")
    plt.axvline(x=14.1347, color='r', linestyle='--', label="Zero at 14.13")
    plt.axhline(y=0, color='k', linewidth=0.5)
    plt.title(f"H_T(xi) near first zero for T={T}")
    plt.xlabel("xi")
    plt.ylabel("H_T(xi)")
    plt.legend()
    plt.grid(True)
    plt.savefig(f"HT_zoom_{T}.png")
    plt.clf()

plot_HT_zoom(8.0)
plot_HT_zoom(12.0)
