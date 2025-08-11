from tkinter import *
from PIL import Image, ImageTk
from tkinter import messagebox, Scrollbar
import os

class Fibonacci:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("FIBONACCI GENERATOR")

        # Top Banner
        img = Image.open(r"D:\HexSoftwares Projects\Fibonacci_Generator\CollegeImages\backgroundimg.jpg")
        img = img.resize((1530, 150), Image.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)
        fLabel = Label(self.root, image=self.photoimg)
        fLabel.place(x=0, y=0, width=1530, height=150)

        # Background Image
        img4 = Image.open(r"D:\HexSoftwares Projects\Fibonacci_Generator\CollegeImages\dashbg5.jpg")
        img4 = img4.resize((1366, 768), Image.LANCZOS)
        self.photoimg4 = ImageTk.PhotoImage(img4)
        bgimg = Label(self.root, image=self.photoimg4)
        bgimg.place(x=0, y=130, width=1366, height=600)

        # Title
        titleLable = Label(bgimg, text="FIBONACCI SERIES GENERATOR", font=("times new roman", 28, "bold"),
                           bg="white", fg="red")
        titleLable.place(x=0, y=0, width=1366, height=40)

        # Image Button
        img6 = Image.open(r"D:\HexSoftwares Projects\Fibonacci_Generator\CollegeImages\studentDash.jpg")
        img6 = img6.resize((230, 200), Image.LANCZOS)
        self.photoimg6 = ImageTk.PhotoImage(img6)

        student_button = Button(bgimg, image=self.photoimg6, cursor="hand2",command=self.viewFibonacci)
        student_button.place(x=550, y=180, width=230, height=160)

        # "Generate Fibonacci" Button - Trigger setup_ui()
        gen_btn = Button(bgimg, text="Generate Fibonacci", cursor="hand2", font=("times new roman", 15, "bold"),
                         bg="darkblue", fg="white", command=self.viewFibonacci)
        gen_btn.place(x=550, y=340, width=230, height=40)

    def setup_ui(self):
        # Show input label & field
        self.input_label = Label(self.root, text="Enter Number of Terms:",
                                 font=("times new roman", 16, "bold"), bg="white")
        self.input_label.place(x=500, y=250)

        self.input_entry = Entry(self.root, font=("times new roman", 16), width=10)
        self.input_entry.place(x=750, y=250)

        # Generate Button (inside UI)
        self.inner_gen_btn = Button(self.root, text="Calculate", font=("times new roman", 15, "bold"),
                                    bg="green", fg="white", command=self.generate_fibonacci)
        self.inner_gen_btn.place(x=750, y=300, width=120, height=40)

        # Clear Button
        self.clear_btn = Button(self.root, text="Clear", font=("times new roman", 15, "bold"),
                                bg="red", fg="white", command=self.clear_all)
        self.clear_btn.place(x=880, y=300, width=120, height=40)

        # Scrollable Text Area
        self.text_frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        self.text_frame.place(x=500, y=370, width=600, height=200)

        self.scrollbar = Scrollbar(self.text_frame)
        self.scrollbar.pack(side=RIGHT, fill=Y)

        self.result_text = Text(self.text_frame, font=("times new roman", 14), wrap=WORD,
                                yscrollcommand=self.scrollbar.set, bg="white")
        self.result_text.pack(fill=BOTH, expand=1)
        self.scrollbar.config(command=self.result_text.yview)

    def viewFibonacci(self):
        os.system(f'python "{os.path.abspath(r"D:\HexSoftwares Projects\Fibonacci_Generator\Fibonacci.py")}"')
        

if __name__ == "__main__":
    root = Tk()
    app = Fibonacci(root)
    root.mainloop()
