from tkinter import *
from tkinter import messagebox, filedialog
from PIL import Image, ImageTk
import pyttsx3
import matplotlib.pyplot as plt
import os

class Fibonacci_Series:
    def __init__(self, root):
        self.root = root
        self.root.title("Fibonacci Generator")
        self.root.geometry("1366x768+0+0")
        self.root.wm_iconbitmap(r"D:\HexSoftwares Projects\Fibonacci_Generator\Fibonacci logo.ico")

        base_path = r"D:\HexSoftwares Projects\Fibonacci_Generator\CollegeImages"

        # Top banners
        for i, img_name in enumerate(['studDash.jpg', 'stbg.jpg', 'stbg2.jpg']):
            img = Image.open(os.path.join(base_path, img_name)).resize((455, 130), Image.LANCZOS)
            photo = ImageTk.PhotoImage(img)
            label = Label(self.root, image=photo)
            label.image = photo
            label.place(x=i * 455, y=0, width=455, height=130)

        # Background
        img_bg = Image.open(os.path.join(base_path, 'MainFib.png')).resize((1366, 768), Image.LANCZOS)
        self.bg_photo = ImageTk.PhotoImage(img_bg)
        bg_label = Label(self.root, image=self.bg_photo)
        bg_label.place(x=0, y=130, width=1366, height=638)

        # Title
        title = Label(bg_label, text="FIBONACCI SERIES GENERATOR",
                      font=("Times New Roman", 28, "bold"),
                      bg="white", fg="darkred")
        title.place(x=0, y=0, width=1366, height=50)

        # Input Label
        Label(self.root, text="Enter Number of Terms:",
              font=("Times New Roman", 20, "bold"), bg="white").place(x=400, y=200)

        # Input Entry
        self.input_entry = Entry(self.root, font=("Times New Roman", 20), width=20)
        self.input_entry.place(x=750, y=200)

        # Buttons
        Button(self.root, text="Generate", font=("Times New Roman", 16, "bold"),
               bg="green", fg="white", command=self.generate_fibonacci).place(x=400, y=260, width=140, height=45)

        Button(self.root, text="Clear", font=("Times New Roman", 16, "bold"),
               bg="red", fg="white", command=self.clear_all).place(x=550, y=260, width=100, height=45)

        Button(self.root, text="Copy", font=("Times New Roman", 16, "bold"),
               bg="orange", fg="white", command=self.copy_to_clipboard).place(x=660, y=260, width=100, height=45)

        Button(self.root, text="Save", font=("Times New Roman", 16, "bold"),
               bg="blue", fg="white", command=self.save_to_file).place(x=770, y=260, width=100, height=45)

        Button(self.root, text="Plot", font=("Times New Roman", 16, "bold"),
               bg="purple", fg="white", command=self.plot_series).place(x=880, y=260, width=100, height=45)

        # Result box
        self.text_frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        self.text_frame.place(x=400, y=330, width=700, height=250)

        self.scrollbar = Scrollbar(self.text_frame)
        self.scrollbar.pack(side=RIGHT, fill=Y)

        self.result_text = Text(self.text_frame, font=("Times New Roman", 14), wrap=WORD,
                                yscrollcommand=self.scrollbar.set, bg="white")
        self.result_text.pack(fill=BOTH, expand=1)
        self.scrollbar.config(command=self.result_text.yview)

    def generate_fibonacci(self):
        try:
            n = int(self.input_entry.get())
            if n <= 0:
                raise ValueError
            a, b = 0, 1
            self.series = []
            for _ in range(n):
                self.series.append(a)
                a, b = b, a + b
            self.result_text.delete(1.0, END)
            self.result_text.insert(END, "Fibonacci Series:\n" + ", ".join(map(str, self.series)))
            self.speak("Fibonacci series generated successfully.")
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid positive integer.")

    def clear_all(self):
        self.input_entry.delete(0, END)
        self.result_text.delete(1.0, END)

    def copy_to_clipboard(self):
        self.root.clipboard_clear()
        self.root.clipboard_append(self.result_text.get("1.0", END).strip())
        self.speak("Copied to clipboard.")

    def save_to_file(self):
        result = self.result_text.get("1.0", END).strip()
        if not result:
            messagebox.showinfo("Empty", "No data to save.")
            return
        file_path = filedialog.asksaveasfilename(defaultextension=".txt",
                                                 filetypes=[("Text files", "*.txt")])
        if file_path:
            with open(file_path, "w") as f:
                f.write(result)
            self.speak("File saved successfully.")

    def speak(self, text):
        engine = pyttsx3.init()
        engine.setProperty('rate', 150)
        engine.say(text)
        engine.runAndWait()

    def plot_series(self):
        if hasattr(self, 'series') and self.series:
            plt.figure(figsize=(8, 5))
            plt.plot(self.series, marker='o', linestyle='-', color='blue')
            plt.title("Fibonacci Series Graph", fontweight="bold")
            plt.xlabel("Term Index")
            plt.ylabel("Fibonacci Value")
            plt.grid(True)
            plt.tight_layout()
            plt.show()
        else:
            messagebox.showinfo("No Data", "Please generate the series first.")

if __name__ == "__main__":
    root = Tk()
    app = Fibonacci_Series(root)
    root.mainloop()
