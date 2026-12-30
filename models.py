from storageBackend import StorageManipulation
import decimal

class ExpenseTracker:

    def __init__(self):
        self.StorageManipulationFuncs = StorageManipulation()

    def showExpenses(
        self,
        category=None,
        startDate=None,
        endDate=None,
        startAmount=None,
        endAmount=None,
    ):
        filters = {
            "category": category,
            "startDate": startDate,
            "endDate": endDate,
            "startAmount": startAmount,
            "endAmount": endAmount,
        }
        rows = self.StorageManipulationFuncs.getRowsBackend(filters)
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
        checkDict = {
            "created": str,
            "description": str,
            "expense": int,
            "category": [
                "Food",
                "Transportation",
                "Housing & Utilities",
                "Entertainment & Leisure",
                "Shopping & Personal",
            ],
        }
        if (column != "category" and type(newData) == checkDict[column]) or (
            column == "category" and newData in checkDict["category"]
        ):
            self.StorageManipulationFuncs.editExpenseBackend(idMidend, column, newData)
        else:
            print("Incorrect format of the new Data! Change accordingly.")


def testModels():
    ExpenseTrackerTest = ExpenseTracker()
    print(
        ExpenseTrackerTest.showExpenses(
            'Food', None, None, decimal.Decimal('30'), decimal.Decimal('70')
        )
    )


if __name__ == "__main__":
    testModels()
