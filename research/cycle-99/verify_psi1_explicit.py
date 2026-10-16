import mpmath as mp

mp.mp.dps = 50

# 1. Verify the exact explicit formula for psi_1(t) = int_0^t psi(u) du:
# By Ingham (1932, Thm 28, p. 73) / Davenport (Ch. 17):
#   psi_1(t) - t^2/2 = - sum_rho t^(rho+1) / (rho*(rho+1)) - t*log(2*pi) - zeta'(0)/zeta(0) + sum_{m=1}^inf t^(1-2m)/(2m*(2m-1))
# Note: zeta'(0)/zeta(0) = log(2*pi), wait: let's check the constant term in psi_1(t) numerically at t = 10, 20, 50!

# Let's check by numerical integration of psi(u) - u on [0, t] vs the explicit formula!
from sympy import factorint

def von_mangoldt(n):
    fac = factorint(n)
    if len(fac) == 1:
        p = list(fac.keys())[0]
        return mp.log(p)
    return mp.mpf(0)

def exact_psi1(t):
    """Exact value of int_0^t psi(u) du = sum_{n <= t} Lambda(n) * (t - n)."""
    total = mp.mpf(0)
    for n in range(2, int(t) + 1):
        lam = von_mangoldt(n)
        if lam != 0:
            total += lam * (t - n)
    return total

# Sum over first 200 zeros to check the explicit formula for psi_1(t) at t = 10.5
t_test = mp.mpf('10.5')
zero_sum = mp.mpf(0)
for k in range(1, 101):
    rho = mp.zetazero(k)
    term = t_test**(rho + 1) / (rho * (rho + 1))
    zero_sum += 2 * mp.re(term)

trivial_sum = mp.mpf(0)
for m in range(1, 30):
    trivial_sum += t_test**(1 - 2*m) / (2*m * (2*m - 1))

# Note: by residue theorem on (-1/(s(s+1))) * (zeta'(s)/zeta(s)) * t^(s+1):
# Poles of (-zeta'(s)/zeta(s)) * t^(s+1) / (s(s+1)):
#   s = 1: residue is t^2 / 2
#   s = rho: residue is -t^(rho+1) / (rho(rho+1))
#   s = -2m (m >= 1): residue is -t^(1-2m) / (-2m(-2m+1)) = -t^(1-2m) / (2m(2m-1))
#   s = 0: pole of order 1 from 1/s, residue is -(zeta'(0)/zeta(0)) * t^1 / 1 = -log(2*pi) * t
#   s = -1: pole of order 1 from 1/(s+1), residue is -(zeta'(-1)/zeta(-1)) * t^0 / (-1) = +zeta'(-1)/zeta(-1)!
c_minus1 = mp.diff(mp.zeta, -1) / mp.zeta(-1)
rhs_explicit = t_test**2 / 2 - zero_sum - t_test * mp.log(2 * mp.pi) + c_minus1 - trivial_sum
lhs_exact = exact_psi1(t_test)

print(f"At t = {float(t_test)}:")
print(f"  Exact psi_1(t)      = {mp.nstr(lhs_exact, 15)}")
print(f"  Explicit formula    = {mp.nstr(rhs_explicit, 15)}")
print(f"  Difference (100 z)  = {mp.nstr( abs(lhs_exact - rhs_explicit), 8 )}")

# 2. Now verify the bound on sum_rho 1 / |rho * (rho + 1)| for Re(rho) = 1/2:
# Notice that for rho = 1/2 + i*gamma:
#   |rho * (rho + 1)| = sqrt((1/4 + gamma^2) * (9/4 + gamma^2)) > 1/4 + gamma^2 = |rho|^2 = |rho * (1 - rho)|!
# Wait: since |rho * (rho + 1)| > |rho|^2 for ALL Re(rho) = 1/2,
#   sum_{Re(rho)=1/2} 1 / |rho * (rho + 1)| < sum_rho 1 / |rho|^2 = 2 + gamma - log(4*pi) = 0.04619141793!
# We can even compute sum_rho 1 / |rho * (rho + 1)| more tightly:
s_rho2 = 2 + mp.euler - mp.log(4 * mp.pi)
# Subtract the improvement on the first 50 pairs of zeros where sqrt((1/4+g^2)(9/4+g^2)) > (1/4+g^2):
diff_50 = mp.mpf(0)
for k in range(1, 51):
    g = mp.im(mp.zetazero(k))
    diff_50 += 2 * (1 / (mp.mpf('0.25') + g**2) - 1 / mp.sqrt((mp.mpf('0.25') + g**2) * (mp.mpf('2.25') + g**2)))
s_rho_rho1 = s_rho2 - diff_50
print(f"\nExact sum_rho 1/|rho|^2          = {mp.nstr(s_rho2, 12)}")
print(f"Tighter bound sum 1/|rho(rho+1)| <= {mp.nstr(s_rho_rho1, 12)}")

# 3. Verify tail sum for |gamma| > T0 = 3e12:
T0 = mp.mpf('3e12')
tail_T0 = (mp.log(T0 / (2 * mp.pi)) + 1) / (mp.pi * T0) + (4 * mp.log(T0) + 1) / T0**2
print(f"Unconditional tail sum_{{|gamma| > 3e12}} 1/|rho(rho+1)| <= {mp.nstr(tail_T0, 10)}")
