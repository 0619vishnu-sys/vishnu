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