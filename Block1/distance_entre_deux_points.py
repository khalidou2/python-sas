import math
x1 = float(input("enter x1 value: "))
x2 = float(input("enter x2 value: "))
y1 = float(input("enter y1 value: "))
y2 = float(input("enter y2 value: "))

distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
print(f"Distance: {distance:.2f}")

