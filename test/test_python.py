class Employee:
    def __init__(self):
        self.__salary = 50000  

    def increment(self):
        self.__salary += 10000

    def deduct(self):
        self.__salary -= 5000

    def get_salary(self):
        print(self.__salary)



e1 = Employee()
e2 = Employee()

e1.increment()
e1.deduct()
e1.get_salary()

e2.increment()
e2.deduct()
e2.get_salary()
#Q2

from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass

    @abstractmethod
    def fuel_type(self):
        pass


class Car(Vehicle):
    def start(self):
        print("Car started")

    def stop(self):
        print("Car stopped")

    def fuel_type(self):
        print("Petrol")


class Bike(Vehicle):
    def start(self):
        print("Bike started")

    def stop(self):
        print("Bike stopped")

    def fuel_type(self):
        print("Petrol")


class Tesla(Vehicle):
    def start(self):
        print("Tesla started")

    def stop(self):
        print("Tesla stopped")

    def fuel_type(self):
        print("Electric")


a = Car()
b = Bike()
c = Tesla()

a.start()
a.stop()
a.fuel_type()

b.start()
b.stop()
b.fuel_type()

c.start()
c.stop()
c.fuel_type()

#q3

class Father:
    def property(self):
        print("Father's property")

    def business(self):
        print("Father's business")


class Son(Father):
    def study(self):
        print("Son is studying")


class Daughter(Father):
    def dance(self):
        print("Daughter is dancing")


class GrandChild(Son, Daughter):
    def gaming(self):
        print("GrandChild is gaming")


g = GrandChild()

g.property()
g.business()
g.study()
g.dance()
g.gaming()

#q4

class UnderAgeError(Exception):
    pass

class InvalidAgeError(Exception):
    pass


class AgeVerification:
    def set_age(self, age):
        if age < 0:
            raise ValueError("Age cannot be negative")
        elif age < 18:
            raise UnderAgeError("Under age")
        elif age > 100:
            raise InvalidAgeError("Invalid age")
        else:
            print("Valid age!")


a = AgeVerification()

try:
    age = int(input("Enter age: "))
    a.set_age(age)

except ValueError as e:
    print(e)

except UnderAgeError as e:
    print(e)

except InvalidAgeError as e:
    print(e)

finally:
    print("Program ended")



#q5

class AccountLockedError(Exception):
    pass


class LoginSystem:
    def __init__(self):
        self.__password = "python@123"
        self.__attempts = 3

    def login(self, password):
        if password == self.__password:
            print("Login successful!")
        else:
            self.__attempts -= 1
            print("Wrong password!")
            print("Remaining attempts:", self.__attempts)

            if self.__attempts == 0:
                raise AccountLockedError("Account Locked")


obj = LoginSystem()

try:
    obj.login("abc")
    obj.login("123")
    obj.login("xyz")

except AccountLockedError as e:
    print(e)

finally:
    print("Program ended")


#q6

with open("report.txt", "w") as f:
    f.write("Rahul-85\n")
    f.write("Priya-90\n")
    f.write("Rohan-78\n")
    f.write("Sneha-92\n")
    f.write("Amit-65\n")

try:
    with open("report.txt", "r") as f:
        for line in f:
            name, marks = line.strip().split("-")
            if int(marks) > 80:
                print(name, "-", marks)

except FileNotFoundError:
    print("File not found")

finally:
    print("File operation completed")

#q7

import os

with open("employees.txt", "w") as f:
    f.write("Rahul\n")
    f.write("Priya\n")
    f.write("Rohan\n")

print("Initial employees:")
with open("employees.txt", "r") as f:
    print(f.read())

with open("employees.txt", "a") as f:
    f.write("Sneha\n")
    f.write("Amit\n")

print("Updated employees:")
with open("employees.txt", "r") as f:
    print(f.read())

os.remove("employees.txt")

if os.path.exists("employees.txt"):
    print("File exists")
else:
    print("File deleted successfully")


#q8
import json


students = [
    {"name": "Rahul", "age": 20, "city": "Delhi", "marks": 85},
    {"name": "Priya", "age": 19, "city": "Mumbai", "marks": 90},
    {"name": "Amit", "age": 21, "city": "Pune", "marks": 70}
]


with open("students.json", "w") as f:
    json.dump(students, f)


try:
    with open("students.json", "r") as f:
        data = json.load(f)

        for student in data:
            if student["marks"] > 75:
                print("Name:", student["name"])
                print("Age:", student["age"])
                print("City:", student["city"])
                print("Marks:", student["marks"])
                print()

except FileNotFoundError:
    print("File not found")


#q9
import requests

try:
    url = "https://jsonplaceholder.typicode.com/users"
    response = requests.get(url)

    
    if response.status_code == 200:
        users = response.json()

        
        for user in users:
            if user["address"]["city"] == "Gwenborough":
                print("Name:", user["name"])
                print("Email:", user["email"])
                print("Phone:", user["phone"])
                print("Company:", user["company"]["name"])
                print()

    else:
        print("Failed to fetch data. Status code:", response.status_code)

except requests.exceptions.RequestException as e:
    print("Request Error:", e)

except Exception as e:
    print("Error:", e)

finally:
    print("Program completed")