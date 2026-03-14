
# I acknowledge the use of ChatGPT (OpenAI) to help generate and improve
# the code in this file for educational purposes.

import tkinter as tk
import random

# game settings
grid_size = 5
player = [0, 0]
treasure = [random.randint(0,4), random.randint(0,4)]
trap = [random.randint(0,4), random.randint(0,4)]
score = 0

# movement function
def move(direction):
    global score

    if direction == "up":
        player[0] -= 1
    elif direction == "down":
        player[0] += 1
    elif direction == "left":
        player[1] -= 1
    elif direction == "right":
        player[1] += 1

    score += 1
    status_label.config(text=f"Moves: {score}")

    # wall check
    if player[0] < 0 or player[0] >= grid_size or player[1] < 0 or player[1] >= grid_size:
        status_label.config(text="You hit the wall! Back to start.")
        player[0] = 0
        player[1] = 0

    # win condition
    if player == treasure:
        status_label.config(text=f"You found the treasure in {score} moves!")
        disable_buttons()

    # lose condition
    if player == trap:
        status_label.config(text=f"You hit a trap! Game Over in {score} moves.")
        disable_buttons()


def disable_buttons():
    up_btn.config(state="disabled")
    down_btn.config(state="disabled")
    left_btn.config(state="disabled")
    right_btn.config(state="disabled")


# GUI window
window = tk.Tk()
window.title("Treasure Hunt Game")
window.geometry("300x300")

title = tk.Label(window, text="Treasure Hunt Game", font=("Arial",16))
title.pack(pady=10)

status_label = tk.Label(window, text="Find the treasure and avoid the trap")
status_label.pack(pady=10)

# movement buttons
up_btn = tk.Button(window, text="Up", width=10, command=lambda: move("up"))
up_btn.pack()

left_btn = tk.Button(window, text="Left", width=10, command=lambda: move("left"))
left_btn.pack()

right_btn = tk.Button(window, text="Right", width=10, command=lambda: move("right"))
right_btn.pack()

down_btn = tk.Button(window, text="Down", width=10, command=lambda: move("down"))
down_btn.pack()

window.mainloop()
