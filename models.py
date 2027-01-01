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
            "startAmount": int(startAmount*100) if startAmount != None else startAmount,
            "endAmount": int(endAmount*100) if endAmount is not None else endAmount,
        }
        print(filters)
        rows = self.StorageManipulationFuncs.getRowsBackend(filters)
        formatedRows = dict()
        for row in rows:
            formatedRows[row[0]] = {
                "expense": int(row[2]/100),
                "category": row[3],
                "description": row[-1],
                "date": row[1],
            }
        return formatedRows

    def addExpense(self, expenseN, category, description,date):
        self.StorageManipulationFuncs.addExpenseBackend(
              int(expenseN*100), category, description,date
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
        if column in checkDict:
            if (column != "category" and type(newData) == checkDict[column] and column != "expense") or (
                column == "category" and newData in checkDict["category"]
            ): 
                self.StorageManipulationFuncs.editExpenseBackend(idMidend, column, newData)
            elif column == "expense":
                self.StorageManipulationFuncs.editExpenseBackend(idMidend, int(column*100), newData)
            else:
                print("Incorrect format of the new Data! Change accordingly.")
        else:
            print("Invalid column!")

def testModels():
    ExpenseTrackerTest = ExpenseTracker()
    print(
        ExpenseTrackerTest.showExpenses(
            'Entertainment & Leisure', None, None, None,45.00
        )
    )


if __name__ == "__main__":
    testModels()
