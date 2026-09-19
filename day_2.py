```python
#==========================================================
# 14. String Operations
#==========================================================

name = input("Enter your name : ")

# Remove leading and trailing spaces
name = name.strip()

# Convert the string into different cases
print("Upper Case :", name.upper())
print("Lower Case :", name.lower())
print("Title Case :", name.title())

# Find the length of the string
print("Length :", len(name))

# Count the occurrence of 'a'
print("Count of 'a' :", name.count('a'))

# Check whether the name starts with 'A' or 'a'
if name.startswith(('A', 'a')):
    print(True)
else:
    print(False)

# Split the string into words
words = name.split()

# Print each word
for word in words:
    print(word)

# Join the words using '-'
name = "-".join(words)

print("Joined String :", name)
```
```python
#==========================================================
# 15. List Operations
#==========================================================

numbers = []

# Read 5 numbers into the list
for i in range(5):
    numbers.append(int(input("Enter the number : ")))

# Display the list
print("List :", numbers)

# Print the first and last elements
print("First Element :", numbers[0])
print("Last Element :", numbers[-1])

# Print the length of the list
print("Length :", len(numbers))

# Print the list in reverse order
print("Reversed List :", numbers[::-1])

# Update the third element
numbers[2] = 100
print("Updated List :", numbers)

# Check whether 50 is present in the list
print("50 Exists :", 50 in numbers)

# Traverse and print each element
for num in numbers:
    print(num, end=" ")
print()

# Create a copy of the list
copy_list = numbers.copy()

# Modify the copied list
copy_list[0] = 999

# Display both lists
print("Copied List :", copy_list)
print("Original List :", numbers)
```
#==========================================================
# 16. List Methods
#==========================================================

numbers = []

# Read 5 numbers into the list
for i in range(5):
    numbers.append(int(input("Enter the Number : ")))

# Display the list
print("List :", numbers)

# Update the third element
numbers[2] = 100
print("Updated List :", numbers)

# Remove the element 100
numbers.remove(100)
print("After Remove :", numbers)

# Add multiple elements to the list
numbers.extend([200, 300])
print("After Extend :", numbers)

# Sort the list
numbers.sort()
print("Sorted List :", numbers)

# Reverse the list
numbers = numbers[::-1]
print("Reversed List :", numbers)

# Print the first element
print("First Element :", numbers[0])

# Count the occurrence of 20
print("Count of 20 :", numbers.count(20))

# Find the index of 30
if 30 in numbers:
    print("Index of 30 :", numbers.index(30))
else:
    print("30 not found")
```
#==========================================================
# 17. Tuple Operations
#==========================================================

numbers = []

# Read 5 numbers into a list
for i in range(5):
    numbers.append(int(input("Enter a number : ")))

# Convert the list into a tuple
numbers = tuple(numbers)

# Print the first and last elements
print("First Element :", numbers[0])
print("Last Element :", numbers[-1])

# Count the occurrence of 10
print("Count of 10 :", numbers.count(10))

# Find the index of 20
if 20 in numbers:
    print("Index of 20 :", numbers.index(20))
else:
    print("20 not found")

# Unpack the tuple
a, b, c, d, e = numbers
print("Unpacked Values :", a, b, c, d, e)

# Swap two variables
a = 2
b = 3

print("Before Swap :", a, b)

a, b = b, a

print("After Swap :", a, b)
```
#==========================================================
# 18. Set Operations
#==========================================================

numbers = []

# Read 10 numbers into a list
for i in range(10):
    numbers.append(int(input("Enter the number : ")))

# Convert the list into a set
number_set = set(numbers)

# Display the list and set
print("List :", numbers)
print("Set :", number_set)

# Print the number of unique elements
print("Length of Set :", len(number_set))

# Create another set
common_set = {5, 10, 15, 20}

# Union of two sets
print("Union :", number_set | common_set)

# Intersection of two sets
print("Intersection :", number_set & common_set)

# Difference of two sets
print("Difference :", number_set - common_set)

# Symmetric Difference of two sets
print("Symmetric Difference :", number_set ^ common_set)

# Check whether {5, 10} is a subset
print("Is Subset :", {5, 10}.issubset(number_set))
```
#==========================================================
# 19. Dictionary Operations
#==========================================================

student = {
    "name": "Bharath",
    "age": 21,
    "department": "Artificial Intelligence and Data Science",
    "cgpa": 8.33
}

# Print all keys
print("Keys :")
for key in student.keys():
    print(key)

# Print all values
print("\nValues :")
for value in student.values():
    print(value)

# Print all key-value pairs
print("\nItems :")
for item in student.items():
    print(item)

# Update the value of an existing key
student["age"] = 20
print("\nAfter Updating Age :", student)

# Add a new key-value pair
student["college"] = "VSB"
print("After Adding College :", student)

# Remove a key-value pair
student.pop("age")
print("After Removing Age :", student)

# Get the value of a key with a default value
print("Salary :", student.get("salary", "Not Available"))
```
#==========================================================
# 20. Functions
#==========================================================

# Function to greet a user
def greet(name):
    print("Welcome", name)

# Function to add two numbers
def add(a, b):
    return a + b

# Function to find the largest of three numbers
def largest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

# Function to check whether a number is even
def is_even(num):
    return num % 2 == 0

# Function calls
greet("Bharath")

print("Sum :", add(20, 50))
print("Largest :", largest(20, 30, 10))
print("Is Even :", is_even(4))
```
#==========================================================
# 21. List Functions
#==========================================================

numbers = []

# Read 10 numbers into the list
for i in range(10):
    numbers.append(int(input("Enter the number : ")))

# Function to find the sum of all elements
def find_sum(numbers):
    total = 0
    for num in numbers:
        total += num
    return total

# Function to find the average of all elements
def find_average(numbers):
    total = find_sum(numbers)
    return total / len(numbers)

# Function to find the largest element
def find_max(numbers):
    maximum = numbers[0]
    for num in numbers:
        if maximum < num:
            maximum = num
    return maximum

# Function to find the smallest element
def find_min(numbers):
    minimum = numbers[0]
    for num in numbers:
        if minimum > num:
            minimum = num
    return minimum

# Function calls
print("Sum :", find_sum(numbers))
print("Average :", find_average(numbers))
print("Maximum :", find_max(numbers))
print("Minimum :", find_min(numbers))
```
#==========================================================
# 22. Math and Random Modules
#==========================================================

import math
import random

# Read a number
number = int(input("Enter the number : "))

# Math module functions
print("Square Root :", math.sqrt(number))
print("Factorial :", math.factorial(number))
print("Value of Pi :", math.pi)

# Random module functions
print("Random Number :", random.randint(1, 100))

colors = ["Red", "Blue", "Green", "Yellow"]
print("Random Color :", random.choice(colors))

# Function to calculate the area of a circle
def area_of_circle(radius):
    return math.pi * math.pow(radius, 2)

print("Area of Circle :", area_of_circle(10))
```
#==========================================================
# 23. Command Line Arguments
#==========================================================

import sys

# Read command line arguments
a = int(sys.argv[1])
b = int(sys.argv[2])
c = int(sys.argv[3])

# Print the sum of the arguments
print("Sum :", a + b + c)
```






