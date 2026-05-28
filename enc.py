class Employee:
    def __init__(self):
        self.__salary = 50000

    def show_salary(self):
        print("Salary:", self.__salary)

e = Employee()
e.show_salary()