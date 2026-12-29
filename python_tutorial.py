"""
PYTHON TUTORIAL
===============

Topics covered:
1. Basic operations
2. Variables
3. Strings
4. Lists
5. Dictionaries
6. Tuples
7. Sets
8. Booleans
9. Comparison and logical operators
10. Conditional statements
11. Loops
12. Range and list comprehensions
13. Functions
14. Object-Oriented Programming (OOP)
15. Inheritance and special methods

Run this file with:
    python python_tutorial.py
"""


# ============================================================
# 1. BASIC OPERATIONS
# ============================================================

print("\n--- Basic Operations ---")

print(10 + 20)  # Addition
print(10 - 5)   # Subtraction
print(10 * 5)   # Multiplication
print(10 / 2)   # Division


# ============================================================
# 2. VARIABLES
# ============================================================

print("\n--- Variables ---")

a = 5

print(a)

b = a + a
c = a - a
d = a * a
e = a / a

print(b, c, d, e)

f = a * d
print(f)


# ============================================================
# 3. STRINGS
# ============================================================

print("\n--- Strings ---")

text = "hello world"

print(text)
print(len(text))  # Length of the string

# String indexing
print(text[1])
print(text[6])

# String slicing
print(text[:2])
print(text[3:])
print(text[:-1])
print(text[-1:])
print(text[::2])
print(text[2:])

# String concatenation
combined = text + " welcome "
print(combined)

name = "manav"
greeting = "Hello " + name
print(greeting)

# String repetition
letter = "M"
print(letter * 5)

# String methods
full_name = "Manav Sharma"
question = "How are you"

print(full_name.upper())
print(full_name.lower())
print(full_name.split())

# String formatting
print("Hello {}".format(full_name))
print("Hi {0} {1}".format(full_name, question))
print("Hi {p}".format(p="manav"))

print("Thank you")


# ============================================================
# 4. LISTS
# ============================================================

print("\n--- Lists ---")

my_list = [1, 2, 3, 4, 5]

print(my_list)
print(len(my_list))

# List slicing
print(my_list[1:])
print(my_list[:3])

# Loop through a list
for item in my_list:
    print(item)

# Repeat a list
my_list2 = my_list * 2
print(my_list2)

# Add an item
my_list.append(6)
print(my_list)

# Remove an item at index 3
my_list.pop(3)
print(my_list)

# Sorting
my_list3 = [8, 3, 4, 9, 1, 5]
my_list3.sort()
print(my_list3)

# Reverse a list
my_list.reverse()
print(my_list)

# Nested list
my_list4 = [1, 2, 3, 4, [1, 2, 3]]
print(my_list4)
print(my_list4[4][1])

for item in my_list3:
    print(item)

# Nested lists and list comprehension
my_list5 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

second_column = [row[1] for row in my_list5]
print(second_column)

print(my_list5[1])

for row in my_list5:
    print(row)


# ============================================================
# 5. DICTIONARIES
# ============================================================

print("\n--- Dictionaries ---")

identity = {
    "Name": "Manav",
    "Age": 22
}

print(identity["Name"])
print(identity["Age"])
print(identity.keys())

# Loop through dictionary keys
for key in identity:
    print(key)

# Loop through dictionary values
for key in identity:
    print(identity[key])


# ============================================================
# 6. TUPLES
# ============================================================

print("\n--- Tuples ---")

my_tuple = (1, 2, 3)

print(my_tuple)
print(len(my_tuple))
print(my_tuple.index(2))
print(my_tuple.count(2))


# ============================================================
# 7. SETS
# ============================================================

print("\n--- Sets ---")

x = set()

x.add(1)
x.add(2)
x.add(3)

print(x)

# A set removes duplicate values
y = [1, 1, 2, 2, 3, 4, 5, 6, 6, 7, 8, 9]
z = set(y)

print(z)


# ============================================================
# 8. BOOLEANS AND NONE
# ============================================================

print("\n--- Booleans ---")

a = 2
b = 5
c = None

print(a > b)
print(b > a)
print(c)


# ============================================================
# 9. COMPARISON AND LOGICAL OPERATORS
# ============================================================

print("\n--- Comparison Operators ---")

a = 3
b = 5

print(a > b)
print(a < b)
print(a == b)
print(a != b)

print("\n--- Logical Operators ---")

print(a > b and a < b)
print(a > b or a < b)
print(not (a > b))


# ============================================================
# 10. CONDITIONAL STATEMENTS
# ============================================================

print("\n--- If Statement ---")

x = 5

if x > 1 and x < 10:
    print("X is in range")

print("\n--- If-Else Statement ---")

age = 24

if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")

print("\n--- If-Elif-Else Statement ---")

age = 25

if age <= 10:
    print("Child")
elif age <= 18:
    print("Teenager")
elif age <= 45:
    print("Adult")
else:
    print("Senior adult")


# ============================================================
# 11. LOOPS
# ============================================================

print("\n--- For Loop ---")

numbers = [1, 2, 3, 4, 5, 6]

for number in numbers:
    print(number)

for number in numbers:
    print(number + number)

for number in numbers:
    print(number * number)

for number in numbers:
    print(number - number)

for number in numbers:
    print(number / number)

print("\n--- Loop Through a Dictionary ---")

ages = {
    "Manav": 22,
    "Pranav": 17
}

for key in ages:
    print(key)

for key in ages:
    print(ages[key])

print("\n--- Loop Through a List of Tuples ---")

my_pair = [(1, 2), (3, 4), (5, 6)]

for pair in my_pair:
    print(pair)

# Tuple unpacking
for first_value, second_value in my_pair:
    print(first_value)
    print(second_value)


# ============================================================
# 12. RANGE
# ============================================================

print("\n--- Range ---")

for i in range(5):
    print(i)

for i in range(1, 10):
    print(i)

for i in range(1, 10, 3):
    print(i)


# ============================================================
# 13. LIST COMPREHENSION
# ============================================================

print("\n--- List Comprehension ---")

x = [1, 2, 3, 4, 5]

squares = [item ** 2 for item in x]
print(squares)


# ============================================================
# 14. WHILE LOOP
# ============================================================

print("\n--- While Loop ---")

i = 1

while i <= 10:
    print("Number is: {}".format(i))
    i = i + 1


# ============================================================
# 15. FUNCTIONS
# ============================================================

print("\n--- Functions ---")

# Function with two parameters
def add(num1, num2):
    return num1 + num2


print(add(5, 6))


# Function with a default parameter
def multiply(num1, num2=5):
    result = num1 * num2
    print(result)
    return result


multiply(2)
print(multiply(3))


# Function that adds two even numbers
def add_only_even(num1, num2):
    if num1 % 2 == 0 and num2 % 2 == 0:
        return num1 + num2
    else:
        return False


print(add_only_even(10, 2))
print(add_only_even(10, 1))


# ============================================================
# 16. OBJECT-ORIENTED PROGRAMMING (OOP)
# ============================================================

print("\n--- Classes and Objects ---")


class Person:
    # Constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age


# Creating an object
person1 = Person("John", 36)

print(person1.name)
print(person1.age)


# ============================================================
# 17. CLASS AND INSTANCE ATTRIBUTES
# ============================================================

print("\n--- Dog Class ---")


class Dog:
    def __init__(self, breed):
        self.breed = breed


sam = Dog("Labrador")
tommy = Dog("Bulldog")

print(sam.breed)
print(tommy.breed)


# ============================================================
# 18. METHODS AND ENCAPSULATION BASICS
# ============================================================

print("\n--- Circle Class ---")


class Circle:
    pi = 3.14  # Class attribute

    def __init__(self, radius=2):
        self.radius = radius

    def area(self):
        return self.radius * self.radius * Circle.pi

    def set_radius(self, radius):
        self.radius = radius

    def get_radius(self):
        return self.radius


circle = Circle()

print("Radius is:", circle.radius)
print("Area is:", circle.area())

circle.set_radius(3)

print("Radius is:", circle.get_radius())
print("Area is:", circle.area())


# ============================================================
# 19. INHERITANCE
# ============================================================

print("\n--- Inheritance ---")


class Animal:
    def __init__(self):
        print("Animal created")

    def name(self):
        print("Animal name:")

    def eating(self):
        print("Animal is eating")


class Lion(Animal):
    def __init__(self):
        super().__init__()  # Call the parent class constructor
        print("Lion created")

    def name1(self):
        print("Simba")

    def eat(self):
        print("Hyena")


simba = Lion()

simba.name()
simba.name1()
simba.eating()
simba.eat()


# ============================================================
# 20. SPECIAL (DUNDER) METHODS
# ============================================================

print("\n--- Special Methods ---")


class PersonDetails:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return "Name is {}".format(self.name)

    def __len__(self):
        return self.age

    def __del__(self):
        print("Person object destroyed")


person = PersonDetails("John", 36)

print(person.name)
print(person.age)
print(person)
print(len(person))

del person


# ============================================================
# END OF PYTHON TUTORIAL
# ============================================================

print("\nPython tutorial completed!")
