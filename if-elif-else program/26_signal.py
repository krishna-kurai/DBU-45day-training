# write a program to check Traffic light signal

signal = input("Enter traffic light color (Red/Yellow/Green): ")

if signal.lower() == "red":
    print("Stop")
elif signal.lower() == "yellow":
    print("Wait")
elif signal.lower() == "green":
    print("Go")
else:
    print("Invalid Signal")