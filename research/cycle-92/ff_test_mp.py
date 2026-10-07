"""60-digit rerun of ff_test.py (float64 version is round-off-limited: basis weights q^{n/2}).
Primitive restriction via P R P with P = I - U U^T (U orthonormal basis of span{A,B}); this adds two
exact zeros, so we report the min over the N-2 eigenvalues of largest |value| ... simpler: we report
the min eigenvalue of U_perp^T R U_perp computed from a full orthonormal completion."""
import mpmath as mp, math
mp.mp.dps = 60


def run(name, betas, q, g, Ns):
    q = mp.mpf(q)
    alphas = [mp.mpc(b) * mp.sqrt(q) for b in betas]
    for N in Ns:
        Nk = lambda k: mp.re(q ** k + 1 - sum(a ** k for a in alphas))
        r = [mp.mpf(2 * g - 2)] + [-Nk(k) * q ** (-mp.mpf(k) / 2) for k in range(1, N)]
        R = mp.matrix(N, N); Q = mp.matrix(N, N); Z = mp.matrix(N, N)
        A = [q ** (mp.mpf(n) / 2) for n in range(N)]; B = [q ** (-mp.mpf(n) / 2) for n in range(N)]
        for i in range(N):
            for j in range(N):
                R[i, j] = r[abs(i - j)]
                Q[i, j] = R[i, j] + A[i] * B[j] + A[j] * B[i]
                Z[i, j] = mp.re(sum(mp.mpc(b) ** (i - j) for b in betas))
        err = max(abs(Q[i, j] - Z[i, j]) for i in range(N) for j in range(N))
        # orthonormal completion: columns A, B, e_0..e_{N-1} -> Gram-Schmidt
        vecs = [mp.matrix(A), mp.matrix(B)] + [mp.matrix([1 if k == m else 0 for k in range(N)]) for m in range(N)]
        basis = []
        for v in vecs:
            for u in basis:
                v = v - (u.T * v)[0] * u
            nv = mp.norm(v)
            if nv > mp.mpf(10) ** (-40):
                basis.append(v / nv)
            if len(basis) == N:
                break
        W = mp.matrix(N, N - 2)
        for c in range(N - 2):
            for k in range(N):
                W[k, c] = basis[c + 2][k]
        eq = sorted(mp.eigsy(Q, eigvals_only=True)); er = sorted(mp.eigsy(R, eigvals_only=True))
        ep = sorted(mp.eigsy(W.T * R * W, eigvals_only=True))
        tol = mp.mpf(10) ** (-40) * max(1, max(abs(x) for x in eq))
        print(f"{name:26s} N={N:3d} |Q-Z|={mp.nstr(err,3):>8s} minQ={mp.nstr(eq[0],4):>11s} "
              f"negR={sum(1 for x in er if x < -tol)} minPrim={mp.nstr(ep[0],4):>11s}")


a = 7; q = 101
b = mp.mpc(a, mp.sqrt(4 * q - a * a)) / 2 / mp.sqrt(q)
run("elliptic q=101 a=7", [b, mp.conj(b)], 101, 1, [4, 8, 16, 24])
run("genus-2 RH model q=5", [mp.expj(t) for t in (mp.mpf("0.7"), -mp.mpf("0.7"), mp.mpf("2.1"), -mp.mpf("2.1"))], 5, 2, [4, 8, 16, 24])
for rad in ("1.3", "1.05", "1.01"):
    bb = mp.mpf(rad) * mp.expj(mp.mpf("0.7"))
    run(f"fake |beta|={rad} q=5", [bb, mp.conj(bb), 1 / bb, 1 / mp.conj(bb)], 5, 2, [4, 8, 16, 24])
