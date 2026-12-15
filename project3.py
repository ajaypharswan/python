#control flow statements
print("Control Flow Statements in Python")
print("1. If-Else Statement")
a = False
if a ==True: # condition to check
    # code block to execute if condition is True
    print("Condition is True")
else:
    # code block to execute if condition is False
    print("Condition is False")
#example 
print("Example of If-Else Statement")
water_level = 75
if water_level > 80: # comparison operator
    print("Water level is too high!")
else:
    print("Water level is normal.")
#we can also understand the if-else statement using flowchart
#exercise 
print("Exercise: Check if a number is even or odd")
number = int(input("Enter a number: "))
if number % 2 == 0: # modulus operator
    print(f"{number} is an even number.")
else:
    print(f"{number} is an odd number.")
# nested if-else statement
print("Nested If-Else Statement")
print("check the elegiblity of a person ")
age = int(input("Enter age: "))
hight = float(input("Enter hight in meters: "))

if hight >= 1.5:
    print("You are eligible for the ride.")
    if age <= 18:
        # code block to execute if both conditions are True
        print("You are eligible for the ride and you are an adult.")
    elif age > 18:
        # code block to execute if condition1 is True and condition2 is False
        print("you can go to the advanced ride.")
    elif age >= 30:
        # code block to execute if condition1 is True and condition2 is False
        print("we are sorry you are too mature for this ride.")
    else:
        # code block to execute if both conditions are False
        print("You are not eligible for the ride.")
#BMI 2.0 calculator
print("BMI 2.0 Calculator \n")
height = float(input("Enter your height in meters: "))
weight = float(input("Enter your weight in kg: "))
bmi = int(weight) / float(height) ** 2
bmi_as_int = int(bmi)
if weight <18:
    print (f"Your BMI is {bmi_as_int}, You are underweight.")
elif weight >= 18.5 and weight < 25:
    print(f"Your BMI is {bmi_as_int}, You have a normal weight.")
elif weight >= 25 and weight < 30:
    print(f"Your BMI is {bmi_as_int}, You are overweight.")
elif weight >= 30 and weight < 35:
    print(f"Your BMI is {bmi_as_int}, You are obese.")
else:
    print(f"Your BMI is {bmi_as_int}, You are clinically obese.")
#leap year calculator
print("Leap Year Calculator \n")
year = int(input("Enter a year: "))
if year % 4 == 0:
    if year % 100 == 0:
        if year % 400 == 0:
            print(f"{year} is a leap year.")
        else:
            print(f"{year} is not a leap year.")
    else:
        print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")
# alternative way to check leap year
print("Alternative way to check leap year \n")
year = int(input("Enter a year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")

#multiple if statements
print("Multiple If Statements \n")
#let see with the project of pizza order
print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M, or L: ").upper()
add_pepperoni = input("Do you want pepperoni? Y or N: ").upper()
extra_cheese = input("Do you want extra cheese? Y or N: ").upper()
bill = 0
# 1. Base price (mutually exclusive choices use if/elif/else)
if size == "S":
    bill += 150
elif size == "M":
    bill += 200
elif size == "L":
    bill += 250
else:
    print("Invalid size selected.")

# 2. First independent 'if' statement (evaluated regardless of size)
if add_pepperoni == "Y":
    if size == "S":
        bill += 20
    else:
        bill += 50

# 3. Second independent 'if' statement (evaluated even if pepperoni was 'Y')
if extra_cheese == "Y":
    bill += 80
print(f"Your final bill is: ₹{bill}.")
#logical operators
print("Logical Operators in Python \n")
print(" and or not ")
print("1. and operator")
a = True
b = False
if a and b:
    print("Both conditions are True")
print("2. or operator")
a = True
b = False
if a or b:
    print("At least one condition is True")
print("3. not operator")
a = True
if not a:
    print("Condition is False")
else:
    print("Condition is True")
# project of logical operators
print("welcome to love calculator")
name1 = input("What is your name? \n")
name2 = input("What is their name? \n")
# combine the names
love_score = name1 + name2
# convert to lowercase
lowercase_names = love_score.lower()
# count the letters
t = lowercase_names.count("t") #count the letter t in the combined names
r = lowercase_names.count("r")
u = lowercase_names.count("u")
e = lowercase_names.count("e")
l = lowercase_names.count("l")
o = lowercase_names.count("o")
v = lowercase_names.count("v")
n = lowercase_names.count("n")
# calculate the love score
love_score = int(str(t + r + u + e + l + o + v + n))
if love_score < 10 or love_score > 90:
    print(f"Your love score is {love_score}, you go together like coke and mentos.")
elif 40 >= love_score <= 50:
    print(f"Your love score is {love_score}, you are alright together.")
else:
    print(f"Your love score is {love_score}, you are perfect together.")