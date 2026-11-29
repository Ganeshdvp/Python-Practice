# 1- Create a class Student with a private variable name. Use a method to set the student name and another method to display it.
class Student:
    def __init__(self,n):
        self.__name = n

    @property
    def display(self):
        return self.__name

    @display.setter
    def setting_name(self,n):
        self.__name = n
        return self.__name
obj1 = Student('Shiva')
print(obj1.display)
obj1.setting_name = 'Ragu'
print(obj1.display)



# 2- create a class Product with a private variable price. Allow the price to be updated only if it is greater than zero.
class Product:
    def __init__(self,p):
        self.__price = p

    @property
    def get_price(self):
        return self.__price

    @get_price.setter
    def update_price(self,amt):
        if amt > 0:
            self.__price = amt
            return self.__price
        else:
            print("Invalid price to update!")
obj1 = Product(5000)
obj1.update_price = 700
print(obj1.get_price)