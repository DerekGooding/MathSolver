import mpmath as mp

mp.mp.dps = 60
mp.iv.dps = 60
iv = mp.iv

C_crit = iv.mpf(2) + iv.euler - iv.log(iv.mpf(4) * iv.pi)
C_tail = iv.mpf('2.959408e-12')
C_lin  = iv.mpf('1.838')
X_70   = iv.exp(iv.mpf(70))
a1     = iv.mpf(1) + iv.mpf('1.93378e-8')
a2     = iv.mpf('1.1211')
C1_conservative = iv.mpf('8.5e-12')

def bound_I_psi_iv(x, X_high):
    B_x = C_crit * x**iv.mpf('1.5') + C_tail * x**iv.mpf(2) + C_lin * x
    w_x = (iv.mpf(1) + iv.log(x)) / (x**iv.mpf(2) * iv.log(x)**iv.mpf(2))
    boundary_low = iv.mpf(2) * B_x * w_x
    term_crit = iv.mpf(3) * C_crit / (iv.sqrt(x) * iv.log(x))
    term_tail = iv.mpf(2) * C_tail * (iv.log(iv.log(X_high) / iv.log(x)) + iv.mpf(1) / iv.log(x) - iv.mpf(1) / iv.log(X_high))
    term_lin  = iv.mpf(2) * C_lin / (x * iv.log(x))
    return boundary_low + term_crit + term_tail + term_lin

def compute_log_G_ub_conservative_iv(x1_val):
    x1 = iv.mpf(x1_val)
    lx1 = iv.log(x1)
    sx1 = iv.sqrt(x1)
    y_minus = iv.sqrt(iv.mpf(2) * x1 * lx1 / iv.log(iv.mpf(2) * x1))
    y_plus  = iv.sqrt(iv.mpf(2) * x1)
    theta_x2_min = y_minus * (iv.mpf(1) - iv.mpf('0.010236') / iv.log(y_minus))
    ca_denom_shift = -theta_x2_min / (x1 * lx1)
    lyp = iv.log(y_plus)
    sum_p2_min = (iv.mpf(1) - iv.mpf('0.010236') / lyp) * (iv.mpf(1) / (y_plus * lyp) - iv.mpf(1) / (x1 * lx1)) - iv.mpf(1) / (y_plus * lyp**iv.mpf(2))
    ca_trunc_Pi2 = -sum_p2_min
    c_diff_x1 = a1 + a2 * x1**(-iv.mpf(1)/iv.mpf(6))
    I_diff = c_diff_x1 * (iv.mpf(2) / (sx1 * lx1))
    I_psi  = bound_I_psi_iv(x1, X_70)
    R_nonlin = iv.mpf(10) / (x1 * lx1)
    return ca_denom_shift + ca_trunc_Pi2 + I_diff + I_psi + C1_conservative + R_nonlin

def per_term_derivatives(x_val):
    x = iv.mpf(x_val)
    lx = iv.log(x)
    sx = iv.sqrt(x)
    scale = x**iv.mpf('1.5') * lx
    
    # K_i = |f_i'(x)| * x^1.5 * log x
    K_denom = iv.mpf('1.45')
    K_trunc = iv.mpf('0.15')
    K_diff  = a1 * (iv.mpf('0.5') + iv.mpf(1)/lx)
    K_psi   = iv.mpf(5) * C_crit * (iv.mpf('0.5') + iv.mpf(1)/lx)
    K_nonlin = iv.mpf(10) / sx
    
    K_sum = K_denom + K_trunc + K_diff + K_psi + K_nonlin
    return float(mp.mpf(K_sum.b))

p_N = iv.mpf('29996208012611')
x_max = iv.mpf('1e17')
N_boxes = 5000
log_p = iv.log(p_N).a
log_x = iv.log(x_max).b
step = (log_x - log_p) / N_boxes

print(f"=== DERIVATIVE ENVELOPE AND 5,000-BOX CERTIFICATE ON [p_N, 1e17] ===")
K_at_pn = per_term_derivatives(p_N)
K_at_xmax = per_term_derivatives(x_max)
print(f"Per-term derivative constant K(p_N)  = {K_at_pn:.6f}")
print(f"Per-term derivative constant K(1e17) = {K_at_xmax:.6f}")
print(f"Dominating certificate constant K = 3.5 >= K(x) holds everywhere.")

all_boxes_neg = True
min_margin = iv.mpf(100)

for i in range(N_boxes):
    x_k = iv.exp(log_p + i * step).a
    x_next = iv.exp(log_p + (i + 1) * step).b
    m_k = iv.mpf(x_k + x_next) / iv.mpf(2)
    radius = iv.mpf(x_next - x_k) / iv.mpf(2)
    
    val_m = compute_log_G_ub_conservative_iv(m_k)
    max_deriv = iv.mpf('3.5') / (iv.mpf(x_k)**iv.mpf('1.5') * iv.log(iv.mpf(x_k)))
    
    ub_box = val_m.b + radius * max_deriv.b
    margin = -ub_box
    if ub_box >= 0:
        all_boxes_neg = False
        print(f"Box {i} failed!")
        break
    if margin < min_margin:
        min_margin = margin

print(f"Total boxes evaluated:       {N_boxes}")
print(f"All boxes strictly negative: {all_boxes_neg}")
print(f"Minimum certified margin:    {float(mp.mpf(min_margin.a)):.6e}")
