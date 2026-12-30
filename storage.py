import sqlite3
from models import ExpenseTracker



class StorageManipulation:
    def initializeDB(self):
        try:
            self.conn = sqlite3.connect("expenses.db")
            self.cursor = self.conn.cursor()
            self.cursor.execute("""CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY,
            created DATE,
            expense DECIMAL(10,2),
            category TEXT CHECK(category IN ("Food","Transportation","Housing & Utilities","Entertainment & Leisure","Shopping & Personal")),
            description TEXT
            )""")

            print("successfully connected!")
        except Exception as e:
            raise Exception(f"Something went wrong while connecting {e}")

    def getRowsBackend(self):
        try:
            self.initializeDB()
            rows = self.cursor.execute("SELECT * FROM expenses").fetchall()
            self.conn.close()
            return rows
        except Exception as e:
            raise Exception(f"Something went wrong while fetching the rows! \n {e}")
        
    def addExpenseBackend(self,id,date,expenseN,category,description):
        try:
            expenseG = (id,date,expenseN,category,description)
            self.cursor.execute("INSERT INTO expenses (id, created, expense, category, description) VALUES (?,?,?,?,?)", expenseG)
            self.conn.commit()
        except Exception as e:
            raise Exception(f"Something went wrong while adding the expense! \n {e}")