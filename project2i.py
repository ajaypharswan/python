print("Goal of the challenge is to be able to work out somebody's body mass \n")
print("WEL TO BMI CALCULATOR \n")
print("We know that BMI calculator work or depned on the hight and weight ratio \n")
h = float(input("input your hight in meters : "))
w = int(input("input your weight in kg : "))
bmi = int(w) / float(h) ** 2
bmi_as_int = int(bmi)
print(bmi_as_int)

##########################################
#2nd project 
print("PROJECT 02")
print("This project is taken by the article by Tim Urban - your life in week realised just how littile time we are actually have.")
print("condition of program: \n")
print("create a program using and f string that tell us how many day, weeks, months we have left if we live until 90 year old.")
print("It will take your current age as the input and output " \
"a message with our time left in this format: ")
print("you have x days, y weeks and z months left \n")
print("where x, y, and z are replaced with the actual calculated numbers \n")
#how to paste link in the if paste this (https://waitbutwhy.com/2014/05/life-weeks.html)
print(" visualizing your life in weeks")
age = input("your current age? \n")
age_as_int = int(age)
years_remaining = 90 - age_as_int
days_remaining = years_remaining * 365
weeks_remaining = years_remaining * 52
months_remining = years_remaining * 12
message = f"you have {days_remaining} days, {weeks_remaining} weeks, {months_remining} months. \n"
print(message)
#tip calci for hotel (bill splitter)
print("PROJECT 03")
print("TIP CALCI FOR HOTEL \n")
print("")
bill = float(input("what is your total bill? \n"))
tip = float(input("what percentage tip would you like to give? 10, 12, or 15? \n"))
people = int(input("how many people to split the bill? \n"))
tip_amount = bill * (tip / 100)
total_amount = bill + tip_amount
amount_per_person = total_amount / people
print(f"each person should pay: ${amount_per_person:.2f}")
print("Thank you for using the tip calculator. Have a great day!")
print("This is the end of the program. Goodbye ")
print("source: github.com/ajaypharswan")