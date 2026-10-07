import sys
import os
sys.path.append(os.path.abspath('research/cycle-92'))
from weil_form import weil_matrix_mp
import mpmath as mp
import numpy as np
import scipy.linalg

def check_eig(a, M):
    Q, R, A, B, w, T = weil_matrix_mp(a, M, dps=60)
    # Convert to float for eigenanalysis
    R_f = np.array(R.tolist(), dtype=float)
    A_f = np.array([float(x) for x in A])
    B_f = np.array([float(x) for x in B])
    
    C = np.vstack((A_f, B_f))
    U, S, Vh = scipy.linalg.svd(C)
    V = Vh[2:].T
    
    R_V = V.T @ R_f @ V
    
    eigs = scipy.linalg.eigvalsh(R_V)
    min_eig = eigs[0] / float(w)
    print(f"M={M}, a={a}, min_eig={min_eig}")

check_eig(0.5, 16)
check_eig(0.5, 32)
check_eig(0.5, 64)
