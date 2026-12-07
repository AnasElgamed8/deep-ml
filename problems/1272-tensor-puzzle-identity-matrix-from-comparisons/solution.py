# Cell 1
import numpy as np

def eye(n: int) -> np.ndarray:
    i = np.arange(n)
    mask = i[:, None] == i[None, :]
    return mask.astype(float)