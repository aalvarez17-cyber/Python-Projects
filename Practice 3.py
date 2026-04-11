# 02/02/26
#Practice 3 - Math Functions and other cool stuff

# We can use max and min to find the largest and smallest value in a list 

# The import math helps us to use useful math methods found in the math library
import math

# x = 3.14 

# y = 4

# z = -5

# print("This is the largest value:", max (x,y,z))
# print("This is the smallest value:", min (x,y,z))

# result = round(x)
# print(result)

# x = math.ceil(x) #This rounds x up to the nearest whole number
# print(x)

radius = float(input("Enter the radius of the circle: "))

circumeference = 2 * math.pi * radius

# The round function rounds the circumference to 2 decimal places.
print (f"The circumference is: {round(circumeference, 2)}")

