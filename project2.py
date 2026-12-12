#data types
# 1. Numeric Types
integer_num = 42  # int
float_num = 3.14159  # float
complex_num = 2 + 3j  # complex

# 2. Text Type
greeting = "Hello, Python!"  # str

# 3. Sequence Types
# A- list = An ordered, changeable (mutable) collection.
fruits_list = ["apple", "banana", "cherry"]  # list (mutable)
# B- tuple = An ordered, unchangeable (immutable) collection.
coordinates_tuple = (10.0, 20.0)  # tuple (immutable)
# C- range = An immutable sequence of numbers, commonly used for looping a specific number of times in for loops.
number_range = range(1, 5)  # range

# 4. Mapping Type
# dict (Dictionary) = Stores data in key: value pairs
student_dict = {"name": "Aarav", "age": 21}  # dict

# 5. Set Type
# • set. An unordered collection of unique items (no duplicates).
unique_numbers = {1, 2, 3, 3, 2}  # set (duplicates removed automatically)
# • frozenset. An unchangeable version of a set.
frozen_set = frozenset([1, 2, 3])  # frozenset

# 6. Boolean Type
# •  (Boolean). Represents logical values: True or False.
is_active = True  # bool
# 7 NoneType. Represents the absence of a value (None).
empty_value = None  # NoneType

# Put all variables into a list to display them
variables = [
    integer_num,
    float_num,
    complex_num,
    greeting,
    fruits_list,
    coordinates_tuple,
    number_range,
    student_dict,
    unique_numbers,
    is_active,
    empty_value,
]

for item in variables:
  print(f"Value: {str(item):<25} | Type: {type(item)}")
# f"...": Lets you put variables directly inside text using {} brackets.
# • str(item): Turns your variable into plain text.
# • :<25: Adds spaces after the text until it is 25 letters wide,
#  keeping the | line straight down the page.
# • type(item): Shows what kind of data the variable is (like a number or a word).


# string
a= "Hello"
print(a[1:4], "\n")

#subscripting
print("subscripting")
#how to get the position of a character in a string
print("how we can get the 1st positon of character")
print("our character is hello, we are getting")
print("hello"[0], "\n")

# add number as string 
print("add numbers as sting")
print("It meance when we concatinate the no as a string it do not add no insted of it it take it as a charcter")
print("123" + "234")
#how to add the no as integer
print("adding number as integer \n")
print("output is: ", 123 + 234)
print("\n")
#how to add large integer
print("How to add large number like this 342654896")
print("we can write as number in code like this - 324_654_896")
print("ADD OF 324_654_896 and 324_654_800 is : ", 324_654_896 + 324_654_800)
#float
print(" FLoating Number contain decimal : like this 3.14544 \n")
#boolean
a = True
b = False
print("output of b is ",b)
#######################################
#######################################
#operation 
print("operations in python")
print("addition, mul, div, exponent of 12 and 3 is ",  "add", 12+3, "mul", 12*3, "div", 12/3 , "exponent", 12**3)
# oder of the operation 
print(" oder of the operation depend on the PEMSAS")
print(" it mence that the oder operation is \n"
"1. parenthesis(), " \
"2. exponent ** " \
"3. multiplication * and division / " \
"4. addition + and subtration - " \
  )
p = print("what exactly printed - ", 3 * 3 + 3 / 3 - 3)
print(" the value we get is", p," first the mul done then div we get - 9 + 0 - 3 then remaning you know add sub , all of this is we do is priority oder but we get another result to get the any approch you have to use parentesis ")
print(" to get above result you can write it as ((3 * 3)+ (3 / 3) - 3) then we get output is - ", ((3 * 3)+ (3 / 3) - 3))
##########################################
##########################################
# round to whole no 
print("round to a whole number \n")
print(round(3.985))
print("round up to two decimal places \n")
print(round(3.985, 2))
#another way to modifying numbers floor division
print("modifying number by floor divison(//) : \n")
print(8 // 3)
#add one number in any instead of a +1
score = int(input("write your rate for this code \n"))
print("you are visiting my git so i score you +1 for that! \n")
score += 1
print("your final score is : ", score)
#######################################
########################################
#topic - f string
print("By f string it aloow to cut of manual labour of the coder \n")
print("f string allows you to write the code in front of double quotes("") and single quotes ('')  ")
score = 5
hight =1.8
iswinnging = True
print(f"your new score is {score}, your hight is {hight}, your are winnging score is {iswinnging}. ")
