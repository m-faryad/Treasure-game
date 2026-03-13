import random

grid_size = 5

player = [0, 0]

treasure = [random.randint(0,4), random.randint(0,4)]
trap = [random.randint(0,4), random.randint(0,4)]

print("Welcome to Treasure Hunt!")
print("You are on a 5x5 grid.")
print("Find the treasure and avoid the trap.")