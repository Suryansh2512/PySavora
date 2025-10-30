import tkinter as tk
from ttkthemes import ThemedTk
from database import ExpenseDatabase
from gui import ExpenseTrackerGUI

def main():
    # Create the main window with modern theme
    root = ThemedTk(theme="arc")
    
    # Initialize the database
    db = ExpenseDatabase()
    
    # Create the GUI with the database connection
    app = ExpenseTrackerGUI(root, db)
    
    # Start the application
    root.mainloop()
    
    # Close the database connection when the app closes
    db.close()

if __name__ == "__main__":
    main()