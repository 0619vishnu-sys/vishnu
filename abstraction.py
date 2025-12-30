'''
from abc import ABC, abstractmethod

class Greet(ABC):
    @abstractmethod
    def sayhello(self):
        pass

class English(Greet):
    def sayhello(self):
        print("Hi students...!")

e1 = English()
e1.sayhello

'''
class super:
    x = "this data is public"
    __y = "this data is private"
    _z = "the data is protected"

    def accessprivatedata(self):
        print(f"{self._z}")

class sub(super):
    def accessprotecteddata(self):
        print(f"{self._z}")

o = sub()

o.accessprotecteddata

print(o.x)

print(o._z)