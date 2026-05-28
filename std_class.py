class Student:
    def __init__(self,Name,age):
        self.name=Name
        self.age=age

    def display(self):
        print("name:",self.name)
        print("age:",self.age)

s1=Student("Sherin",21)
s1.display()