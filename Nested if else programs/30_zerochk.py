# write a program to check if a number is zero if not check it is positive or negative

num = int(input("Enter a number: "))

if num == 0:
    print("Number is zero")
else:
    if num > 0:
        print("Number is positive")
    else:
        print("Number is negative")