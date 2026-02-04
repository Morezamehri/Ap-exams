students = [
    {"name": "Ali", "grades": {"math": 18, "english": 17, "science": 20}},
    {"name": "Sara", "grades": {"math": 19, "english": 18, "science": 19}},
    {"name": "Reza", "grades": {"math": 17, "english": 16, "science": 18}},
    {"name": "Niloofar", "grades": {"math": 20, "english": 19, "science": 20}},
    {"name": "Amir", "grades": {"math": 16, "english": 17, "science": 18}}
]

for student in students:
    student["average"] = sum(student["grades"].values()) / len(student["grades"])
    grades = student["grades"]
    sum_of_grades = sum(grades.values())
    student["average"] = sum_of_grades / len(grades)
    
sorted_students = sorted(students , key = lambda x:x["average"], reverse=True)
print(sorted_students[0])


course_averages = {}
for course in students[0]["grades"].keys():
    course_averages[course] = sum(student["grades"][course] for student in students) / len(students)

print(course_averages)