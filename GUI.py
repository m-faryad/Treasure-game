
# I acknowledge the use of ChatGPT (OpenAI) to help generate and improve
# the code in this file for educational purposes.

import tkinter as tk
import random

grid_size = 5 
player = [0,0]
treasure = [random.randint(0,4), random.randint(0,4)]
trap = [random.randint(0,4), random.randint(0,4)]
score = 0
# Player Movement
def move(direction):
    if direction == "up":
        player[0] -= 1
    elif direction == "down":
        player[0] += 1
    elif direction == "left":
        player[1] -= 1
    elif direction == "right":
        player[1] += 1
    
    score += 1
    label.config(text=f"Moves: {score}")

    if player == treasure:
        label.config(text="You found the treasure!")

    if player == trap:
        label.config(text="Game Over!")


window =tk.Tk()
window.title("Treasure Hunt Game")
window.geometry("300x300")
label = tk.Label(window, text="Find the treasure and avoid the trap")
label.pack()

tk.Button(window,text="Up",command=lambda:move("up")).pack()
tk.Button(window,text="Down",command=lambda:move("down")).pack()
tk.Button(window,text="Left",command=lambda:move("left")).pack()
tk.Button(window,text="Right",command=lambda:move("right")).pack()

window.mainloop()
