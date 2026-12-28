import sqlite3
from pathlib import Path

from models import Expense

DB_PATH = Path(__file__).with_name("expenses.db")

class ExpenseTracker:
    """ Handles all database work for expenses."""
    
    def __init__(self,db_path=DB_PATH):
        self.con = sqlite3.connect(db_path)
        self.con.execute("PRAGMA foreign_keys = ON")
        
    def add(self, expense): # CREATE
        with self.con:
            self.con.execute(
                "INSERT OR IGNORE INTO categories (name) VALUES (?)",
                (expense.category,),
            )
            category_id = self.con.execute(
                "SELECT id FROM categories WHERE name= ?",
                (expense.category,),
            ).fetchone()[0]
            cursor = self.con.execute(
                "INSERT INTO expenses(category_id, amount_paise, spent_on, note)"
                "VALUES (?, ?, ?, ?)",
                (category_id, round(expense.rupees * 100),expense.spent_on, expense.note),
            )
        return cursor.lastrowid  # ID of the new expense
    
    def list_all(self): # Read
        return self.con.execute("""
            SELECT expenses.id, spent_on, name, amount_paise, note
            FROM expenses
            JOIN categories ON expenses.category_id = categories.id
            ORDER BY spent_on, expenses.id
        """).fetchall()
        
    def update_amount(self, expense_id, rupees): # Update
        with self.con:
            cursor = self.con.execute(
                "UPDATE expenses SET amount_paise = ? WHERE id = ?",
                (round(rupees * 100), expense_id),
            )
        return cursor.rowcount > 0 # Return False if id not found
        
    def delete(self, expense_id): # Delete
        with self.con:
            cursor = self.con.execute(
                "DELETE FROM expenses WHERE id = ?", (expense_id,)
            )
        return cursor.rowcount > 0
    
    def total(self):
        """ Return the sum of all expenses in rupees."""
        paise = self.con.execute(
            "SELECT SUM(amount_paise) From expenses"
        ).fetchone()[0]
        return (paise or 0) / 100
    
    def monthly_totals(self):
         return self.con.execute("""
            SELECT substr(spent_on, 1, 7) AS month, SUM(amount_paise)
            FROM expenses
            GROUP BY month
            ORDER BY month
        """).fetchall()
    
    def set_budget(self, category, month, rupees):
        """Create or replace a category's budget for a month."""
        with self.con:
            self.con.execute(
                "INSERT OR IGNORE INTO categories (name) VALUES (?)",
                (category,),
            )
            category_id = self.con.execute(
                "SELECT id FROM categories WHERE name = ?",
                (category,),
            ).fetchone()[0]
            self.con.execute("""
                INSERT INTO budgets (category_id, month, limit_paise)
                VALUES (?, ?, ?)
                ON CONFLICT (category_id, month)
                DO UPDATE SET limit_paise = excluded.limit_paise
            """, (category_id, month, round(rupees * 100)))

    def budget_status(self, month):
        """Return (category, limit_paise, spent_paise) for a month."""
        return self.con.execute("""
            SELECT name, limit_paise, COALESCE(SUM(amount_paise), 0)
            FROM budgets
            JOIN categories ON categories.id = budgets.category_id
            LEFT JOIN expenses
                ON expenses.category_id = budgets.category_id
                AND substr(spent_on, 1, 7) = budgets.month
            WHERE month = ?
            GROUP BY budgets.id
            ORDER BY name
        """, (month,)).fetchall()
    
    def close(self):
        self.con.close()
        
if __name__ == "__main__": # runs only with: python tracker.py
    tracker = ExpenseTracker()

    tracker.close()
        