import math
from scipy.special import digamma

def m(r):
    return digamma(0.25 + 0.5j*r).real - math.log(math.pi)

def m_tilde(r):
    return m(r) - math.sqrt(2)*math.log(2)

def check_bound(M, R1):
    w = 1.0 / M
    m_min = m_tilde(0)
    m_R1 = m_tilde(R1)
    
    # integral of r^2 from -R1 to R1 is 2/3 R1^3
    # bound on |hat{delta}(r)|^2 is r^2 w^2 a / 2 = r^2 w^2 / 4
    # so integral is <= (w^2 / 4) * (2/3) R1^3 = w^2 R1^3 / 6
    int_bound = (w**2 * R1**3) / 6.0
    
    # R(delta) >= m_R1 - (m_R1 - m_min) * int_bound / (2*pi)
    term2 = (m_R1 - m_min) * int_bound / (2 * math.pi)
    return m_R1 - term2

print("m_tilde(0) =", m_tilde(0))
for M in [64, 128, 256, 512]:
    best_val = -100
    best_R1 = 0
    for R1 in range(10, 100):
        val = check_bound(M, R1)
        if val > best_val:
            best_val = val
            best_R1 = R1
    print(f"M={M}: max R_delta bound is {best_val:.5f} at R1={best_R1}")
