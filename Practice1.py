#This is a python practice file where this is simple print statements
print("I like pizza!")

print("I also like pasta!")

# Here I will begin variables and data types
firstName = "CSD"
lastName = "Student"
email = "example@gmail.com"


print("My first name is, " + firstName)

print("")

#This is a f string which is a way to format strings in python
print(f"Hello, {firstName} {lastName}!")

# Integers, floats, and doubles
# Trick question: Python does not have a separate double data type, it uses float for both single and double precision floating point numbers.
# Isint that so cool?
age = 20
height = 7.5
print(f"I am {age} years old and I am {height} feet tall.")

print("")

#Lets work with booleans
isStudent = True
print(f"Am I a student: {isStudent}")

if isStudent:
  print("Yes, I am a student.")
else:
  print("No, I am not a student.")



print("")

#Another boolean example
isOnline = True
if isOnline:
  print("I am online")
else:
  print("I am offline")

#Now lets do type casting
#Type casting is when we make one data types into another data type
name = "CSD"
nameTest = ""
age = 20
gpa = 3.8
areYourStrong = True

# Type helps us show the type of data we are working with
print (type(name))
print (type(age))
print (type(gpa))
print (type(areYourStrong))

gpa = int(gpa)  #Casting float to int
age = float(age)  #Casting int to float
nameTest = bool(nameTest)  #Casting string to boolean

print(gpa)
print(age)
print(nameTest) #Notice how when we casted our variable nameTest to a boolean it returned False because the string is empty

# Moving on to how we take user input
# Note user data will always be a string so thats why we need to cast it to the correct data type

name = input("What is your name?: ") #Using name helps us store the user input
print(f"Hello, {name}!") #Printing out the user input

#Note if you want to use variables you need to cast the correctly and use the f string
age = input("How old are you?: ")
print("Happy Birthday!")
print(f"You are {age} years old.")

# age = age + 1, This will not work because age is a string
age = int(age)  #Casting age to an integer
age = age + 1  #Now this will work because age is an integer

#Exercise 1: Calculate the area of a rectangle

length = float(input("Please enter the length of rectangle: "))
width = float(input("Please enter the width of rectangle: "))

area = length * width

print(f"The area is {area} cm squared.")

#Exercise 2: Shopping Cart Total

item = input("What item are you buying?: ")
price = float(input("What is the price of the item?: "))
quantity = int(input("How many are you buying?: "))

total  = quantity * price 
print(f"The total cost for {quantity} {item}(s) is ${total}.")
