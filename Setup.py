import cx_Freeze
import sys
import os

base = None
if sys.platform == "win32":
    base = "Win32GUI"

# Set environment variables for Tcl/Tk
os.environ['TCL_LIBRARY'] = r"C:\Users\HP\AppData\Local\Programs\Python\Python312\tcl\tcl8.6"
os.environ['TK_LIBRARY'] = r"C:\Users\HP\AppData\Local\Programs\Python\Python312\tcl\tk8.6"

# Define paths to DLLs
tcl_dll = r"C:\Users\HP\AppData\Local\Programs\Python\Python312\DLLs\tcl86t.dll"
tk_dll = r"C:\Users\HP\AppData\Local\Programs\Python\Python312\DLLs\tk86t.dll"

python_dll = r"C:\Users\HP\AppData\Local\Programs\Python\Python312\python312.dll"
python3_dll = r"C:\Users\HP\AppData\Local\Programs\Python\Python312\python3.dll"


# Files and folders to include
include_files = [
    r"D:\HexSoftwares Projects\Fibonacci_Generator\Fibonacci logo.ico",
    tcl_dll,
    tk_dll,
    r"D:\HexSoftwares Projects\Fibonacci_Generator\CollegeImages",
    r"D:\HexSoftwares Projects\Fibonacci_Generator\Main.py",
    r"D:\HexSoftwares Projects\Fibonacci_Generator\Fibonacci.py",
    python_dll,
    python3_dll,
]

# Setup configuration
cx_Freeze.setup(
    name="Fibonacci Generator",
    version="2.8",
    options={"build_exe": {
        "packages": ["tkinter", "os", "PIL", "pyttsx3", "difflib"],
        "include_files": include_files
    }},
    executables=[cx_Freeze.Executable(
        "Splash.py",
        base=base,
        icon=r"D:\HexSoftwares Projects\Fibonacci_Generator\Fibonacci logo.ico"
    )]
)
