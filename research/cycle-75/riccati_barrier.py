import math
from scipy.integrate import solve_ivp

def V_arch(t):
    # W_arch(t) = - e^{|t|/2} / (2 sinh |t|)
    # V_arch(t) = - W_arch(2t) = e^t / (2 sinh 2t)
    return math.exp(t) / (2.0 * math.sinh(2*t))

def riccati_deriv(t, R):
    return V_arch(t) * (1 - R**2)

# List of impulses: (time, jump_c)
# Jump map: R_new = (R_old + tanh(c)) / (1 + R_old * tanh(c))
# Note: In discrete peeling we saw r_1 = c. The Möbius parameter is alpha = tanh(c).
# Actually, the exact impulse from delta function V(t) = c delta(t-t0) gives jump c.
# Here the explicit formula gives w(t) = - c delta, so V(t) = -w(2t) = c/2 delta(x - tau/2).
# Wait, let's just use the exact coefficients to see the qualitative barrier effect.

primes = [
    (math.log(2), -math.log(2)/math.sqrt(2)),
    (math.log(3), -math.log(3)/math.sqrt(3)),
    (math.log(4), -math.log(2)/2.0),
    (math.log(5), -math.log(5)/math.sqrt(5)),
]

R = 0.0
t_current = 0.1 # Start slightly above 0 to avoid sinh(0) pole

print(f"{'Time':<10} | {'Event':<15} | {'R before':<10} | {'R after':<10}")
print("-" * 55)

for t_impulse, c in primes:
    # Evolve from t_current to t_impulse
    sol = solve_ivp(riccati_deriv, [t_current, t_impulse], [R], max_step=0.01)
    R_before = sol.y[0][-1]
    
    # Apply jump
    alpha = math.tanh(c)
    R_after = (R_before + alpha) / (1 + R_before * alpha)
    
    print(f"{t_impulse:<10.5f} | Prime {math.exp(t_impulse):.1f}        | {R_before:<10.5f} | {R_after:<10.5f}")
    
    R = R_after
    t_current = t_impulse
