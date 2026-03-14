import tkinter as tk
import random

grid_size = 5 
player = [0,0]
treasure = [random.randint(0,4), random.randint(0,4)]
trap = [random.randint(0,4), random.randint(0,4)]

window = tk.TK()
window.title("Treasure Hunt Game")
window.geometry("300x300")
label = tk.Label(window, text="Find the treasure and avoid the trap")
label.pack()

window.mainloop()