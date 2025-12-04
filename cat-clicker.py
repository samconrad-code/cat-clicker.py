# =============== IMPORTS =============== #

import tkinter as tk, time, threading
from PIL import Image, ImageTk # pip install pillow
import random
import os

last_cat = None # REMEMBER PREVIOUS IMAGE
buttonClicked = False

# =============== WINDOW =============== #

root = tk.Tk()
root.title("MEOW MEOW MEOW") # WINDOW TITLE
root.configure(background="pink") # BACKGROUND COLOUR
root.minsize(300, 300) # MIN WINDOW SIZE
root.maxsize(600, 600) # MAX WINDOW SIZE
root.geometry("600x500+1000+200") # (WIDTH x HEIGHT) + (X + Y)
tk_img = None

# =============== EFFECT =============== #

def spawn_effect(posX, posY):
    time.sleep(random.randint(0, 5) / 10) # ms

    global buttonClicked
    label = tk.Label( # SPAWN GLITTER WHEN BUTTON CLICKED
        root,
        text="✨",
        bg="yellow",
    )
    label.place(x=posX, y=posY)
    buttonClicked = False

    time.sleep(random.randint(0, 5) / 10) # ms
    label.destroy() # CLEAR GLITTER
    return label

def effect_update():
    for i in range(15):
        threading.Thread(target=spawn_effect, args=(button.winfo_x() + random.randint(-10, 200), button.winfo_y() + random.randint(-10, 60))).start()

# =============== IMAGES =============== #

def show_random_cat():
    threading.Thread(target=effect_update).start()
    global tk_img, last_cat, buttonClicked
    
    buttonClicked = True
    files = os.listdir("cats")
    f = random.choice(files)

    # REPETITION PREVENTION
    while f == last_cat and len(files) > 1: # KEEP CHOOSING UNTIL DIFFERENT IMAGE
        f = random.choice(files)
    last_cat = f # STORE CURRENT IMAGE

    path = os.path.join("cats", f)
    img = Image.open(path) # OPEN IMAGE
    img.thumbnail((350, 350)) # RESIZE
    tk_img = ImageTk.PhotoImage(img)
    img_label.config(image=tk_img)
    img_label.config(bg="black")
    # time.sleep(1)

# =============== BUTTON =============== #

button = tk.Button(
    root,
    text = "CLICK FOR CAT",
    font = ("Arial", 16, "bold"),
    command = show_random_cat
)
button.pack(pady=20)

# =============== LABEL =============== #

img_label = tk.Label(root, bg="pink") # CREATE WIDGET TO STORE IMAGE
img_label.pack(pady=20) # DISPLAY IMAGE

# =============== MAIN =============== #

root.mainloop()