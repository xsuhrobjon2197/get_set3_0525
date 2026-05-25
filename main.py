#9-m
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.__age = age
        
    @property
    def age(self):
        return self.__age
    
    @age.setter
    def age(self, new_age):
        self.__age = new_age
        
a1 = Animal("Julia", 19)
print(a1.age)

res = a1.age
print(res)

a1.age = 20
print(a1.age)
