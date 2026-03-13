import random

grid_size = 5

player = [0, 0]

treasure = [random.randint(0,4), random.randint(0,4)]
trap = [random.randint(0,4), random.randint(0,4)]

print("Welcome to Treasure Hunt!")
print("Find the treasure and avoid the trap.")
print("Move using: up, down, left, right")

while True:

    move = input("Your move: ").lower()

    if move == "up":
        player[0] -= 1

    elif move == "down":
        player[0] += 1

    elif move == "left":
        player[1] -= 1
        
    elif move == "right":
        player[1] += 1

    else:
        print("Invalid move")

    if player == treasure:
        print("You found the treasure!")
        break

    if player == trap:
        print("You stepped on a trap! Game Over.")
        break

    if player[0] < 0 or player[0] >= grid_size or player[1] < 0 or player[1] >= grid_size:
        print("You hit the wall!")
        player = [0,0]
        


