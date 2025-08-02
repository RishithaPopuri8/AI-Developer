# Variables and Data Types
name = "Rishitha"
age = 21
height = 5.4
is_student = True

print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Is student?", is_student)


your_name = input("What is your name? ")
print("Hello", your_name)

a = 10
b = 5
print("Sum:", a + b)
print("Difference:", a - b)
print("Product:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)


num = int(input("Enter a number: "))
if num > 0:
    print("Positive number")
elif num == 0:
    print("Zero")
else:
    print("Negative number")

# Loop - For
print("Numbers from 1 to 5 using for loop:")
for i in range(1, 6):
    print(i)

# Loop - While
print("Numbers from 1 to 5 using while loop:")
i = 1
while i <= 5:
    print(i)
    i += 1
