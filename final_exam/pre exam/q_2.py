data = [ 
    {"name": "Ali", "age": 30}, 
    {"name": "Sara", "city": "Tehran"}, 
    {"age": 25, "city": "Shiraz"} 
] 
out_put = {}
for i in data:
    for key, val in i.items():
        out_put.setdefault(key, []).append(val)
print(out_put)