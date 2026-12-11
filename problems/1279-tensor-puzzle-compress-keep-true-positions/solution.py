import numpy as np

def compress(g: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Pack v[g] into the front of a zero vector of length len(v)."""
    a = np.arange(g.shape[0]) * 0 + 1
    si = a @ g
    a[:si] = v[g][:si]
    a[si:] = 0
    return a



