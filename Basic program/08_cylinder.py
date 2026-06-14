# write a program calculate the volume of a cylinder
# formula = area = 3.14 * r * r
# volume = area * h

radius = float(input("Enter the radius: "))
height = float(input("Enter the height: "))

area = 3.14 * radius * radius
volume = area * height

print(f"The volume of the cylinder is: {volume}")
