# write a program to check wheather a person is eligible for vote and also check if they are senior citizen

num = int(input("Enter your age: "))

if num > 18 :
    print("Eligible for vote")
    if num > 60 :
        print("Senior citizen")
    else :
        print("Not a senior citizen")
else :
    print("Not eligible for vote")