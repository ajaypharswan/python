#heads and trail project 
import random
test_seed = int(input("Create a seed number: "))
random.seed(test_seed)
random_side = random.randint(0,1) # random integer function
if random_side == 1:
    print("heads")
else:
    print("Tails")