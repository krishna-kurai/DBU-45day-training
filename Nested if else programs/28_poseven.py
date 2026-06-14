# write a program to check if a number is positive if yes check if it is even or odd

num = int(input("Enter a number: "))

if num > 0 :
    print("Number is positive")
    if num % 2 == 0 :
        print("Number is even")
    else :
        print("Number is odd")
else :
    print("Number is not positive")
