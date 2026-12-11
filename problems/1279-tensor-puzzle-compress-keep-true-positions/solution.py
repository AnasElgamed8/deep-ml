import numpy as np

def compress(g: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Pack v[g] into the front of a zero vector of length len(v)."""
    selected = v[g]
    out = np.arange(v.shape[0]) * 0
    out[: selected.shape[0]] = selected
    return out

