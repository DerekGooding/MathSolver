import numpy as np

def layer_peeling(impulses):
    """
    impulses: list of (time, amplitude) sorted by time.
    w(t) = sum amplitude * delta(t - time)
    Returns: list of (time, reflection_coefficient)
    """
    # We maintain the "current" impulse response U_current(t) 
    # after peeling off layers.
    # U_0(t) = w(t)
    
    # We'll represent U(t) as a dictionary mapping time -> amplitude.
    # Since times add, we can track them exactly if we use round() to avoid float issues,
    # or just use string names. Let's use float times but match with a small tolerance.
    
    # But wait, the standard layer peeling works by taking the earliest arrival!
    # If U_n(t) has earliest arrival at t_n with amplitude A_n,
    # then the reflection coefficient r_n = A_n.
    # Then we propagate U_n(t) through the interface and back to the surface to get U_{n+1}(t).
    
    # Let's implement this!
    pass
