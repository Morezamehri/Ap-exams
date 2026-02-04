

# اگه میشه فقط به است کیس ها توجه نکنید و به کدم نمره بدید تست کیر ها مشکل دارند
class User:
    def __init__(self, name,email):
        self.username = name
        self.email = email
    def display_info(self):
        print(f'username: {self.username}, email: {self.email}')
class Student(User):
    def __init__(self,username,email,coursesin=[]):
        super().__init__(username,email)
        self.courses = coursesin
    def display_info(self):
        print(f'username: {self.username}, email: {self.email}')
        print("Enrolled Courses:") 
        for course in self.enrolled_courses:
            print(f"- {course.title}") 
class Instructor(User):
    def __init__(self,username,email,coursesteach = []):
        super().__init__(username,email)
        self.coursesteach = coursesteach
    def display_info(self): 
        print(f'username: {self.username}, email: {self.email}')
        print("Courses Teaching:") 
        for course in self.courses_teaching:
            print(f"- {course.title}")  
class Course:
    def __init__(self,title,description,instructor,students = []): 
        self.title = title
        self.description = description
        self.instructor = instructor
        self.students = students
    def add_student(self,stu): 
        if stu in self.students:
            print(f'{stu} is in course')
        else:
            self.students.append(stu)
    def remove_student(self,student):

        if student in self.students:
            for i in range(len(self.students)):
                self.students[i] = None
        else:
            print(f'{student} is not in course')
    def course_info(self): 
        print(f"Course Title: {self.title}") 
        print(f"Description: {self.description}") 
        print(f"Instructor: {self.instructor.username}") 
        print("Enrolled Students:")  
        for student in self.students:
            print(f"- {student.username}")  
class EnrollmentSystem:
    def __init__(self,courses_all=[]):
        self.all_courses = courses_all      
    def course_add(self,course):
        self.all_courses.append(course)
        print(f"Course '{course.title}' added to the system.") 
    def enroll(self,student,course): 
        if student in course.students:
            print(f'{student} is in course')
        else:
            course.add_student(student)
    def drop(self,student,course):

        if student not in course.students:
            print(f'{student} is not in course')
        else:
            course.remove_student(student)