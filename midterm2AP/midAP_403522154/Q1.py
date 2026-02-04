import threading
import random as rnd

def generate_lists():
    list1 = []
    list2 = []
    for i in range(10001):
        list1.append(rnd.randint(0, 10001))
        list2.append(rnd.randint(0, 10001))
    return (list1, list2)

def elementwise_sum(list1, list2, start, end, result):
    for i in range(start, end):
        result[i] = list1[i] + list2[i]

def parallel_sum(list1, list2, tedad_thered):

    l = len(list1)
    result = [0] * l
    threads = []
    tool = (l + tedad_thered - 1) // tedad_thered

    for i in range(tedad_thered):
        start = i * tool
        if(start + tool < l):
            end = start + tool
        else:
            end = l
        if start >= l:
            break
        t = threading.Thread(target=elementwise_sum, args=(list1, list2, start, end, result))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    return result