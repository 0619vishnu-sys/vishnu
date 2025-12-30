'''
class calculator:
    def multiply(self, a=1, b=1, *args):
        r=a*b
        for num in args:
            r *= num
        return r
    
o = calculator()
result = o.multiply(45,18,7)
print(result)
result2 = o.multiply()
print(result2)
'''

class person:
    def __init__(self, name):
        self.name = name

class employee(person):
    def showrole(self):
        print(f"{self.name} is an employee")

class intern(person):
    def showrole(self):
        print(f"{self.name} is an intern")

e1=employee("sai")
e1.showrole()

e2=intern("sahil")
e2.showrole()




