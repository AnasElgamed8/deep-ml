import numpy as np

def flatten(A: np.ndarray) -> np.ndarray:
    """Row-major flatten of 2-D array A without reshape/ravel."""
    rows, columns = A.shape
    x = np.arange(rows * columns)

    out = A[x // columns, x % columns]
    return out

