import sys
import os
sys.path.append(os.path.abspath('research/cycle-92'))
from weil_form import weil_matrix_float
import numpy as np
import scipy.linalg

def check_eig_float(a, M):
    Q, R, A, B, w, T = weil_matrix_float(a, M)
    
    C = np.vstack((A, B))
    U, S, Vh = scipy.linalg.svd(C)
    V = Vh[2:].T
    
    R_V = V.T @ R @ V
    
    eigs = scipy.linalg.eigvalsh(R_V)
    min_eig = eigs[0] / float(w)
    
    Q_eigs = scipy.linalg.eigvalsh(Q)
    min_Q = Q_eigs[0] / float(w)
    print(f"M={M:3d}, a={a}, min_R_V={min_eig:10.7f}, min_Q={min_Q:10.7f}")

for m in [16, 32, 64, 128, 256, 512, 1024, 2048]:
    check_eig_float(0.5, m)
