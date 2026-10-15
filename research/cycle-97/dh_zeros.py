import mpmath
from mpmath import mp
import numpy as np
import cmath

mp.dps = 30

def L_chi(s, chi_vals):
    # chi_vals is a list [chi(1), chi(2), chi(3), chi(4)]
    # L(s, chi) = 5^-s * sum_{a=1}^4 chi(a) zeta(s, a/5)
    term = mp.mpc(0)
    for a in range(1, 5):
        term += chi_vals[a-1] * mp.zeta(s, mp.mpf(a)/5)
    return (mp.mpf(5)**(-s)) * term

kappa = (mp.sqrt(10 - 2*mp.sqrt(5)) - 2) / (mp.sqrt(5) - 1)

chi = [mp.mpc(1), mp.mpc(0, 1), mp.mpc(0, -1), mp.mpc(-1)]
chi_bar = [mp.mpc(1), mp.mpc(0, -1), mp.mpc(0, 1), mp.mpc(-1)]

def DH(s):
    L1 = L_chi(s, chi)
    L2 = L_chi(s, chi_bar)
    c1 = (mp.mpf(1) - mp.mpc(0, 1)*kappa) / 2
    c2 = (mp.mpf(1) + mp.mpc(0, 1)*kappa) / 2
    return c1 * L1 + c2 * L2

# We need the Xi-analogue, which is real on the critical line.
# For a character mod q=5, the functional equation is:
# Lambda(s, chi) = (q/pi)^(s/2) Gamma((s+a)/2) L(s, chi)
# For odd character (chi(-1) = -1), a = 1.
# So Lambda(s, chi) = (5/pi)^(s/2) Gamma((s+1)/2) L(s, chi).
# The functional equation is Lambda(s, chi) = w_chi Lambda(1-s, chi_bar).
# For chi mod 5 (odd), w_chi = i * sqrt(5) / sum ... (Gauss sum).
# It's known that f(s) is constructed such that it has a symmetric functional equation.
# Let's just find the roots of DH(1/2 + i t).
# Since it might be complex, we can look at |DH(1/2 + i t)|^2 or find where real & imag parts vanish.
# Better: the functional equation means DH(1/2 + i t) = exp(-i theta(t)) * Real_Function(t).
# So Phase(DH(1/2 + i t)) is predictable, but to just find zeros, |DH|^2 is enough!

def find_zeros_DH():
    zeros = []
    # Scan t from 0 to 50
    t_vals = np.linspace(0, 50, 1000)
    for i in range(len(t_vals)-1):
        t1, t2 = t_vals[i], t_vals[i+1]
        v1 = DH(mp.mpc(0.5, t1))
        v2 = DH(mp.mpc(0.5, t2))
        
        # Check if phase wraps or |v| has a deep minimum?
        # A true zero crosses the origin in the complex plane.
        # Since DH(1/2+it) traces a curve passing THROUGH the origin.
        # So we can just check if the real and imag parts change sign or use a root finder.
        pass

# Let's just use mpmath.findroot
def test_roots():
    print("Finding first few zeros of Davenport-Heilbronn...")
    roots = []
    for guess in np.arange(2.0, 40.0, 0.5):
        try:
            # find root of DH(s) near 0.5 + i*guess
            r = mp.findroot(DH, mp.mpc(0.5, guess), solver='muller')
            if abs(r.imag - guess) < 1.0 and r.imag > 0:
                # check if we already have it
                is_new = True
                for existing in roots:
                    if abs(r - existing) < 1e-4:
                        is_new = False
                if is_new:
                    roots.append(r)
        except:
            pass
    
    # Sort by imaginary part
    roots.sort(key=lambda x: x.imag)
    for r in roots:
        print(f"Zero: {float(r.real):.6f} + {float(r.imag):.6f}i")

test_roots()
