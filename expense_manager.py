import sqlite3
from datetime import datetime
from tabulate import tabulate
import pandas as pd


class ExpenseManager:
    def __init__(self):
        self.conn = sqlite3.connect("data/expenses.db")
        self.create_table()

    def create_table(self):
        query = """CREATE TABLE IF NOT EXISTS expenses(
                    id INTEGER PRIMARY KEY,
                    type TEXT,
                    amount REAL,
                    category TEXT,
                    date TEXT
                )"""
        self.conn.execute(query)

    def add_expense(self, amount, category):
        query = "INSERT INTO expenses(type, amount, category, date) VALUES (?, ?, ?, ?)"
        self.conn.execute(
            query,
            ("expense", amount, category, datetime.now().strftime("%Y-%m-%d %H:%M")),
        )
        self.conn.commit()
        print("✅ Expense added successfully!")

    def add_income(self, amount):
        query = "INSERT INTO expenses(type, amount, category, date) VALUES (?, ?, ?, ?)"
        self.conn.execute(
            query,
            ("income", amount, "General", datetime.now().strftime("%Y-%m-%d %H:%M")),
        )
        self.conn.commit()
        print("✅ Income added successfully!")

    def show_report(self):
        cursor = self.conn.execute(
            "SELECT type, SUM(amount) FROM expenses GROUP BY type"
        )
        summary = cursor.fetchall()
        print("\n📊 Summary Report:")
        print(tabulate(summary, headers=["Type", "Total"], tablefmt="grid"))

        cursor = self.conn.execute(
            "SELECT type, amount, category, date FROM expenses ORDER BY date DESC"
        )
        details = cursor.fetchall()
        print("\n📜 Detailed Transactions:")
        print(
            tabulate(
                details, headers=["Type", "Amount", "Category", "Date"], tablefmt="grid"
            )
        )

    def search_expenses(self, keyword):
        query = "SELECT type, amount, category, date FROM expenses WHERE category LIKE ? OR type LIKE ? ORDER BY date DESC"
        cursor = self.conn.execute(query, (f"%{keyword}%", f"%{keyword}%"))
        results = cursor.fetchall()

        if results:
            print(f"\n🔎 Search Results for '{keyword}':")
            print(
                tabulate(
                    results,
                    headers=["Type", "Amount", "Category", "Date"],
                    tablefmt="grid",
                )
            )
        else:
            print(f"❌ No records found for '{keyword}'.")

    def export_to_csv(self, filename="data/expenses_export.csv"):
        df = pd.read_sql_query("SELECT * FROM expenses", self.conn)
        df.to_csv(filename, index=False)
        print(f"📂 Data exported to {filename}")

    def export_to_excel(self, filename="data/expenses_export.xlsx"):
        df = pd.read_sql_query("SELECT * FROM expenses", self.conn)
        df.to_excel(filename, index=False)
        print(f"📂 Data exported to {filename}")
