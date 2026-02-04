import pytest
from Q1 import Instructor
from Q1 import Student
from Q1 import Course
from Q1 import EnrollmentSystem
# Test setup: Create the necessary objects for the tests
@pytest.fixture
def setup():
    inst1 = Instructor("dr_alavi", "alavi@univ.edu")
    stud1 = Student("sara123", "sara@gmail.com")
    stud2 = Student("omid456", "omid@yahoo.com")
    course1 = Course("Python Programming", "Intro to Python", inst1)
    course2 = Course("Data Structures", "Core CS subject", inst1)
    system = EnrollmentSystem()

    system.course_add(course1)
    system.course_add(course2)

    return system, course1, course2, stud1, stud2, inst1

# Test case 1: Add a course to the system
def test_course_add(setup):
    system, course1, course2, _, _, _ = setup
    assert len(system.courses_all) == 2  # After adding 2 courses, there should be 2 courses in the system
    assert course1.title == "Python Programming"
    assert course2.title == "Data Structures"

# Test case 2: Remove a student from the course
def test_remove_student(setup):
    system, course1, _, stud1, _, _ = setup
    system.enroll(course1, stud1)
    system.drop(course1, stud1)
    assert stud1 not in course1.students  # Student should be removed from course
    assert stud1 not in stud1.enrolled_courses  # Course should be removed from student's enrolled courses

# Test case 3: Check Instructor's teaching courses
def test_instructor_courses(setup):
    system, course1, _, _, _, inst1 = setup
    assert course1 in inst1.courses_teaching  # Instructor should be teaching the course

# Test case 4: Check if student is enrolled in multiple courses
def test_student_multiple_courses(setup):
    system, course1, course2, stud1, _, _ = setup
    system.enroll(course1, stud1)
    system.enroll(course2, stud1)
    assert len(stud1.enrolled_courses) == 2  # Student should be enrolled in two courses
    assert course1 in stud1.enrolled_courses  # Student should be enrolled in course1
    assert course2 in stud1.enrolled_courses  # Student should be enrolled in course2


# Test case 5: Check if a student can enroll in a course and then be removed correctly
def test_enroll_and_remove_student(setup):
    system, course1, _, stud1, _, _ = setup
    system.enroll(course1, stud1)
    assert stud1 in course1.students  # Ensure student is enrolled
    system.drop(course1, stud1)
    assert stud1 not in course1.students  # Ensure student is removed from course

# Test case 6: Instructor can teach multiple courses
def test_instructor_multiple_courses(setup):
    system, course1, course2, _, _, inst1 = setup
    assert course1 in inst1.courses_teaching  # Ensure instructor teaches the first course
    assert course2 in inst1.courses_teaching  # Ensure instructor teaches the second course

# Test case 7: Ensure that the system can handle empty course lists
def test_empty_course_list(setup):
    system, _, _, _, _, _ = setup
    assert len(system.courses_all) == 2  # Ensure the list is not empty after adding courses
    system.courses_all.clear()  # Clear all courses
    assert len(system.courses_all) == 0  # Ensure the list is empty now

# Test case 8: Check if the instructor's email is valid
def test_instructor_email(setup):
    _, _, _, _, _, inst1 = setup
    assert "@" in inst1.email  # Ensure the instructor's email contains '@'
    assert "." in inst1.email  # Ensure the instructor's email contains a domain
