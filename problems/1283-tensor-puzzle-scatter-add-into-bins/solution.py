import numpy as np


def scatter_add(values: np.ndarray, indices: np.ndarray, n_bins: int) -> np.ndarray:
    """Sum values into bins given by indices."""
    rows = np.arange(n_bins, dtype=values.dtype)[:, None]
    matrix = rows == indices[None, :]

    out = (matrix * values[None, :]).sum(axis=1)
    return out

