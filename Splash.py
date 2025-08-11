import tkinter as tk
from tkinter import PhotoImage
import subprocess
import os
from PIL import Image, ImageTk

# Create splash window
splash = tk.Tk()
splash.overrideredirect(True)
splash.geometry("1530x790+0+0")

# Load and resize background image to fit full screen
image_path = r"D:\HexSoftwares Projects\Fibonacci_Generator\CollegeImages\Fibonacci.png"
if os.path.exists(image_path):
    # Open and resize the image to fill splash screen
    bg_image = Image.open(image_path)
    bg_image = bg_image.resize((1530, 790), Image.LANCZOS)  # Resize to fill the screen
    bg_photo = ImageTk.PhotoImage(bg_image)
else:
    bg_photo = None

# Create Canvas
canvas = tk.Canvas(splash, width=1530, height=790, highlightthickness=0)
canvas.pack()

# Set image as background
if bg_photo:
    canvas.create_image(0, 0, image=bg_photo, anchor="nw")
else:
    canvas.create_rectangle(0, 0, 1530, 790, fill="white")

# Moving text (left to right)
text_id = canvas.create_text(-300, 520, text="Explore the Beauty of Numbers- Fibonacci Generator",
    font=("Arial", 28, "bold"), fill="#ffffff")

def animate_text():
    x, y = canvas.coords(text_id)
    if x < 1800:
        canvas.move(text_id, 5, 0)
        splash.after(20, animate_text)
    else:
        canvas.coords(text_id, -500, y)
        animate_text()

animate_text()
# Auto open Dashboard after 4 seconds
def open_dashboard():
    splash.destroy()
    subprocess.Popen(["python", "D:\HexSoftwares Projects\Fibonacci_Generator\Main.py"])

splash.after(6500, open_dashboard)
splash.mainloop()
