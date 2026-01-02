"""
To-Do List Manager Application
Main entry point for the application
"""

import tkinter as tk
from ui import TodoApp


def main():
    """Main function to run the To-Do List application"""
    # Create root window
    root = tk.Tk()
    
    # Initialize application
    app = TodoApp(root)
    
    # Run the application
    root.mainloop()


if __name__ == "__main__":
    main()
