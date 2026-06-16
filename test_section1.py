# Q1 oop
class BankAccount:
    __balance = 10000#private variable

    def deposit(self, amount):
        self.__balance += amount
        print("Deposited:", amount)
        print("New Balance:", self.__balance)

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient!")
        else:
            self.__balance -= amount
            print("Withdraw:", amount)
            print("Remaining Balance:", self.__balance)

    def get_balance(self):
        print("Current Balance:", self.__balance)

# Object 1
ac1 = BankAccount()
ac1.deposit(5000)
ac1.withdraw(3000)
ac1.get_balance()

print("------------------")

# Object 2
ac2 = BankAccount()

ac2.deposit(2000)
ac2.withdraw(15000)
ac2.get_balance()

# Q2. Create an Inheritance program using School System:

class Person:
    def walk(self):
        print("Person is walking")

    def talk(self):
        print("Person is talking")


class Teacher(Person):
    def teach(self):
        print("Teacher is teaching")


class Student(Person):
    def study(self):
        print("Student is studying")


# Create Teacher object
t = Teacher()

t.walk()      
t.talk()      
t.teach()     

print("----------------")

# Create Student object
student = Student()

student.walk()      
student.talk()     
student.study()  

# Q3. Create Abstract class Payment with:

from abc import ABC, abstractmethod

# Abstract class
class Payment(ABC):

    def pay(self):
        pass

    def receipt(self):
        pass


# Child class 1
class GPay(Payment):

    def pay(self):
        print("Payment done using GPay")

    def receipt(self):
        print("GPay receipt generated")


# Child class 2
class CreditCard(Payment):

    def pay(self):
        print("Payment done using Credit Card")

    def receipt(self):
        print("Credit Card receipt generated")


# Create objects
g = GPay()
c = CreditCard()

# Calling methods
g.pay()
g.receipt()

print("----------------")

c.pay()
c.receipt()