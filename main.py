import tkinter as tk
from tkinter import ttk
import sys
import os

# Add the project root to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from gui.main_window import ModernFitnessDietTracker
from utils.constants import COLORS

def configure_styles():
    style = ttk.Style()
    
    # Configure button styles
    style.configure('Accent.TButton', background=COLORS['accent'], foreground='white', font=('Arial', 10, 'bold'))
    style.configure('Success.TButton', background=COLORS['success'], foreground='white', font=('Arial', 10, 'bold'))
    style.configure('Danger.TButton', background=COLORS['danger'], foreground='white', font=('Arial', 10, 'bold'))
    
    # Map button colors
    style.map('Accent.TButton', background=[('active', COLORS['accent']), ('pressed', COLORS['accent'])])
    style.map('Success.TButton', background=[('active', COLORS['success']), ('pressed', COLORS['success'])])
    style.map('Danger.TButton', background=[('active', COLORS['danger']), ('pressed', COLORS['danger'])])

def main():
    if len(sys.argv) > 1:
        print("This is a GUI application. Please run it without command-line arguments:")
        print(f"python3 {os.path.basename(__file__)}")
        return
    
    root = tk.Tk()
    configure_styles()
    app = ModernFitnessDietTracker(root)
    root.mainloop()

if __name__ == "__main__":
    main()