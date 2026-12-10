# Cell 1
import numpy as np

def cumsum(a: np.ndarray) -> np.ndarray:
    """Inclusive cumulative sum of 1-D array a without np.cumsum."""
    i = np.arange(a.shape[0])
    L = (i[:, None] >= i[None, :]).astype(a.dtype)  # lower-tri ones
    return L @ a