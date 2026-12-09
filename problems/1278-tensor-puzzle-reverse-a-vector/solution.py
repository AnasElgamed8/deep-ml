import numpy as np

def flip(a: np.ndarray) -> np.ndarray:
    """Reverse 1-D array a without slicing a[::-1]."""
    out = np.arange(len(a))
    for i in range (len(a)):
        out[i] = a[len(a)-1-i]
    return out
