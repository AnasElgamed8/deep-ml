import numpy as np

def compute_partial_derivatives(
    func_name: str, point: tuple[float, ...]
) -> tuple[float, ...]:
    """
    Compute partial derivatives of multivariable functions.

    Args:
        func_name: Function identifier
            'poly2d': f(x,y) = x²y + xy²
            'exp_sum': f(x,y) = e^(x+y)
            'product_sin': f(x,y) = x·sin(y)
            'poly3d': f(x,y,z) = x²y + yz²
            'squared_error': f(x,y) = (x-y)²
        point: Point (x, y) or (x, y, z) at which to evaluate

    Returns:
        Tuple of partial derivatives (∂f/∂x, ∂f/∂y, ...) at point
    """
    x_derivatives = {
        "poly2d": lambda x, y: 2 * y * x + y**2,
        "exp_sum": lambda x, y: (x + y) * np.exp(x + y),
        "product_sin": lambda x, y: np.sin(y),
        "poly3d": lambda x, y, z: 2 * x * y,
        "squared_error": lambda x, y: 2 * (x - y),
    }
    y_derivatives = {
        "poly2d": lambda x, y: x**2 + 2 * y * x,
        "exp_sum": lambda x, y: (x + y) * np.exp(x + y),
        "product_sin": lambda x, y: np.cos(y) * x,
        "poly3d": lambda x, y, z: x**2 + z**2,
        "squared_error": lambda x, y: -2 * (x  -y),
    }
    z_derivatives = {
        "poly3d": lambda x, y, z: 2 * z * y,
    }
    if func_name == "poly3d":
        out = [
            x_derivatives[func_name](point[0], point[1], point[2]),
            y_derivatives[func_name](point[0], point[1], point[2]),
            z_derivatives[func_name](point[0], point[1], point[2]),
        ]
    else:
        out = [
            x_derivatives[func_name](point[0], point[1]),
            y_derivatives[func_name](point[0], point[1]),
        ]
    return out

