"""Signature sweep of the finite-section Weil form (zeta) and a Davenport-Heilbronn control.

Reported per (support width 2a, basis size M):
  minQ   : min eigenvalue of Q/w  (Rayleigh quotient w.r.t. ||f||_{L^2}); RH  =>  minQ >= 0 exactly
           (step functions form a genuine subspace of L^2, so there is no discretization error in the SIGN)
  negR   : # negative eigenvalues of R = Q - poles on the full section  (Hodge-index analogue predicts 1)
  minPrim: min eigenvalue of R on the primitive subspace {int f e^{-u/2} = int f e^{u/2} = 0}
Tolerance for "negative": -1e-9 * max|eig| (float64 backend).
"""
import sys, math, json
import numpy as np
from scipy.linalg import eigh, null_space
from weil_form import weil_matrix_float, log_deriv_coeffs


def analyse(Q, R, A, B, w, poles=True):
    eq = eigh(Q / w, eigvals_only=True)
    tol = 1e-9 * max(abs(eq).max(), 1.0)
    out = {"minQ": float(eq[0]), "negQ": int((eq < -tol).sum()), "tol": tol}
    if poles:
        er = eigh(R / w, eigvals_only=True)
        out["negR"] = int((er < -tol).sum())
        out["minR"] = float(er[0])
        N = null_space(np.vstack([A, B]))
        ep = eigh(N.T @ (R / w) @ N, eigvals_only=True)
        out["minPrim"] = float(ep[0])
        out["negPrim"] = int((ep < -tol).sum())
    return out


def zeta_sweep():
    rows = []
    for width in [0.5, 0.69, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0, 8.0]:
        for M in [8, 16, 32, 64]:
            Q, R, A, B, w, T = weil_matrix_float(width / 2, M)
            r = analyse(Q, R, A, B, w)
            r.update(width=width, M=M)
            rows.append(r)
            print(json.dumps(r)); sys.stdout.flush()
    return rows


def dh_coeffs(N):
    s5 = math.sqrt(5)
    kappa = (math.sqrt(10 - 2 * s5) - 2) / (s5 - 1)
    tbl = {0: 0.0, 1: 1.0, 2: kappa, 3: -kappa, 4: -1.0}
    a = [0.0] + [tbl[n % 5] for n in range(1, N + 1)]
    return log_deriv_coeffs(a, N)


def chi_coeffs(N):  # real character mod 5 (Legendre symbol), even: control with true GRH-expected behaviour
    tbl = {0: 0.0, 1: 1.0, 2: -1.0, 3: -1.0, 4: 1.0}
    a = [0.0] + [tbl[n % 5] for n in range(1, N + 1)]
    return log_deriv_coeffs(a, N)


def dh_sweep():
    rows = []
    for width in [2.0, 4.0, 6.0, 8.0, 10.0, 12.0]:
        N = int(math.exp(width)) + 2
        cdh, cchi = dh_coeffs(N), chi_coeffs(N)
        M = max(64, int(width / 0.02))
        Qd, _, _, _, w, _ = weil_matrix_float(width / 2, M, kind="L", coeffs=cdh, q=5.0, kappa=1)
        Qc, _, _, _, w, _ = weil_matrix_float(width / 2, M, kind="L", coeffs=cchi, q=5.0, kappa=0)
        Qz, Rz, A, B, w, _ = weil_matrix_float(width / 2, M)
        r = {"width": width, "M": M,
             "DH": analyse(Qd, None, None, None, w, poles=False),
             "chi5": analyse(Qc, None, None, None, w, poles=False),
             "zeta": analyse(Qz, Rz, A, B, w)}
        rows.append(r)
        print(json.dumps(r)); sys.stdout.flush()
    return rows


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "zeta"
    rows = zeta_sweep() if which == "zeta" else dh_sweep()
    json.dump(rows, open(f"sweep_{which}.json", "w"), indent=1)
