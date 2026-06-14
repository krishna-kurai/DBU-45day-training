# write a program to calculate income tax

TAX_RATE = 0.20
STANDARD_DEDUCTION = 10000
DEPENDENT_DEDUCTION = 3000

gross_income = float(input("Enter the gross income: "))
dependents = int(input("Enter the number of dependents: "))

net_income = gross_income - STANDARD_DEDUCTION - (DEPENDENT_DEDUCTION * dependents)

if net_income > 0:
   net_income = 0

income_tax = net_income * TAX_RATE

print("net_income =",round(net_income,2))
print("income_tax =",round(income_tax,2))