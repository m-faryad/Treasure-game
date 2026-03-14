# I acknowledge the use of ChatGPT (OpenAI) to help generate and improve
# the code in this file for educational purposes.

# I acknowledge the use of ChatGPT (OpenAI) to help generate and improve
# the code in this file for educational purposes.

import random

#Grid Size
grid_size = 5

#player starting position
player = [0, 0]

#Random treasure abd trap psotions
treasure = [random.randint(0,4), random.randint(0,4)]
trap = [random.randint(0,4), random.randint(0,4)]

#Score System
score = 0

print("Welcome to the Treasure Hunt Adventure!")
print("Try to find the treasure before hitting the trap.")
print("Move using: up, down, left, right")

#function to update game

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
        continue

    #Increase Score
    score += 1
    print("Moves:", score)

    # check wall 
    if player[0] < 0 or player[0] >= grid_size or player[1] < 0 or player[1] >= grid_size:
        print("You hit the wall! Returning to start")
        player = [0,0]

    # win condition
    if player == treasure:
        print("You found the treasure!")
        print("Score", score)
        break

    # lose condition
    if player == trap:
        print("You stepped on a trap! Game Over.")
        print("Score", score)
        break

   

        


