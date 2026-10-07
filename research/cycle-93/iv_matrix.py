import mpmath as mp

mp.iv.dps = 50

def iv_tri(x, w):
    # tri(x, w) = max(w - |x|, 0)
    abs_x = mp.iv.fabs(x)
    return mp.iv.max(w - abs_x, mp.iv.mpf(0))

def iv_kern(u, gu):
    # -2 * exp(-u/2) * gu / (1 - exp(-2u))
    num = mp.iv.mpf('-2') * mp.iv.exp(-u / 2) * gu
    den = mp.iv.mpf('1') - mp.iv.exp(-2 * u)
    return num / den

def compute_R_box(a_str, M):
    a = mp.iv.mpf(a_str)
    w = 2 * a / M
    t = [-a + i * w for i in range(M)]
    
    # We need to evaluate the T sequence.
    # T[k] = logterm * g0 + arch - prime
    T = []
    log_pi = mp.iv.log(mp.iv.pi)
    
    for k in range(M):
        if k == 0:
            # val = int_0^w [ w * e^{-2u}/u + kern(u, w - u) ] + w * E1(2w)
            def f0(u):
                # w * e^{-2u}/u
                if u == 0:
                    # Limit is 0? Wait. w * e^{-2u}/u is singular.
                    # Actually, the singularity cancels with kern(u, w-u).
                    # Let's expand near 0:
                    # kern(u, w-u) = -2 e^{-u/2} (w-u) / (1 - e^{-2u})
                    # 1 - e^{-2u} = 2u - 2u^2 + 4/3 u^3 ...
                    pass
                # Better to use mpmath's quad with interval arithmetic if possible? 
                # mpmath doesn't support interval quad easily.
                # Let's do Taylor series or just high precision mpf and then bound it.
                pass
