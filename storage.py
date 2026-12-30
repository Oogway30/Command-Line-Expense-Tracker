import sqlite3
from models import ExpenseTracker
expenseTracker = ExpenseTracker()
conn, cursor = expenseTracker.initializeDB()

cursor.execute("""CREATE TABLE IF NOT EXISTS expenses (
id INTEGER PRIMARY KEY,
created DATE,
expense DECIMAL(10,2),
category TEXT CHECK(category IN ("Food","Transportation","Housing & Utilities","Entertainment & Leisure","Shopping & Personal")),
description TEXT
)""")

expenses = [
    (1, "2026-12-01", 45.50, "Food", "Weekly groceries"),
    (2, "2026-12-02", 12.99, "Food", "Lunch at restaurant"),
    (3, "2026-12-03", 8.50, "Transportation", "Bus ticket"),
    (4, "2026-12-04", 65.00, "Transportation", "Fuel"),
    (5, "2026-12-05", 850.00, "Housing & Utilities", "Monthly rent"),
    (6, "2026-12-06", 75.40, "Housing & Utilities", "Electricity bill"),
    (7, "2026-12-07", 14.99, "Entertainment & Leisure", "Netflix subscription"),
    (8, "2026-12-08", 35.00, "Entertainment & Leisure", "Cinema tickets"),
    (9, "2026-12-09", 89.99, "Shopping & Personal", "New shoes"),
    (10, "2026-12-10", 24.50, "Shopping & Personal", "Skincare products"),
    (11, "2026-12-11", 32.75, "Food", "Supermarket shopping"),
    (12, "2026-12-12", 49.00, "Transportation", "Monthly transport pass"),
    (13, "2026-12-13", 39.99, "Housing & Utilities", "Internet bill"),
    (14, "2026-12-14", 19.99, "Entertainment & Leisure", "Video game"),
    (15, "2026-12-15", 59.90, "Shopping & Personal", "Winter jacket")
]


# Insert multiple record
cursor.executemany("INSERT INTO expenses (id, created, expense, category, description) VALUES (?,?,?,?,?)", expenses)

conn.commit()

conn.close()
