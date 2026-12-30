import sqlite3


class StorageManipulation:
    def initializeDB(self, funct):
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

            print(f"Connected Successfully! ({funct})")
        except Exception as e:
            raise Exception(f"Something went wrong while connecting {e}")

    def getRowsBackend(self):
        try:
            self.initializeDB("getRowsBackend")
            rows = self.cursor.execute("SELECT * FROM expenses").fetchall()
            self.conn.close()
            return rows
        except Exception as e:
            raise Exception(f"Something went wrong while fetching the rows! \n {e}")

    def addExpenseBackend(self, id, date, expenseN, category, description):
        try:
            self.initializeDB("addExpenseBackend")
            expenseG = (id, date, expenseN, category, description)
            self.cursor.execute(
                "INSERT INTO expenses (id, created, expense, category, description) VALUES (?,?,?,?,?)",
                expenseG,
            )
            print(f"{self.cursor.rowcount} Rows changed")
            self.conn.commit()
            self.conn.close()
            print("Added Successfully!")
        except Exception as e:
            raise Exception(f"Something went wrong while adding the expense! \n {e}")

    def removeExpenseBackend(self, idBackend):
        try:
            self.initializeDB("removeExpenseBackend")
            self.cursor.execute("DELETE FROM expenses WHERE id = ?", (idBackend,))
            self.cursor.execute(
                "UPDATE expenses SET id = id-1 WHERE id > ? ", (idBackend,)
            )
            print(f"{self.cursor.rowcount} Rows changed")
            self.conn.commit()
            self.conn.close()
            print("Removed Successfully!")
        except Exception as e:
            raise Exception(f"Something went wrong while removing the expense! \n {e}")

    def editExpenseBackend(self, idBackend, column, newData):
        try:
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
                self.initializeDB("editExpenseBackend")
                self.cursor.execute(
                    f"UPDATE expenses SET {column} = ? WHERE id = ?",
                    (newData, idBackend),
                )
                print(f"{self.cursor.rowcount} Rows changed")
                self.conn.commit()
                self.conn.close()
                print("Edited Successfully!")
            else:
                print("Incorrect format of the new Data! Change accordingly.")
        except Exception as e:
            raise Exception(f"Something went wrong while removing the expense! \n {e}")

    def getRowBackend(self, id):
        try:
            self.initializeDB("getRowBackend")
            row = self.cursor.execute(
                "SELECT * FROM expenses WHERE id = ?", (id,)
            ).fetchone()
            self.conn.close()
            return row
        except Exception as e:
            raise Exception(f"Something went wrong while fetching the row! \n {e}")


x = StorageManipulation()
print(x.getRowBackend(11))
