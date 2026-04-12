# # # Lets do IF STATEMENTS

# # from ast import operator


# # age = int(input("What is your age? "))

# # if (age >= 18):
# #     print("You are an adult.")

# # elif (age >= 13):
# #     print("You are a teen")

# # elif(age <= 0):
# #     print("You are not born yet.")

# # else:
# #     print("You are a child.")

# # #We can also use the word pass to do nothing in an if statement
# # #It bassickly serves as break; like in java and c++

# # if (operator == "+"):
# #     pass #This is where we would put the code to add two numbers together

# # #FYI == is used to compare two values and assign a value to a variable is done with a single =

# # #There is also a ternary operator in python which is a one line if statement
# # #The syntax is: value_if_true if condition else value_if_false
# # x = 10
# # y = 20    

# # max_value = x if x > y else y

# #Now we will look at logical operators which are used to combine multiple conditions in an if statement
# #There are three logical operators in python: and, or, not

# # temp = int(input(f"What is the temperature outside: "))
# # isSunny = True

# # if (temp >= 28 and isSunny):
# #     print("It's a hot and sunny day.")
# # elif (temp == 25 and isSunny):
# #     print("It's a warm and sunny day.")
# # else:
# #     print("It's a cold day.")

# # if (temp >50 and not isSunny):
# #     print("It's a hot and cloudy day.")

# # #Now we will look at len which tells us the length of a string, list, or other iterable
# # name = input("What is your name? ")

# # result = len(name)
# # print(f"Your name is {result} characters long.")

# #There is also something called .find which is used to find the index of a substring in a string
# #If the substring is not found, it returns -1

# name = input("What is your name? ")
# result = name.find("")
# print(result)

#Note there is also .rfind which finds the last occurrence of a substring in a string


import math

def f(x):
  return pow(x,2)

num = int(input("Please enter a number: "))

print(f"The square of {num} is {f(num)}")