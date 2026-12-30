import sqlite3
from storageBackend import StorageManipulation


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
                "date": row[1],
            }
        return formatedRows

    def addExpense(self, idMidend, date, expenseN, category, description):
        self.StorageManipulationFuncs.addExpenseBackend(
            idMidend, date, expenseN, category, description
        )

    def removeExpense(self, idMidend):
        self.StorageManipulationFuncs.removeExpenseBackend(idMidend)

    def editExpense(self, idMidend, column, newData):
        self.StorageManipulationFuncs.editExpenseBackend(idMidend, column, newData)


def testModels():
    ExpenseTrackerTest = ExpenseTracker()


if __name__ == "__main__":
    testModels()
