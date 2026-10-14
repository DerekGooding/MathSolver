"""
Cycle 98, Step 1b: direct evaluation of H_t(z) near the gamma_34/gamma_35 pair, in standard units.

H_t(z) = int_0^inf e^{t u^2} Phi(u) cos(z u) du (Rodgers-Tao), zeros of H_0 at z = 2*gamma.

Method: Gauss-Legendre on [0, U] with nodes, weights and Phi(u_i) computed ONCE at 60 digits
(the nodes do not depend on t or z). Phi(1.1) ~ 1e-106, so U = 1.1 truncates far below the
~1e-38 size of H near z = 222.

Root finding: sign-change scan on a grid, then bracketed refinement. Each root is reported with
|H| / (local max |H| on the grid) so "near zero" is judged against the local scale.
Collision: solve H = dH/dz = 0 jointly for (z, t), which gives t_c with no extrapolation.
"""
import sys
from mpmath import mp, mpf
from mpmath.calculus.quadrature import GaussLegendre

mp.dps = 60
U = mpf("1.1")


def Phi(u):
    s = mpf(0)
    for n in range(1, 60):
        e = mp.exp(-mp.pi * n * n * mp.exp(4 * u))
        term = (2 * mp.pi ** 2 * n ** 4 * mp.exp(9 * u) - 3 * mp.pi * n * n * mp.exp(5 * u)) * e
        s += term
        if abs(term) < mpf(10) ** -120:
            break
    return s


def build(degree):
    raw = GaussLegendre(mp).calc_nodes(degree, mp.prec)
    nodes = []
    for x, w in raw:
        u = (x + 1) * U / 2
        nodes.append((u, w * U / 2 * Phi(u), u * u))
    return nodes


class HT:
    def __init__(self, degree):
        self.nodes = build(degree)
        self._t = None

    def _setT(self, t):
        if self._t != t:
            self._t = t
            self.cw = [(u, wp * mp.exp(t * u2)) for (u, wp, u2) in self.nodes]

    def H(self, t, z):
        self._setT(mpf(t))
        return mp.fsum(c * mp.cos(z * u) for u, c in self.cw)

    def Hz(self, t, z):
        self._setT(mpf(t))
        return -mp.fsum(c * u * mp.sin(z * u) for u, c in self.cw)


def roots_in_window(h, t, a=mpf("221.6"), b=mpf("224.6"), n=60):
    xs = [a + (b - a) * k / n for k in range(n + 1)]
    vals = [h.H(t, x) for x in xs]
    scale = max(abs(v) for v in vals)
    roots = []
    for k in range(n):
        if vals[k] == 0 or vals[k] * vals[k + 1] < 0:
            r = mp.findroot(lambda x: h.H(t, x) / scale, (xs[k], xs[k + 1]), solver="anderson")
            roots.append((r, abs(h.H(t, r)) / scale))
    return roots, scale


if __name__ == "__main__":
    T_LIST = [0.0, -0.05, -0.20, -0.30, -0.35, -0.36, -0.37, -0.375, -0.38]
    h8 = HT(8)    # 384 nodes
    h9 = HT(9)    # 768 nodes
    print(f"nodes: {len(h8.nodes)} / {len(h9.nodes)}"); sys.stdout.flush()

    # Quadrature convergence check
    for t in [0.0, -0.38]:
        r8, _ = roots_in_window(h8, t)
        r9, _ = roots_in_window(h9, t)
        print(f"[conv] t={t}: deg8 roots {[mp.nstr(r, 12) for r, _ in r8]}  deg9 roots {[mp.nstr(r, 12) for r, _ in r9]}")
        sys.stdout.flush()

    h = h9
    print("t, roots in [221.6, 224.6] (root, |H|/local scale), local scale")
    for t in T_LIST:
        rs, scale = roots_in_window(h, t)
        txt = "  ".join(f"{mp.nstr(r, 10)} ({mp.nstr(res, 2)})" for r, res in rs)
        gap = mp.nstr(rs[1][0] - rs[0][0], 8) if len(rs) == 2 else "n/a"
        print(f"t={t:+.3f}: {txt}  gap={gap}  scale={mp.nstr(scale, 3)}")
        sys.stdout.flush()

    # Double root: H = H_z = 0 in (z, t). Normalize by the local scale at t = -0.38.
    _, s = roots_in_window(h, -0.38)
    f = lambda z, t: (h.H(t, z) / s, h.Hz(t, z) / s)
    zc, tc = mp.findroot(f, (mpf("223.27"), mpf("-0.385")), verify=False)
    res = f(zc, tc)
    print(f"DOUBLE ROOT: z_c = {mp.nstr(zc, 12)}, t_c = {mp.nstr(tc, 12)}, residuals = {mp.nstr(res[0], 3)}, {mp.nstr(res[1], 3)}")
    # Check: just past t_c the pair should be gone from the real line
    rs, _ = roots_in_window(h, tc - mpf("0.002"))
    print(f"t = t_c - 0.002: {len(rs)} real roots in window: {[mp.nstr(r, 10) for r, _ in rs]}")
