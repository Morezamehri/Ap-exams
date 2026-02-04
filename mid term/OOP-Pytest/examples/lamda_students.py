marks = [85, 90, 78, 92, 88, 95]
sorted_marks = sorted(marks)
print(sorted_marks)

students = [
    {"name": "Alice", "age": 20, "grade": 85},
    {"name": "Bob", "age": 22, "grade": 90},
    {"name": "Charlie", "age": 21, "grade": 78},
    {"name": "David", "age": 23, "grade": 92},
    {"name": "Eve", "age": 20, "grade": 88},
    {"name": "Frank", "age": 24, "grade": 95}
]

sorted_students = sorted(students, key = lambda x: x["grade"])
print(sorted_students)
names = [student["name"] for student in sorted_students]