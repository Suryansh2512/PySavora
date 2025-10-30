# Expense Tracker

A simple expense tracking application built with Python and Tkinter.

## Features

- Add expenses with category, amount, and description
- View and delete existing expenses
- See expense summaries by category
- Data persistence using SQLite database
- Clean and user-friendly interface

## Requirements

- Python 3.x
- Tkinter (usually comes with Python installation)
- SQLite3 (included in Python standard library)
- matplotlib (for graphs and charts)
- ttkthemes (for modern UI styling)

## Installation

1. Clone or download this repository
2. Install required packages:
```bash
pip install matplotlib ttkthemes
```

## Installation

1. Clone or download this repository
2. No additional package installation is required as the app uses only standard library modules

## Usage

1. Run the application:
```bash
python main.py
```

2. The application has two main tabs:
   - **Add Expense**: Enter new expenses and view/delete existing ones
   - **View Summary**: See total spending by category and overall total

3. To add an expense:
   - Select a category from the dropdown
   - Enter the amount
   - Add an optional description
   - Click "Add Expense"

4. To delete an expense:
   - Select the expense from the list
   - Click "Delete Selected"

5. To view summaries:
   - Click the "View Summary" tab
   - Click "Refresh Summary" to update the totals

## Data Storage

All expenses are stored in a local SQLite database file (`expenses.db`) which is created automatically when you first run the application.