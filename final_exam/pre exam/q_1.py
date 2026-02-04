
class user:
    def __init__(self, name, email):
        self.name = name
        self.email = email
    def display_info(self):
        print(self.name, self.email)
class student(user):
    def __init__(self, name, email, Courses):
        super().__init__(name, email)
        self.corses = Courses
class instructor(user):
    def __init__(self, name, email, courses_teaching):
        super().__init__(name, email)
        self.courses_teaching = courses_teaching
class Course():
    def __init__(self, title, instructor, students):
        self.title = title
        self.instructor = instructor
        self.students = students
    def add_student(self, stu):
        self.students.append(stu)
    def remove_student(self, stu):
        self.students.remove(stu)
    def course_info(self):
        print(self.title, self.instructor)
        for stu in self.students:
            print(stu)
class EnrollmentSystem():
    course = []
    def add_course(corse):
        EnrollmentSystem.course.append(corse)
        
         