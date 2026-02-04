import threading
import random as rnd

def generate_lists(length, min_val=0, max_val=100):
    list1 = [rnd.randint(min_val, max_val) for _ in range(length)]
    list2 = [rnd.randint(min_val, max_val) for _ in range(length)]
    return (list1, list2)

def elementwise_sum(list1, list2, start, end, result):
    for i in range(start, end):
        result[i] = list1[i] + list2[i]

def parallel_sum(list1, list2, num_threads):
    if len(list1) != len(list2):
        raise ValueError("Lists must be of the same length.")

    length = len(list1)
    result = [0] * length
    threads = []

    chunk_size = (length + num_threads - 1) // num_threads

    for i in range(num_threads):
        start = i * chunk_size
        end = min(start + chunk_size, length)
        if start >= length:
            break
        t = threading.Thread(target=elementwise_sum, args=(list1, list2, start, end, result))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    return result
