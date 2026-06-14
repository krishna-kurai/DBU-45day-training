# write a program to swap 3 numbers using variables

a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
c = int(input("Enter the third number: "))

a, b, c = b, c, a

print(f"The first number is: {a}")
print(f"The second number is: {b}")
print(f"The third number is: {c}")
