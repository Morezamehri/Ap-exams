import threading
import random
import time

def fownload(filename):
    print(f'{filename} is downloading')
    x = random.randint(2, 5)
    time.sleep(x)
    print('khar')
    
t = threading.Thread(target=fownload,args=('salam',))
t.start()

t.join()