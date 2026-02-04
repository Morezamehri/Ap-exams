# import threading
# import time
# import random

# def download_file(fn):
#     print(f'{fn}در  حال شروع دانلود ')
#     d=random.randint(2,4)
#     time.sleep(d)
#     print(f'{fn} به پایان رسید')

# st=time.time()

# f=['f1','f2','f3']
# th=[]

# for i in f:
#     t=threading.Thread(target=download_file,args=(i,))
#     th.append(t)
#     t.start()

# for i in th:
#     i.join()

# end=time.time()

# print(f'زمان کل {end-st}')

# import pandas as pd


# df=pd.read_csv('sales.csv')

# df['Total']=df['Price']*df['Quantity']

# ts=df['Total'].sum()
# print('کل',ts)

# sales_per_product=df.groupby('Product')['Total'].sum()
# print(sales_per_product)

# top_pro=sales_per_product.idxmax()
# top_pro_sales=sales_per_product.max()
# print(top_pro,top_pro_sales)

# import time


# def td(f):
#     def wrapper(*args,**kwargs):
#         st=time.time()
#         r=f(*args,**kwargs)
#         end=time.time()
#         k=end-st
#         print(k)
#         return r
#     return wrapper

# def cd(f):
#     count=0
#     def wrapper(*args, **kwargs):
#         nonlocal count
#         count+=1
#         print(count)
#         return f(*args, **kwargs)
#     return wrapper
# @cd
# @td

# def cs(n):
#     t=0
#     for i in range(1,n+1):
#         t+=i
#     return t

# h=cs(10000000)
# print(h)


from abc import ABC,abstractmethod

class smartdevice(ABC):
    def __init__(self):
        self.__status='OFF'

    def turn_on(self):
        self.__status='ON'

    def tuirn_off(self):
        self.__status='off'
    
    def get_status(self):
        return self.__status
    
    @abstractmethod
    def operate(self):
        pass 

class smartlight(smartdevice):
    def __init__(self):
        super().__init__()
        self.__b=0

    def sb(self,value):
        if 0<=value<=100:
            self.__b=value
        else:
            print('brightness value must be between 0 and 100')

    def operate(self):
        if self.get_status()=='ON':
            print(f'Lighting up with brightness {self.__b}')
        else:
            print('OFF')

class smartThermost(smartdevice):
    def  __init__(self):
        super().__init__()
        self.__t=20

    def st(self,value):
        self.__t=value

    def operate(self):
        if self.get_status()=='ON':
            print(f'Heating to {self.__t} degrees')
        else:
            print('OFF')

d=[smartlight(),smartThermost()]

for i in d:
    i.turn_on()
    if isinstance(i,smartlight):
        i.sb(75)
    if isinstance(i,smartThermost):
        i.st(27)

    i.operate()






