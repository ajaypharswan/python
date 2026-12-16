#project 3rd part 1
#project treasure island 
#we are going to build a treasure island game using python code. The game will be a text-based adventure game where the player will make choices that will determine the outcome of the game. The player will be presented with a series of choices, and based on their decisions, they will either find the treasure or meet an untimely demise.
print("Treasure Island, Choose Your Own Adventure")
print('''
  _______  _____   ______            _____  _    _  _____  __     __
 |__   __||  __ \ |  ____|    /\    / ____|| |  | ||  __ \ \ \   / /
    | |   | |__) || |__      /  \  | (___  | |  | || |__) | \ \_/ / 
    | |   |  _  / |  __|    / /\ \  \___ \ | |  | ||  _  /   \   /  
    | |   | | \ \ | |____  / ____ \ ____) || |__| || | \ \    | |   
    |_|   |_|  \_\|______|/_/    \_\_____/  \____/ |_|  \_\   |_|   
    ''')
print("Your mission is to find the treasure.")
print('''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_ 
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____ 
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_ 
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____ 
/______/______/______/______/______/______/______/______/______/______/_____ / 
*******************************************************************************
''')
print("Welcome to Treasure Island world game.")
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
direction = input("Choose a direction, left or right?: ").lower()
if direction == "left":
    swim = input("swim or wait: ").lower()
    if swim == "wait":
        door = input("Pick color of door: ").lower()
        if door == "red":
            print("Burned by fire. Game Over")
        elif door == "blue":
            print("Eaten by beasts. Game Over")
        elif door == "yellow":
            print("You Win!")
        else:
            print("Game Over")
    elif swim == "swim":
        print("Attacked by trout. Game Over")
    else:
        print("Game Over, you fell into a hole.")
elif direction == "right":
    print("Fall into a hole. Game Over, try again next time.")
else:
    print("Game Over, try again next time.")
#another way to do this project in less line of code
###############################################################
print("2nd way to do this project in less line of code")
# another way to this projecct in less line of code 
print('''
  _______  _____   ______            _____  _    _  _____  __     __
 |__   __||  __ \ |  ____|    /\    / ____|| |  | ||  __ \ \ \   / /
    | |   | |__) || |__      /  \  | (___  | |  | || |__) | \ \_/ / 
    | |   |  _  / |  __|    / /\ \  \___ \ | |  | ||  _  /   \   /  
    | |   | | \ \ | |____  / ____ \ ____) || |__| || | \ \    | |   
    |_|   |_|  \_\|______|/_/    \_\_____/  \____/ |_|  \_\   |_|   
    ''')
def treasure_island():
    print("\n🏝️ TREASURE ISLAND 🏝️")
    print("Find the hidden treasure!")

    direction = input("\nLeft or Right? ").lower()

    if direction != "left":
        print("💀 You fell into a hole! Game Over.")
        return

    action = input("Swim or Wait? ").lower()

    if action != "wait":
        print("🐟 Attacked by a trout! Game Over.")
        return

    door = input("Choose Red, Blue or Yellow door? ").lower()

    if door == "yellow":
        print("💰 YOU WIN! TREASURE FOUND!")
    elif door == "red":
        print("🔥 Burned by fire! Game Over.")
    elif door == "blue":
        print("🐉 Eaten by beasts! Game Over.")
    else:
        print("Invalid choice! Game Over.")
while True:
    treasure_island()

    play_again = input("\nPlay again? (yes/no): ").lower()

    if play_again != "yes":
        print("Thanks for playing! 👋")
        break
########################################################
#another way to do this project in less line of code
print("3rd way to do this project in less line of code")
print('''
  _______  _____   ______            _____  _    _  _____  __     __
 |__   __||  __ \ |  ____|    /\    / ____|| |  | ||  __ \ \ \   / /
    | |   | |__) || |__      /  \  | (___  | |  | || |__) | \ \_/ / 
    | |   |  _  / |  __|    / /\ \  \___ \ | |  | ||  _  /   \   /  
    | |   | | \ \ | |____  / ____ \ ____) || |__| || | \ \    | |   
    |_|   |_|  \_\|______|/_/    \_\_____/  \____/ |_|  \_\   |_|   
    ''')

print("🏝️ WELCOME TO TREASURE ISLAND 🏴‍☠️")
print("Your mission is to find the treasure!")

direction = input("Choose your direction: Left or Right? ").lower()

if direction == "left":
    action = input("You reached a lake! Swim or Wait? ").lower()

    if action == "wait":
        door = input("Choose a door: Red, Blue or Yellow? ").lower()

        outcomes = {
            "red": "🔥 Burned by fire! Game Over.",
            "blue": "🐉 Eaten by beasts! Game Over.",
            "yellow": "💰 Congratulations! You found the treasure! You Win!"
        }

        print(outcomes.get(door, "❌ Invalid door! Game Over."))

    else:
        print("🐟 Attacked by a trout! Game Over.")

else:
    print("💀 Wrong direction! Game Over.")
