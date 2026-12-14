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