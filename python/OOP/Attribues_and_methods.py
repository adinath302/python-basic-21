# class -> attributes and methods to make object

# OOPs in Python
# Two ways of programming in Python: 1) Procedural Programming,
# 2) OOPS
# OOPS: Object Oriented Programming
# A way of organizing code by creating "blueprints" (called classes) to represent real-world things like a student, car, or house. These blueprints help you create objects (individual examples of those things) and define their behavior.
# Class: A class is a blueprint or template for creating objects.
# It defines the properties (attributes) & actions/behaviors (methods) that object type will have.
# Object: An object is a specific instance of a class.
# It has actual data based on the blueprint defined by the class.

# object
# function = method -> inside class all functions becomes methods -


# self explain -  the self parameter is a refrence to the current instance(object) of the class it is used to access variables that belong to the class


class Student:  # class student
    #  __init__ is a special method which is used to initialize the value/object , constructor - fix
    # self - refrence variable / conection between class and object - fix
    def __init__(self, full_name, class_grade):  # method
        self.name = full_name  # attribute/property
        self.grade = class_grade  # attribute/property

    def student_details(self):  # method
        print(f"{self.name} is in class {self.grade}")


# student1 = Student("madhav", 11)  # object with arguments
# student2 = Student("vishakha", 12)


# student1.student_details()
# student2.student_details()

# print(student1.name, student1.grade)
# print(student2.name, student2.grade)


# ----------------------------------
class Bank:
    def __init__(self, owner_name, balance):
        self.owner_name = owner_name
        self.balance = balance

    def withdraw(self, amount):
        if amount <= self.balance:  # when amount(500) is less than balance(1000)
            self.balance -= amount
            print(f"Withdrawal successful! New balance: {self.balance}")
        else:
            print("Insufficient balance for withdrawal.")


cus1 = Bank("rakesh", 1000)
cus1.withdraw(500)  # method 500 = amount

print(cus1.balance, cus1.owner_name)

# -------------------------------------


class cal_rac:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)


rec1 = cal_rac(100,50)

cal_rac.area(rec1)
