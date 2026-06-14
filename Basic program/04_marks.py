# write a program to calculate total marks and percentage of 5 subjects

s1 = float(input("Enter the marks of subject 1: "))
s2 = float(input("Enter the marks of subject 2: "))
s3 = float(input("Enter the marks of subject 3: "))
s4 = float(input("Enter the marks of subject 4: "))
s5 = float(input("Enter the marks of subject 5: "))

total = s1 + s2 +  s3 + s4 + s5
percentage = (total / 500) *  100

print(f"The total marks is: {total}")
print(f"The percentage is: {percentage}")
