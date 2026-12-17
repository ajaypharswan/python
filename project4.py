#randomisation module in python
print("randomisation and list in python")
# deterministic meachine are they will perform the repetable action in a fully predectable way so how we create a random number ?
print("# deterministic meachine are they will perform the repetable action in a fully predectable way so how we create a random number ?")
#you can study random variabes from khan acadamy
#python team create a radom module you can see on askpython.com
import random #random module is a built-in module in python which is used to generate random numbers
random_integer = random.randint(1, 10)
print(random_integer)
print("what is module in python ?")
print("A module is a file containing Python definitions and statements. The file name is the module name with the suffix .py added. Within a module, the module’s name (as a string) is available as the value of the global variable __name__.")
print("each module has its own funncatioality and can be imported into other modules or scripts. This allows for code reusability and organization.")
print("how we create our own module in python ?")
print("To create your own module, simply create a new Python file with" \
" a .py extension and define your functions, classes, or variables within file. You can then import this module into other Python scripts using the import statement.")
import random
random_integer = random.random()
print(random_integer)
# random float is a random float number between 0 and 0.999999999...
random_float = random.random()
print(random_float)
random_float = random.random() * 5
print(random_float)
#we can find random love score between 1 and 100
love_score = random.randint(1, 100)
print(f"Your love score is {love_score}")
# concept and everythong with example
import random

# 1. Generate a random integer (e.g., rolling a 6-sided die)
dice_roll = random.randint(1, 6)
print(f"You rolled a: {dice_roll}")

# 2. Generate a random float between 0.0 and 1.0
random_float = random.random()
print(f"Random float: {random_float:.2f}")

# 3. Pick a random item from a list
choices = ["Rock", "Paper", "Scissors"]
computer_pick = random.choice(choices)
print(f"Computer chose: {computer_pick}")

# 4. Shuffle a list in place
deck = ["Ace", "King", "Queen", "Jack"]
random.shuffle(deck)
print(f"Shuffled deck: {deck}")

# 5. Pick multiple unique items from a list
lottery_numbers = random.sample(range(1, 50), 5)
print(f"Lottery numbers: {lottery_numbers}")

# some more advance concept we have to know about random module in python 
print("Beyond basic number generation, reproducibility with seeds, weighted " \
"probability, and cryptographic security are the essential randomization concepts to know in Python.")
#1
print("Reproducibility (random.seed())")
#starting or initial value is called seed
import random
random.seed(42)  # Lock the starting point
print(random.randint(1, 100))  # Always outputs 82
print(random.randint(1, 100))  # Always outputs 15

#2
print("2. Weighted Randomness (random.choices())")
import random

loot = ["Common Sword", "Rare Shield", "Legendary Dragon Armor"]
# 70% chance for Common, 25% for Rare, 5% for Legendary
drop = random.choices(loot, weights=[70, 25, 5], k=1)
print(f"You found: {drop[0]}")

#3
print("Step-Based Ranges (random.randrange())")
import random

#Pick a random even number between 0 and 10 (10 is excluded)
even_num = random.randrange(0, 10, 2)
print(f"Random even number: {even_num}")

#4
print("Statistical Distributions")
import random
# Simulate human heights centered around 170cm with a 10cm spread
height = random.gauss(170, 10)
print(f"Simulated height: {height:.1f} cm")

#5
print("Security vs. Simulation (secrets module)")
import secrets
# Generate a secure 6-digit OTP or URL token
secure_token = secrets.token_hex(8)
print(f"Secure token: {secure_token}")