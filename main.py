"""Personal Expense Tracker - BCA project (Python + SQLite)."""
import sqlite3
from datetime import date

DB = "expenses.db"

def connect():
    conn = sqlite3.connect(DB)
    conn.execute("""CREATE TABLE IF NOT EXISTS expenses(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL, amount REAL NOT NULL,
        category TEXT NOT NULL, expense_date TEXT NOT NULL, note TEXT DEFAULT '')""")
    return conn

def add_expense(conn, title, amount, category, expense_date=None, note=""):
    conn.execute("INSERT INTO expenses(title,amount,category,expense_date,note) VALUES(?,?,?,?,?)",
                 (title, amount, category, expense_date or date.today().isoformat(), note)); conn.commit()

def list_expenses(conn):
    return conn.execute("SELECT id,title,amount,category,expense_date,note FROM expenses ORDER BY expense_date DESC,id DESC").fetchall()

def total_by_category(conn):
    return conn.execute("SELECT category,ROUND(SUM(amount),2) FROM expenses GROUP BY category ORDER BY SUM(amount) DESC").fetchall()

def monthly_total(conn, month):  # month = YYYY-MM
    row = conn.execute("SELECT ROUND(COALESCE(SUM(amount),0),2) FROM expenses WHERE expense_date LIKE ?", (month+"%",)).fetchone()
    return row[0]

def delete_expense(conn, expense_id):
    cur = conn.execute("DELETE FROM expenses WHERE id=?", (expense_id,)); conn.commit(); return cur.rowcount

def main():
    conn = connect()
    while True:
        print("\n1 Add  2 List  3 Category summary  4 Monthly total  5 Delete  6 Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            add_expense(conn, input("Title: "), float(input("Amount: ")), input("Category: "),
                        input("Date YYYY-MM-DD (blank=today): ") or None, input("Note: ")); print("Added.")
        elif choice == "2":
            for r in list_expenses(conn): print(f"ID:{r[0]} | {r[4]} | {r[1]} | Rs.{r[2]} | {r[3]} | {r[5]}")
        elif choice == "3":
            for cat, total in total_by_category(conn): print(f"{cat}: Rs.{total}")
        elif choice == "4":
            month = input("Month YYYY-MM: "); print(f"Total for {month}: Rs.{monthly_total(conn, month)}")
        elif choice == "5":
            print("Deleted." if delete_expense(conn, int(input("Expense ID: "))) else "Not found.")
        elif choice == "6": break
        else: print("Invalid choice.")
    conn.close()

if __name__ == "__main__":
    main()
