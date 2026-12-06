import numpy as np

def diag(A: np.ndarray) -> np.ndarray:
    """Return the main diagonal of square matrix A."""
    a = []
    for i in range(A.shape[0]):
        a.append(A[i, i])
    return np.array(a)

