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
    return events

def plot_HT(T):
    events = get_prime_powers(T)
    xi = np.linspace(0, 50, 10000)
    
    HT = np.log(np.pi) - 0.5 / np.cosh(np.pi * xi)
    for tk, ck in events:
        HT -= 2 * ck * np.cos(xi * tk)
        
    plt.plot(xi, HT)
    plt.title(f"H_T(xi) for T={T}")
    plt.xlabel("xi")
    plt.ylabel("H_T(xi)")
    plt.grid(True)
    plt.savefig(f"HT_{T}.png")
    plt.clf()

plot_HT(2.0)
plot_HT(4.0)
plot_HT(6.0)
plot_HT(8.0)
