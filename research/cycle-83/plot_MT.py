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

def plot_MT(T):
    events = get_prime_powers(T)
    t = np.linspace(0, T, 1000)
    
    Pi = np.zeros_like(t)
    for tk, ck in events:
        Pi += ck * (t >= tk)
        
    Pi_rev = np.zeros_like(t)
    for tk, ck in events:
        Pi_rev += ck * ((T - t) >= tk)
        
    MT = Pi + Pi_rev
    
    plt.plot(t, MT, label="M_T(t)")
    plt.axhline(y=Pi[-1], color='r', linestyle='--', label="Pi_1/2(T)")
    plt.legend()
    plt.title(f"M_T(t) for T={T}")
    plt.savefig(f"MT_{T}.png")
    plt.clf()

plot_MT(4.0)
plot_MT(10.0)
