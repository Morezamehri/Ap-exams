from asyncio import threads
import random
import threading
l_1 = []
l_2 = []
n = 10000
for i in range(10000):
    l_1.append(random.randint(1, 1000))
    l_2.append(random.randint(1, 1000))
result = [0] * 10000
def add(s, e):
    for i in range(s, e):
        result[i] = l_1[i] + l_2[i]
thereds = []
for i in range(4):
    start = i * n // 4
    if i < 3:
        end = (i + 1) * n // 4
    else:
        end = n
    t = threading.Thread(target=add, args=(start, end))
    thereds.append(t)
    t.start()
for t in thereds:
    t.join()
print(result[:10], len(result))