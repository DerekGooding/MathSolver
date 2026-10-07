import sys
import os
import math
import numpy as np
import scipy.linalg
from scipy.integrate import quad

sys.path.append(os.path.abspath('research/cycle-92'))
from weil_form import weil_matrix_float

def arch_kern(u):
    if u == 0: return -2.5
    u = abs(u)
    return math.exp(-2*u)/u - 2*math.exp(-u/2)/(1-math.exp(-2*u))

def compute_epsilon(a, M):
    Q, R, A, B, w, T = weil_matrix_float(a, M)
    C = np.vstack((A, B))
    U, S, Vh = scipy.linalg.svd(C)
    V = Vh[2:].T  
    
    # We want max || (I - P_M) g || for f_M in V_M, ||f_M||=1
    # g(x) = int K_arch(x-y) f_M(y) dy - log(pi) f_M(x) - sqrt(2)*log(2)/2 * (f_M(x-L) + f_M(x+L))
    # where L = log(2).
    # Since f_M is constant on each interval, (I - P_M) f_M = 0.
    # So (I - P_M) g = (I - P_M) [ int K_arch(x-y) f_M(y) dy - sqrt(2)*log(2)/2 * (f_M(x-L) + f_M(x+L)) ]
    
    # Let K_op f = int K_arch(x-y) f(y) dy
    # Let S_op f = f(x-L) + f(x+L)
    # We want the operator norm of (I - P_M) (K_op - c S_op) restricted to V_M.
    pass

print("Script compiled.")
