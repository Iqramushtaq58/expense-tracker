from flask import Flask, render_template, request, redirect
import sqlite3, os

app = Flask(__name__)
DB_PATH = "data/expenses.db"
os.makedirs("data", exist_ok=True)

# Predefined categories
EXPENSE_CATEGORIES = ["Food", "Transport", "Shopping", "Rent", "Bills", "Entertainment"]
INCOME_CATEGORIES = ["Salary", "Bonus", "Freelance", "Investment", "Other"]

# Initialize DB
conn = sqlite3.connect(DB_PATH)
c = conn.cursor()
c.execute("""
CREATE TABLE IF NOT EXISTS transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    type TEXT,
    amount REAL,
    category TEXT,
    description TEXT
)
""")
conn.commit()
conn.close()

@app.route("/")
def home():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT * FROM transactions")
    rows = c.fetchall()
    conn.close()

    total_income = sum(r[2] for r in rows if r[1] == "Income")
    total_expense = sum(r[2] for r in rows if r[1] == "Expense")
    balance = total_income - total_expense

    income_count = sum(1 for r in rows if r[1] == "Income")
    expense_count = sum(1 for r in rows if r[1] == "Expense")

    return render_template("index.html",
                           rows=rows,
                           total_income=total_income,
                           total_expense=total_expense,
                           balance=balance,
                           income_count=income_count,
                           expense_count=expense_count,
                           expense_categories=EXPENSE_CATEGORIES,
                           income_categories=INCOME_CATEGORIES)

@app.route("/add", methods=["POST"])
def add():
    t_type = request.form["type"]
    amount = float(request.form["amount"])
    category = request.form["category"]
    description = request.form["description"]

    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("INSERT INTO transactions (type, amount, category, description) VALUES (?, ?, ?, ?)",
              (t_type, amount, category, description))
    conn.commit()
    conn.close()
    return redirect("/")

@app.route("/delete/<int:id>")
def delete(id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("DELETE FROM transactions WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect("/")

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    if request.method == "POST":
        t_type = request.form["type"]
        amount = float(request.form["amount"])
        category = request.form["category"]
        description = request.form["description"]
        c.execute("UPDATE transactions SET type=?, amount=?, category=?, description=? WHERE id=?",
                  (t_type, amount, category, description, id))
        conn.commit()
        conn.close()
        return redirect("/")
    else:
        c.execute("SELECT * FROM transactions WHERE id=?", (id,))
        row = c.fetchone()
        conn.close()
        return render_template("edit.html",
                               row=row,
                               expense_categories=EXPENSE_CATEGORIES,
                               income_categories=INCOME_CATEGORIES)

if __name__ == "__main__":
    app.run(debug=True)
