# Cell 1
import numpy as np

def sequence_mask(values: np.ndarray, lengths: np.ndarray) -> np.ndarray:
    """Zero out positions j >= lengths[i] in each row i."""
    pos = np.arange(values.shape[1])
    mask = pos < lengths[:, None]

    return mask * values