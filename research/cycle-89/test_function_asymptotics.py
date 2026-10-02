import mpmath as mp
import sys

mp.dps = 50

def analyze_asymptotics(gamma, delta, T_values):
    print(f"Analyzing asymptotics for gamma={gamma}, delta={delta}")
    
    for T in T_values:
        # u(t) = e^{-i\gamma t - \delta t}
        # v(t) = e^{-i\gamma t + \delta t}
        
        # Norms
        norm_u_sq = (1 - mp.exp(-2*delta*T)) / (2*delta)
        norm_v_sq = (mp.exp(2*delta*T) - 1) / (2*delta)
        
        norm_u = mp.sqrt(norm_u_sq)
        norm_v = mp.sqrt(norm_v_sq)
        
        # f(t) = ||v|| e^{-i\gamma t - \delta t} - ||u|| e^{-i\gamma t + \delta t}
        
        # a = f_hat(-\gamma + i\delta) = int_0^T f(t) e^{i\gamma t + \delta t} dt
        # f(t) e^{i\gamma t + \delta t} = ||v|| - ||u|| e^{2\delta t}
        a = norm_v * T - norm_u * (mp.exp(2*delta*T) - 1) / (2*delta)
        
        # b = f_hat(-\gamma - i\delta) = int_0^T f(t) e^{i\gamma t - \delta t} dt
        # f(t) e^{i\gamma t - \delta t} = ||v|| e^{-2\delta t} - ||u||
        b = norm_v * (1 - mp.exp(-2*delta*T)) / (2*delta) - norm_u * T
        
        orbit_term = a * mp.conj(b)
        
        # f_hat(z) = int_0^T f(t) e^{-izt} dt
        def f_hat(z):
            # int e^{-i\gamma t - \delta t - i z t} dt = int e^{-i(\gamma+z)t - \delta t} dt
            c1 = -mp.j * (gamma + z) - delta
            term1 = norm_v * (mp.exp(c1 * T) - 1) / c1 if not mp.almosteq(c1, 0) else norm_v * T
            
            c2 = -mp.j * (gamma + z) + delta
            term2 = norm_u * (mp.exp(c2 * T) - 1) / c2 if not mp.almosteq(c2, 0) else norm_u * T
            
            return term1 - term2
            
        f_hat_minus_i_half = f_hat(mp.mpc(0, -0.5))
        f_hat_plus_i_half = f_hat(mp.mpc(0, 0.5))
        
        phi_1 = f_hat_minus_i_half * mp.conj(f_hat_plus_i_half)
        
        print(f"T = {T}:")
        print(f"  Orbit term a*b: {orbit_term}")
        print(f"  Log(Orbit) / T: {mp.log(mp.fabs(orbit_term)) / T}")
        print(f"  Pole term Phi(1): {phi_1}")
        print(f"  Log(Phi(1)) / T: {mp.log(mp.fabs(phi_1)) / T}")
        print(f"  Expected Log(Orbit)/T: {3*delta}")
        print(f"  Expected Log(Phi(1))/T: {2*delta + 0.5}")
        print("-" * 50)

analyze_asymptotics(14.1347251417346937905, 0.2, [10, 20, 30, 40, 50])
