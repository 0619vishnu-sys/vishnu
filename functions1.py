
class Person:
    def __init__(self, name, dob):
        self.name = name
        self.dob = dob

class Student(Person):  
    def __init__(self, name, dob, enr_num, branch):
        super().__init__(name, dob)  
        self.enr_num = enr_num
        self.branch = branch

    def print_student_details(self):
        print(f"Name: {self.name}, Enrollment: {self.enr_num}, DOB: {self.dob}, Branch: {self.branch}")


s1 = Student("Perugu", "19/08/2006", 12345, "CSE-AIML")
s1.print_student_details()

class Person:
    def __init__(self, name, dob):
        self.name = name
        self.dob = dob

class job:
    def __init__(self,salary):
        self.salary = salary

class Employee:
    def __init__(self, name, employ_id):
        self.name = name
        self.employ_id = employ_id

    def print_employ_details(self):
        print(f"Name: {self.name}, Employee ID: {self.employ_id}")

s1 = Employee("perugu", 34343)
s1.print_employ_details()

s2 = Employee("miss_perugu", 24342)
s2.print_employ_details()

s3 = Employee("mr.perugu", 420-A)
