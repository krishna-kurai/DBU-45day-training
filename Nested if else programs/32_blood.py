# write a program for blood donation eligibility ( Age & weight)

age = int(input("Enter your age: "))
weight = float(input("Enter your weight: "))

if age >= 18:

    if weight >= 55:
        print("Eligible for blood donation")
    else:
        print("Not eligible for blood donation")
        print("Reason: underweight ")

else:
    print("Not eligible for blood donation")
    print("Reason: underage ")
