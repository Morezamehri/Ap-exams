def extract_keys(data):
    ke = set()
    for i in data:
        ke.update(i.keys())
    result = {}
    for i in ke:
        result[i] = [item.get(i, None) for item in data]
    return result
data = [
        {"name": "Ali", "age": 30},
        {"name": "Sara", "city": "Tehran"},
        {"age": 25, "city": "Shiraz"}
    ]
print(extract_keys(data))