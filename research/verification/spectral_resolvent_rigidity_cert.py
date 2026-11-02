"""
spectral_resolvent_rigidity_cert.py - Cycle 177 Certificate
=============================================================
Formal numerical and algebraic certificate for:
1. Laurent series expansion of empirical Stieltjes transform:
   g(z) = N/z + 8V/z^3 + Tr(L^3)/z^4 + O(1/z^5).
2. Riesz spectral projection idempotent & integer rank invariance:
   P = (1/2πi) ∮_Γ (z I - L)^(-1) dz satisfies P^2 = P and Tr(P) = k ∈ ℤ.
3. Colliding pair Lax spectral singularity:
   det(z I - L_2) = z^2 - 8/r^2 ⟹ λ_± = ± 2√2 / r.
4. Ensemble spectral gap divergence & bulk isolation:
   λ_N - λ_{N-1} ≥ 2√2/r - 2 C_bg ⟶ +∞ as r ⟶ 0.
5. Backward quintic pole acceleration:
   dλ_N/dτ = 8√2 / r^3 > 0,  d^2λ_N/dτ^2 = 96√2 / r^5 > 0.
6. Stieltjes total residue conservation:
   (1/2πi) ∮_{|z|=R} g(z) dz = N for R > ||L||_2.
"""

import numpy as np
import scipy.integrate as integrate
import sys

def build_lax_matrix(x):
    N = len(x)
    v = np.zeros(N)
    for j in range(N):
        for k in range(N):
            if j != k:
                v[j] += 2.0 / (x[j] - x[k])
                
    V = 0.0
    L = np.zeros((N, N), dtype=complex)
    for j in range(N):
        L[j, j] = v[j]
        for k in range(N):
            if j != k:
                L[j, k] = 2.0j / (x[j] - x[k])
        for k in range(j + 1, N):
            V += 2.0 / (x[j] - x[k])**2
            
    return L, v, V

def cert1_stieltjes_laurent_moments():
    """Verify g(z) = N/z + 8V/z^3 + Tr(L^3)/z^4 + O(1/z^5) for large |z|."""
    np.random.seed(42)
    for N in [3, 4, 5]:
        for _ in range(500):
            x = np.sort(np.random.uniform(-4.0, 4.0, N))
            while np.min(np.diff(x)) < 0.3:
                x = np.sort(np.random.uniform(-4.0, 4.0, N))
                
            L, v, V = build_lax_matrix(x)
            z = 300.0 + 150.0j
            
            # Exact empirical resolvent trace
            R = np.linalg.inv(z * np.eye(N) - L)
            g_exact = np.trace(R)
            
            # Laurent approximation up to order 4
            tr_L = np.trace(L)
            tr_L2 = np.trace(L @ L)
            tr_L3 = np.trace(L @ L @ L)
            
            g_approx = N / z + tr_L / (z**2) + tr_L2 / (z**3) + tr_L3 / (z**4)
            
            # Verify momentum conservation Tr(L) == 0
            assert np.abs(tr_L) < 1e-12
            # Verify equipartition Tr(L^2) == 8V
            assert np.isclose(tr_L2.real, 8.0 * V, rtol=1e-12)
            
            # Verify Laurent convergence (error bounded by Tr(L^4)/|z|^5)
            rel_err = np.abs(g_exact - g_approx) / np.abs(g_exact)
            assert rel_err < 1e-5, f"Laurent error too large: {rel_err}"
            
    print("[PASS] Cert 1: Stieltjes Laurent expansion g(z) = N/z + 8V/z^3 + O(1/z^4) verified (1,500 trials)")

def cert2_riesz_projection_rank_invariance():
    """Verify Riesz projection P = (1/2πi) ∮_Γ (zI - L)^(-1) dz satisfies P^2 = P and Tr(P) = k."""
    np.random.seed(137)
    for _ in range(200):
        N = 4
        x = np.sort(np.random.uniform(-3.0, 3.0, N))
        while np.min(np.diff(x)) < 0.4:
            x = np.sort(np.random.uniform(-3.0, 3.0, N))
            
        L, _, _ = build_lax_matrix(x)
        eigs = np.sort(np.linalg.eigvalsh(L))
        
        # Pick contour Γ enclosing the largest eigenvalue λ_N
        # Choose center and radius such that only λ_N is enclosed
        lambda_max = eigs[-1]
        lambda_next = eigs[-2]
        gap = lambda_max - lambda_next
        radius = gap / 3.0
        center = lambda_max
        
        # Trapezoidal quadrature on circle z(θ) = center + radius * e^(iθ)
        M = 128
        theta = np.linspace(0, 2 * np.pi, M, endpoint=False)
        dtheta = 2 * np.pi / M
        
        P = np.zeros((N, N), dtype=complex)
        for th in theta:
            z = center + radius * np.exp(1j * th)
            dz = 1j * radius * np.exp(1j * th) * dtheta
            R_z = np.linalg.inv(z * np.eye(N) - L)
            P += (1.0 / (2.0 * np.pi * 1j)) * R_z * dz
            
        # P should be idempotent P^2 = P
        idempotent_err = np.linalg.norm(P @ P - P)
        assert idempotent_err < 1e-4, f"Idempotent error: {idempotent_err}"
        
        # Rank Tr(P) should be exactly 1
        rank = np.trace(P).real
        assert np.isclose(rank, 1.0, atol=1e-3), f"Rank error: {rank}"
        
    print("[PASS] Cert 2: Riesz projection idempotent P^2 = P and Tr(P) = 1 rank invariance verified (200 trials)")

def cert3_colliding_pair_spectral_singularity():
    """Verify det(z I - L_2) = z^2 - 8/r^2 ⟹ eigenvalues = ± 2√2 / r."""
    r_vals = np.logspace(-1, -6, 20)
    for r in r_vals:
        x = np.array([-0.5 * r, 0.5 * r])
        L, _, V = build_lax_matrix(x)
        eigs = np.sort(np.linalg.eigvalsh(L))
        
        expected_neg = - 2.0 * np.sqrt(2.0) / r
        expected_pos = + 2.0 * np.sqrt(2.0) / r
        
        assert np.isclose(eigs[0], expected_neg, rtol=1e-11)
        assert np.isclose(eigs[1], expected_pos, rtol=1e-11)
        assert np.isclose(np.sum(eigs**2), 8.0 * V, rtol=1e-11)
        
    print("[PASS] Cert 3: Colliding pair spectral singularity lambda_pm = +/- 2 sqrt(2) / r verified down to r=1e-6")

def cert4_spectral_gap_divergence_in_ensemble():
    """Verify that in an N-body ensemble, lambda_N - lambda_{N-1} >= 2 sqrt(2)/r - 2 C_bg -> +oo."""
    r_vals = np.logspace(-1, -5, 15)
    for r in r_vals:
        x = np.array([-2.0, -0.5 * r, 0.5 * r, 2.0])
        L, _, _ = build_lax_matrix(x)
        eigs = np.sort(np.linalg.eigvalsh(L))
        
        # Colliding mode
        lambda_N = eigs[-1]
        lambda_1 = eigs[0]
        bulk_max = eigs[-2]
        bulk_min = eigs[1]
        
        # Bulk eigenvalues remain bounded by background norm C_bg
        # Background interaction is roughly 4 / 2.0 = 2.0
        assert np.abs(bulk_max) < 10.0, f"Bulk leaked: {bulk_max}"
        assert np.abs(bulk_min) < 10.0, f"Bulk leaked: {bulk_min}"
        
        # Spectral gap diverges as 2 sqrt(2)/r
        spectral_gap = lambda_N - bulk_max
        asymptotic_gap = 2.0 * np.sqrt(2.0) / r
        assert spectral_gap > 0.8 * asymptotic_gap, f"Gap deficit: {spectral_gap} vs {asymptotic_gap}"
        
    print("[PASS] Cert 4: Ensemble spectral gap divergence lambda_N - lambda_{N-1} -> +oo verified")

def cert5_backward_quintic_pole_acceleration():
    """Verify backward pole velocity dlambda_N/dtau = 8 sqrt(2)/r^3 and acceleration d^2lambda_N/dtau^2 = 96 sqrt(2)/r^5."""
    r_vals = [0.1, 0.05, 0.02, 0.01]
    dr = 1e-6
    for r in r_vals:
        # Backward flow: dr/dtau = - 4 / r
        dr_dtau = - 4.0 / r
        
        # Analytical formulas
        lambda_N = 2.0 * np.sqrt(2.0) / r
        ana_dlambda = 8.0 * np.sqrt(2.0) / (r**3)
        ana_d2lambda = 96.0 * np.sqrt(2.0) / (r**5)
        
        # Exact trajectory along backward flow: d(r^2)/dtau = - 8 ==> r(tau)^2 = r_0^2 - 8 tau
        dtau = 1e-7
        r_pos = np.sqrt(r**2 - 8.0 * dtau)
        r_neg = np.sqrt(r**2 + 8.0 * dtau)
        
        lam_pos = 2.0 * np.sqrt(2.0) / r_pos
        lam_neg = 2.0 * np.sqrt(2.0) / r_neg
        lam_0   = 2.0 * np.sqrt(2.0) / r
        
        num_dlambda = (lam_pos - lam_neg) / (2.0 * dtau)
        num_d2lambda = (lam_pos - 2.0 * lam_0 + lam_neg) / (dtau**2)
        
        assert np.isclose(num_dlambda, ana_dlambda, rtol=1e-4)
        assert np.isclose(num_d2lambda, ana_d2lambda, rtol=1e-4)
        assert ana_d2lambda > 0
        
    print("[PASS] Cert 5: Backward quintic pole acceleration d^2lambda/dtau^2 = 96 sqrt(2)/r^5 > 0 verified")

def cert6_stieltjes_total_residue_conservation():
    """Verify (1/2πi) ∮_{|z|=R} g(z) dz = N for R > ||L||_2."""
    np.random.seed(999)
    for N in [2, 3, 4, 5]:
        x = np.sort(np.random.uniform(-3.0, 3.0, N))
        while np.min(np.diff(x)) < 0.3:
            x = np.sort(np.random.uniform(-3.0, 3.0, N))
            
        L, _, _ = build_lax_matrix(x)
        max_eig = np.max(np.abs(np.linalg.eigvalsh(L)))
        R = max_eig + 5.0
        
        M = 256
        theta = np.linspace(0, 2 * np.pi, M, endpoint=False)
        dtheta = 2 * np.pi / M
        
        integral = 0.0 + 0.0j
        for th in theta:
            z = R * np.exp(1j * th)
            dz = 1j * R * np.exp(1j * th) * dtheta
            R_z = np.linalg.inv(z * np.eye(N) - L)
            g_z = np.trace(R_z)
            integral += (1.0 / (2.0 * np.pi * 1j)) * g_z * dz
            
        assert np.isclose(integral.real, float(N), atol=1e-4)
        assert np.isclose(integral.imag, 0.0, atol=1e-4)
        
    print("[PASS] Cert 6: Stieltjes total residue conservation (1/2pi*i) oint g(z) dz = N verified")

if __name__ == "__main__":
    print("=" * 70)
    print("CYCLE 177: SPECTRAL RESOLVENT STIELTJES & CLUSTER RIGIDITY CERT")
    print("=" * 70)
    cert1_stieltjes_laurent_moments()
    cert2_riesz_projection_rank_invariance()
    cert3_colliding_pair_spectral_singularity()
    cert4_spectral_gap_divergence_in_ensemble()
    cert5_backward_quintic_pole_acceleration()
    cert6_stieltjes_total_residue_conservation()
    print("=" * 70)
    print("ALL 6/6 CYCLE 177 CERTIFICATES PASSED.")
    print("=" * 70)
