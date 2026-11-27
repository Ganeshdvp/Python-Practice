# 1- Create a class named Product with instance variables name and price. Create an object of the class and display the product name and price.
# product name : Laptop, product price: 50000  # product details: product name: laptop, price: 50000
class Product:
    def __init__(self,n,p):
        self.name = n
        self.price = p

obj1 = Product('Laptop', 50000)
print(vars(obj1))



# 2- Create a class named Student with an instance variable marks. Get the student's marks from the user. If the marks are 35 or above, display Pass otherwise display Fail.
marks = int(input('enter marks :'))
class Student:
    def __init__(self,m):
        self.marks = m
    def qualify(self):
        if self.marks > 35:
            print("Pass!")
        else:
            print("Failed!")
obj1 = Student(marks)
print(obj1.qualify())
        
