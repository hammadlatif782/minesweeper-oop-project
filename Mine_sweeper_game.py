# Minesweeper Game Project (Python + Tkinter)
# -------------------------------------------
# Description:
# This is a graphical Minesweeper game built using Python and Tkinter.
# The project follows Object-Oriented Programming (OOP) principles.

# Features:
# - Grid-based Minesweeper gameplay
# - Random mine placement
# - Left-click to open cells
# - Right-click to mark suspected mines
# - Live counter for remaining safe cells
# - Win and game-over detection with popup messages

# Modules Used:
# tkinter -> For GUI (buttons, labels, frames)
# cell    -> Contains Cell class with all game logic
# setting -> Stores constants like grid size and mine count
# utils   -> Helper functions for layout sizing

# How the game works:
# - A grid of Cell objects is created in main.py
# - Each cell handles its own behavior (open, mine, neighbor check)
# - Cells interact with surrounding cells to calculate mine count
# - Game ends when all safe cells are opened or a mine is clicked

# Author:
# Minesweeper Game Project (Student Work)






































# Importing required libraries and modules

from tkinter import *
# tkinter is used to create the graphical user interface (GUI)
# It provides windows, buttons, labels, and frames for the game

from cell import Cell
# Cell class contains all game logic such as mine handling,
# cell opening, neighbor checking, and user interactions

import setting
# setting module stores all constant values like grid size,
# window width, height, and number of mines

import utils
# utils module contains helper functions to calculate
# width and height percentages for responsive layout

import time

import sys
import os

root= Tk()
root.configure(bg="green")
root.geometry(f"{setting.WIDTH}x{setting.HEIGHT}")
root.title("Minesweeper Game")
root.resizable(False, False)

top_frame=Frame(
    root,
    bg="black",# change later to black 
    width=setting.WIDTH,
    height=utils.height_prct(25)
)
top_frame.place(x=0, y=0)

game_title=Label(
    top_frame,
    bg="black",
    fg="white",
    text="MINE SWEEPER GAME",
    font=('', 48)
    
    
)
game_title.place(
    x=utils.width_prct(25), y=0
)
left_frame=Frame(
    root,
    bg="black",# change later to black 
    width=utils.width_prct(25),
    height=utils.height_prct(75),
)
left_frame.place(x=0 , y=utils.height_prct(25))
center_frame=Frame(
    root,
    bg="black",
    width=utils.width_prct(75),
    height=utils.height_prct(75)
)
center_frame.place(
    x=utils.width_prct(25),
    y=utils.height_prct(25),
 )


# ================= TIMER =================
start_time = time.time()

timer_label = Label(
    left_frame,
    text="Time: 0 sec",
    bg="black",
    fg="white",
    font=("", 20)
)
timer_label.place(x=0, y=50)

def update_timer():
    elapsed_time = int(time.time() - start_time)
    timer_label.config(text=f"Time: {elapsed_time} sec")
    root.after(1000, update_timer)

# ================= RESTART FUNCTION =================
def restart_game():
    root.destroy()
    python = sys.executable
    os.execl(python, python, *sys.argv)

restart_btn = Button(
    left_frame,
    text="Restart Game",
    font=("", 15),
    command=restart_game
)
restart_btn.place(x=0, y=100)



for x in range(setting.GRID_SIZE):
    for y in range(setting.GRID_SIZE):
        c = Cell(x,y)  

        c.create_btn_object(center_frame)

        c.cell_btn_object.grid(
            column=x, row=y
   )
#Call only ONCE after all cells are created
Cell.create_cell_count_label(left_frame)
Cell.cell_count_label_object.place(
    x=0, y=0
)
Cell.randomize_mine()        
       
            
       
        
update_timer()
root.mainloop()