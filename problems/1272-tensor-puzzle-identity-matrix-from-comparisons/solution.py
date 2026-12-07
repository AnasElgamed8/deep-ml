# Cell 1
import numpy as np

def eye(n: int) -> np.ndarray:
    """n x n identity matrix without np.eye."""
    ones = (np.arange(n) * 0 + 1)[:, None]
    zeros = (np.arange(n) * 0)[None, :]
    diag = np.arange(len(ones))
    mult = ones * zeros
    mult[diag, diag] = 1
    return mult