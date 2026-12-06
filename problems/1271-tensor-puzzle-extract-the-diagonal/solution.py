# Cell 1
import numpy as np

def diag(A: np.ndarray) -> np.ndarray:
    """Return the main diagonal of square matrix A."""
    a = np.arange(len(A))
    return A[a, a]