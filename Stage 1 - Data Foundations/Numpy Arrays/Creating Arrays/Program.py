import numpy as np


def list_to_array(values: list) -> np.ndarray:
    return np.array(values)
    pass


def nested_list_to_array(rows: list) -> np.ndarray:
    return np.array(rows)
    pass


def make_zero_grid(rows: int, cols: int) -> np.ndarray:
    return np.array((rows,cols))
    pass


def make_filled_grid(rows: int, cols: int, fill_value: float) -> np.ndarray:
    return np.array((rows,cols),fill_value)
    pass


def make_ones_vector(length: int) -> np.ndarray:
    return np.ones(length)
    pass
