import numpy as np

def bincount(a: np.ndarray, n_bins: int) -> np.ndarray:
    """Count occurrences of 0..n_bins-1 in integer array a."""
    rows = np.arange(n_bins, dtype=a.dtype)[:, None]
    mask = rows[:] == a[None, :]
    out = mask.sum(axis=1)
    return out

