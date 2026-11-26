# 1- create a class Student with attributes name, roll number and marks. Create an instance method display_details() to display the students details.
# Input:- Student name: Ravi, Roll Number:101, Marks: 85
class Student:
    def __init__(self,n,r,m):
        self.name = n
        self.roll_number = r
        self.marks = m

    def display_details(self):
        return {'name': self.name, 'roll number': self.roll_number, 'marks': self.marks}
obj1 = Student('Ravi',101,85)
print(obj1.display_details())



# 2- Create a class BankAccount with an attribute balance. Create instance methods deposit(), withdraw() and display_balance() to manage the account balance.
# Input:- Initial Balance-5000
class BankAccount:
    def __init__(self,amt):
        self.initial_balance = amt
    def deposit(self,depo_amt):
        self.initial_balance += depo_amt
        return self.initial_balance
    def withdraw(self,with_amt):
        self.initial_balance -= with_amt
        return self.initial_balance
    def display_balance(self):
        return self.initial_balance
obj1 = BankAccount(5000)
print(obj1.deposit(2000))
print(obj1.withdraw(1000))



# 3- Create a class Employee with attributes name and salary. Create an instance method calculate bonus that calculate_bonus() equal to 10% of the employee salary and displays the total salary including the bonus.
class Employee:
    def __init__(self,n,s):
        self.name = n
        self.salary = s
    def calculate_bonus(self):
        amt = (self.salary*10)//100
        self.salary = self.salary+amt
        return self.salary
obj1 = Employee('Priya', 30000)
print(obj1.calculate_bonus())