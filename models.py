import sqlite3
class ExpenseTracker:
    def initializeDB(self):
        self.conn = sqlite3.connect("expenses.db")
        self.cursor = self.conn.cursor()
        print("successfully connected!")
    
    def showExpenses(self):
        self.initializeDB()
        rows = self.cursor.execute("SELECT * FROM expenses").fetchall()
        self.conn.close()
        formatedRows = dict()
        for row in rows:
            formatedRows[row[0]] = {
            "expense": row[2],
            "category": row[3],
            "description": row[-1],
            "date": row[1]
            }
        return formatedRows 
    #def addExpense(self,expense):
    #    self.cursor.execute("INSERT INTO expenses (id, created, expense, category, description) VALUES (?,?,?,?,?)", expense)
def testModels():
    ExpenseTrackerTest = ExpenseTracker()
    print(ExpenseTrackerTest.showExpenses())

if __name__ == "__main__":
    testModels()