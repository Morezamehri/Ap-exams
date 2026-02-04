import time
def gettime(func):             # دکوریتور تعریف می‌کنیم
    def wrapper(*args, **kwargs):
        t1 = time.time()
        func(*args, **kwargs)
        t2 = time.time()
        print(t2 -t1)
    return wrapper

@gettime
def summ(n):
    u = 0
    for i in range(1, n+1):
        u += i
    return u
n = int(input())
print(summ(n))
