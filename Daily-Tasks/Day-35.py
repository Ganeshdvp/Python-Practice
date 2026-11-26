# 1- Create a class Student with attributes name and age. Create an object and display the student's details.
# Input: Name: shiva Age: 22  # Output: Name: shiva Age: 22
class Student:
    def __init__(self,n,a):
        self.name = n
        self.age = a
obj1 = Student('Shiva', 22)
print(vars(obj1))



# 2- create a class Rectangle with length and width. Create methods to calculate: Area Perimeter 
# Input: Length: 10 Width: 5 Output: Area: 50 Perimeter: 30
class rectangle:
    def __init__(self,l,w):
        self.length = l
        self.width = w
    def area(self):
        return self.length * self.width
    def perimeter(self):
        return 2 * (self.length + self.width)
obj1 = rectangle(10,5)
print('area - ',obj1.area())
print('permiter - ',obj1.perimeter())