from math import *
import usefule_tools
from Student import Student
from Chef import Chef
num1 = input("Enter a number: ")
num2 = input("Enter another number: ")
result = float(num1)+float(num2)
print(result)
# lists
lucky_numbers = [4, 8, 15, 16, 23, 42]
friends = ["Kevin", "Karen", "Jim", "Jim", "Oscar", "Toby"]
friends[1] = "Mike"
print(friends[1:])
# lists function
friends2 = friends.cop()
lucky_numbers.sort()
lucky_numbers.reverse()
friends.extend(lucky_numbers)
friends.append("Creed")
friends.insert(1, "Kelly")
friends.remove("Jim")
print(friends.count("Jim"))
friends.pop()
friends.clear()
# tuples
coordinates = (4, 5)
print(coordinates[0])
# funcions


def sayhi(name):
    print("Hello"+name)


sayhi("Mike")


def cube(num):
    return num*num*num


print(cube(3))
# if statement
is_male = True
if is_male:
    print("You are a male")
else:
    print("You are not a male")
# dictionaries
monthCoversions = {
    "Jan": "January",
    "Feb": "February",
    "Mar": "March"
}
print(monthCoversions["Feb"])
# while loop
i = 1
while 1 <= 10:
    print(i)
i += 1
# for loop
for letter in "Giraffe Academy":
    print(letter)
# try-except
try:
    number = int(input("Enter a number : "))
    print(number)
except:
    print("Invalid Input")
# read file
employee_file = open("employee.txt", "r")

print(employee_file.read())
# write file
employee_file = open("employee.txt", "a")

employee_file.write("Toby-HR")
employee_file.close()
# modules and pip
print(usefule_tools.roll_dice(10))
# classes and objects

student1 = Student("Jim", "Business", 3.1, False)
print(student1)
print(student1.gpa)

# Inheritance
myChef = Chef()
myChef.make_chicken()
