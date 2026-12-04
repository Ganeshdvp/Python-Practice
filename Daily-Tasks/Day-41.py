# 1- Create a class Employee with name and salary. Create a child class Manager with an additional department attribute. Display all details. 
# Expected Output: Name: Nani Salary: 50000 Department: IT
class Employee:
    def __init__(self,n,s):
        self.name = n
        self.salary = s

class Manager(Employee):
    def __init__(self,n,s,d):
        super().__init__(n,s)
        self.department = d
obj1 = Manager("Nani", 50000, 'IT')
print(vars(obj1))



# 2- Create three classes: - Grandparent – method house() - Parent – method car() - Child – method bike() Demonstrate multilevel inheritance by accessing all three methods through the child object.
class Grandparent:
    def house(self):
        print("Grandparent House")

class Parent(Grandparent):
    def car(self):
        print("Parent Car")

class Child(Parent):
    def bike(self):
        print("Child Bike")
obj1 = Child()
print(obj1.bike())
print(obj1.car())
print(obj1.house())



# 3- Create two parent classes Father and Mother, each having a different method. Create a child class Child that inherits both and accesses both methods.
class Father:
    def f_display(self):
        print("Father display")

class Mother:
    def m_display(self):
        print("Mother display")

class Child(Father,Mother):
    pass

obj1 = Child()
print(obj1.f_display())
print(obj1.m_display())
    


# 4- Create a class Student with a private variable __marks. Implement getter and setter methods. Do not allow marks below 0 or above 100.
class Student:
    def __init__(self,m):
        self.__marks = m

    @property
    def display_s(self):
        return self.__marks

    @display_s.setter
    def update_marks(self,m):
        if m>0 and m<=100:
            self.__marks = m
            return self.__marks
        else:
            return print("Invalid Updation on marks!")

obj1 = Student(60)
print(obj1.display_s)
obj1.update_marks = 100
print(obj1.display_s)



# 5- Create a decorator that converts the returned string of a function into uppercase.
# Expected Output: PYTHON DEVELOPER
input = "python developer"
def upper_case(fn):
    def inner(s):
        input_str = fn(s)
        output = input_str.upper()
        return output
    return inner
@upper_case
def original_fn(s):
    return s

print(original_fn(input))