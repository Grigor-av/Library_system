from abc import ABC, abstractmethod
from library-system.src.services import Course
class Person(ABC):
    @abstractmethod
    def display_info(self):
        pass
    @abstractmethod
    def get_role(self):
        pass
    
class Student(Person):
    def __init__(self, course = None,grades = []):
        self.grades = grades
        self.course = course
    def enroll(self,course):
        self.course = course
    def display_info(self):
        print(f"Student is enrolled in {self.course}")
    def get_role(self):
        return "Student"
        
class Teacher(Person):
    def __init__(self,subject):
        self.subject = subject
    def display_info(self):
        print(f"Teacher teaches {self.subject}")
    def get_role(self):
        return "Teacher"
    def assign_grade(self,student,grade):
        if self.subject == student.course:
            student.grades.append(grade)
        else:
            print("The subjects doesn't match")

        
        