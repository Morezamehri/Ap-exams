# q2.py
import threading
import numpy as np
from typing import Tuple


def _validate_inputs(matrix1, matrix2, x):
    if not isinstance(matrix1, np.ndarray) or not isinstance(matrix2, np.ndarray):
        raise Exception("matrix1 and matrix2 must be numpy ndarrays.")
    if matrix1.shape != matrix2.shape:
        raise Exception("matrix1 and matrix2 must have the same shape.")
    if matrix1.ndim != 2 or matrix1.shape[0] != matrix1.shape[1]:
        raise Exception("Matrices must be 2D and square.")
    n = matrix1.shape[0]
    total = n * n
    if not isinstance(x, int):
        raise Exception("x must be an integer.")
    if not (1 < x < total):
        raise Exception("x must satisfy 1 < x < n^2.")
    return n, total


def threaded_elementwise_product(matrix1, matrix2, x):
    """
    Compute element-wise product of two equal-shaped square int matrices using exactly x threads.
    Each thread handles a disjoint subset of flattened indices; the union covers all indices exactly once.
    No in-place modification of inputs. Returns a new np.ndarray with shape (n, n).
    Any exception raised inside a worker is propagated.
    """
    n, total = _validate_inputs(matrix1, matrix2, x)

    # Prepare output (independent buffer) and flattened views
    matrix3 = np.empty_like(matrix1, dtype=int)
    flat_out = matrix3.ravel()
    flat1 = # TODO
    flat2 = # TODO

    # Partition [0, total) into x contiguous chunks; some may be empty if x > number of chunks needed
    base = # TODO
    rem = # TODO

    # Shared exception holder
    err_lock = # TODO
    first_err = {"exc": None}

    def worker(start, end):
        try:
            # If a previous error happened, we still finish join safely; skipping early is optional.
            for idx in range(start, end):
                # TODO
        except Exception as e:
            with err_lock:
                if first_err["exc"] is None:
                    first_err["exc"] = e

    threads = []
    start = 0
    for i in range(x):
        size = # TODO
        end = # TODO
        t = # TODO
        threads.append(t)
        start = # TODO  # next chunk begins here

    # Start and join all threads
    for t in threads:
        # TODO
    for t in threads:
        # TODO

    # Propagate the first captured exception (if any)
    if first_err["exc"] is not None:
        raise first_err["exc"]

    return matrix3




def threaded_elementwise_product(m1: np.ndarray, m2: np.ndarray, x: int) -> np.ndarray:
    if m1.shape != m2.shape:
        raise ValueError("Matrices must have the same shape")

    total_elements = m1.size
    result = np.empty_like(m1)

    # تقسیم کار بین thread ها
    chunk_size = (total_elements + x - 1) // x  # تقسیم گرد به بالا

    def worker(start_idx: int, end_idx: int):
        flat_m1 = m1.ravel()
        flat_m2 = m2.ravel()
        flat_res = result.ravel()
        for i in range(start_idx, end_idx):
            flat_res[i] = flat_m1[i] * flat_m2[i]

    threads = []
    for t in range(x):
        start = t * chunk_size
        end = min((t + 1) * chunk_size, total_elements)
        if start >= end:
            break  # thread اضافی لازم نیست
        th = threading.Thread(target=worker, args=(start, end))
        threads.append(th)
        th.start()

    for th in threads:
        th.join()

    return result