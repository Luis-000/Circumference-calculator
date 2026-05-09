#calculate the circunference of a circle (C = 2*pi*r)

import math 

radius = float(input("Enter the radius of a circle: "))

circumference = 2*math.pi*radius

print(f"The circumference is: {round(circumference, 2)}cm")