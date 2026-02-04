# q2.py
import numpy as np
import threading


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
