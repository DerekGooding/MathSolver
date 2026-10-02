import numpy as np

T = 12.0
s = 0
for k in range(1, 1000):
    c = -2 * k - 0.5
    # integral of (T - x) e^{cx} from 0 to T is:
    # [ (T-x) e^{cx}/c ] - int -e^{cx}/c = -T/c + (e^{cT} - 1)/c^2
    # Since we integrate from -T to T:
    # int_{-T}^0 (T+x) e^{cx} dx = int_0^T (T-x) e^{-cx} dx
    # So total is:
    # -T/c + (e^{cT} - 1)/c^2 + T/c + (e^{-cT} - 1)/c^2
    # = (e^{cT} + e^{-cT} - 2) / c^2
    val = (np.exp(c*T) + np.exp(-c*T) - 2) / c**2
    s += val

print('Exact Trivial Zeros:', s)
