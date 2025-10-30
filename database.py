import sqlite3
from datetime import datetime

class ExpenseDatabase:
    def __init__(self, db_file="expenses.db"):
        """Initialize database connection and create table if not exists"""
        self.db_file = db_file
        self.conn = sqlite3.connect(db_file)
        self.create_table()
    
    def create_table(self):
        """Create expenses table if it doesn't exist"""
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                category TEXT NOT NULL,
                amount REAL NOT NULL,
                description TEXT,
                date TEXT NOT NULL
            )
        ''')
        self.conn.commit()
    
    def add_expense(self, category, amount, description):
        """Add a new expense to the database"""
        cursor = self.conn.cursor()
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute('''
            INSERT INTO expenses (category, amount, description, date)
            VALUES (?, ?, ?, ?)
        ''', (category, amount, description, date))
        self.conn.commit()
        return cursor.lastrowid
    
    def get_all_expenses(self):
        """Retrieve all expenses from the database"""
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM expenses ORDER BY date DESC')
        return cursor.fetchall()
    
    def get_expenses_by_category(self):
        """Get total expenses grouped by category"""
        cursor = self.conn.cursor()
        cursor.execute('''
            SELECT category, SUM(amount) as total
            FROM expenses
            GROUP BY category
        ''')
        return cursor.fetchall()
    
    def delete_expense(self, expense_id):
        """Delete an expense by its ID"""
        cursor = self.conn.cursor()
        cursor.execute('DELETE FROM expenses WHERE id = ?', (expense_id,))
        self.conn.commit()
    
    def update_expense(self, expense_id, category, amount, description):
        """Update an existing expense"""
        cursor = self.conn.cursor()
        cursor.execute('''
            UPDATE expenses
            SET category = ?, amount = ?, description = ?
            WHERE id = ?
        ''', (category, amount, description, expense_id))
        self.conn.commit()
    
    def close(self):
        """Close the database connection"""
        self.conn.close()