# this file is not about mid-term exam just for fun and learning in future

class Counter:
    count = 0
    def __init__(self):
        self.count = 0

    @classmethod
    def cls_increment(cls):
        cls.count += 1
        
    def increment(self):
        self.count += 1

Counter.cls_increment()
print("Counter class count:", Counter.count)
Counter.cls_increment()
print("Counter class count after increment:", Counter.count)



my_counter = Counter()
my_counter.increment()
print("Instance count:", my_counter.count)

my_counter_2 = Counter()
my_counter_2.increment()
print("Instance 2 count:", my_counter_2.count)
print("Counter class count after instance increment:", Counter.count)

my_counter.count = 10
print("Instance 1 count after setting to 10:", my_counter.count)
print("Instance 2 count after instance 1 set to 10:", my_counter_2.count)
print("Counter class count after instance 1 set to 10:", Counter.count)



