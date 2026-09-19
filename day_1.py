```python
#==========================================================
# 1. Eligibility Checker (Nested if)
#==========================================================

name = input("Enter your name : ")
age = int(input("Enter your age : "))
mark = int(input("Enter your mark : "))

# Check eligibility based on age and marks
if age >= 18:
    if mark >= 40:
        print("Welcome", name, "you passed and are eligible")
    else:
        print("Welcome", name, "you failed the exam")
else:
    print("Sorry", name, "you are not eligible due to age.")

# Print numbers from 0 to 9
for i in range(10):
    print(i, end="")


#==========================================================
# 2. Print Name N Times (for Loop)
#==========================================================

name = input("\nEnter your name : ")
n = int(input("Enter the number : "))

# Print the name if the number is valid
if n >= 0:
    for i in range(n):
        print("Hello", name)
else:
    print("Invalid number")


#==========================================================
# 3. Sum from N to 1 (while Loop)
#==========================================================

name = input("Enter your name : ")
n = int(input("Enter a positive number : "))

if n <= 0:
    print("Invalid number")
else:
    print("Hello", name)
    total = 0

    # Calculate the sum from n to 1
    while n != 0:
        total += n
        n -= 1

    if total > 50:
        print("Large sum")
    else:
        print("Small sum")


#==========================================================
# 4. break and continue
#==========================================================

num = int(input("Enter the number : "))
total = 0

# Stop at 15 and skip multiples of 3
for i in range(1, num + 1):
    if i == 15:
        break
    if i % 3 == 0:
        continue
    print(i)
    total += i

print("Sum =", total)

if total > 50:
    print("Excellent")
else:
    print("Keep Practicing")


#==========================================================
# 5. Multiplication Table (Nested Loops)
#==========================================================

num = int(input("Enter a number : "))

if num <= 0:
    print("Invalid Input")
else:
    # Print multiplication table from 1 to n
    for i in range(1, num + 1):
        for j in range(1, num + 1):
            print(i, "*", j, "=", i * j)


#==========================================================
# 6. Star Patterns
#==========================================================

num = int(input("Enter a number : "))
count = 0

if num <= 0:
    print("Invalid Input")
else:
    # Square pattern
    for i in range(num):
        for j in range(num):
            print("*", end="")
            count += 1
        print()

    # Right triangle pattern
    for i in range(num):
        for j in range(i):
            print("*", end="")
            count += 1
        print()

    # Check total stars printed
    if count % 2 == 0:
        print("Even Number of Stars")
    else:
        print("Odd Number of Stars")


#==========================================================
# 7. Factorial
#==========================================================

num = int(input("Enter the number : "))
fact = 1

# Calculate factorial
for i in range(1, num + 1):
    fact *= i

print("Factorial =", fact)


#==========================================================
# 8. Prime Number Check
#==========================================================

num = int(input("Enter a number : "))

# Check whether the number has any factors
for i in range(2, num):
    if num % i == 0:
        print("Factor :", i)
        print("Not a Prime")
        break
else:
    print("It is a Prime")


#==========================================================
# 9. Reverse Number (String Method)
#==========================================================

num = input("Enter a number : ")

# Reverse using slicing
print("Reverse =", num[::-1])


#==========================================================
# 10. Reverse Number (Mathematical Method)
#==========================================================

num = int(input("Enter a number : "))

# Reverse using remainder and floor division
while num > 0:
    print(num % 10, end="")
    num //= 10
#==========================================================
# 11. Sum of Digits
#==========================================================

num = int(input("Enter the number : "))
total = 0

# Calculate the sum of all digits
while num > 0:
    total += num % 10
    num //= 10

print("Sum of digits =", total)
```python
#==========================================================
# 12. Count Number of Digits
#==========================================================

num = int(input("Enter the number : "))
count = 0
if n==0:
   count+=1

# Count the total number of digits
while num > 0:
    count += 1
    num //= 10

print("Number of digits =", count)
```python
#==========================================================
# 13. Palindrome Number
#==========================================================

num = int(input("Enter the number : "))
temp = num
reverse = 0

# Reverse the given number
while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp //= 10

# Check whether the number is a palindrome
if reverse == num:
    print("It is a palindrome")
else:
    print("It is not a palindrome")



