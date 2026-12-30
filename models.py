import sqlite3
from storage import StorageManipulation
class ExpenseTracker:
    def __init__(self):
        self.StorageManipulationFuncs = StorageManipulation()
    def showExpenses(self):
        
        rows = self.StorageManipulationFuncs.getRowsBackend()
        
        formatedRows = dict()
        for row in rows:
            formatedRows[row[0]] = {
            "expense": row[2],
            "category": row[3],
            "description": row[-1],
            "date": row[1]
            }
        return formatedRows 
    def addExpense(self,id,date,expenseN,category,description):
       self.StorageManipulationFuncs.addExpenseBackend(id,date,expenseN,category,description)
       
def testModels():
    ExpenseTrackerTest = ExpenseTracker()
    print(ExpenseTrackerTest.showExpenses())

if __name__ == "__main__":
    testModels()