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

    def getRowsBackend(self, filters):
        try:
            self.initializeDB("getRowsBackend")
            query = "SELECT * FROM expenses WHERE 1=1"
            params = []
            if filters["category"] is not None and filters["category"] in [
                "Food",
                "Transportation",
                "Housing & Utilities",
                "Entertainment & Leisure",
                "Shopping & Personal",
            ]:
                query += f" AND category = ?"
                params.append(filters["category"])

            if filters["startDate"] is not None:
                query += " AND created >= ?"
                params.append(filters["startDate"])

            if filters["endDate"] is not None:
                query += " AND created <= ?"
                params.append(filters["endDate"])

            if filters["endAmount"] is not None:
                query += " AND expense <= ?"
                params.append(filters["endAmount"])

            if filters["startAmount"] is not None:
                query += " AND expense >= ?"
                params.append(filters["startAmount"])
            rows = self.cursor.execute(query, tuple(params)).fetchall()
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

            self.initializeDB("editExpenseBackend")
            self.cursor.execute(
                f"UPDATE expenses SET {column} = ? WHERE id = ?",
                (newData, idBackend),
            )
            print(f"{self.cursor.rowcount} Rows changed")
            self.conn.commit()
            self.conn.close()
            print("Edited Successfully!")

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

    def emptyTable(self):
        try:
            self.initializeDB("emptyTable")
            self.cursor.execute("DELETE FROM expenses")
            print(f"{self.cursor.rowcount} Rows changed")
            self.conn.commit()
            self.conn.close()
            print("Emptied Successfully!")
            
        except Exception as e:
            print(f"Something went wrong! {e}")

    def addSampleData(self):
        try:
            self.initializeDB("addSampleData")
            sampleExpenses = [
                (1, "2026-10-01", 45.50, "Food", "Weekly groceries"),
                (2, "2026-10-03", 12.99, "Food", "Restaurant lunch"),
                (3, "2026-10-05", 8.50, "Transportation", "Bus ticket"),
                (4, "2026-10-07", 65.00, "Transportation", "Fuel"),
                (5, "2026-10-09", 850.00, "Housing & Utilities", "Monthly rent"),
                (6, "2026-10-11", 75.40, "Housing & Utilities", "Electricity bill"),
                (7, "2026-10-13", 14.99, "Entertainment & Leisure", "Netflix subscription"),
                (8, "2026-10-15", 35.00, "Entertainment & Leisure", "Cinema tickets"),
                (9, "2026-10-17", 89.99, "Shopping & Personal", "New shoes"),
                (10, "2026-10-19", 24.50, "Shopping & Personal", "Skincare products"),
                (11, "2026-11-01", 52.75, "Food", "Supermarket shopping"),
                (12, "2026-11-03", 18.90, "Food", "Pizza dinner"),
                (13, "2026-11-05", 49.00, "Transportation", "Monthly transport pass"),
                (14, "2026-11-07", 22.50, "Transportation", "Taxi ride"),
                (15, "2026-11-09", 850.00, "Housing & Utilities", "Monthly rent"),
                (16, "2026-11-11", 39.99, "Housing & Utilities", "Internet bill"),
                (17, "2026-11-13", 19.99, "Entertainment & Leisure", "Video game"),
                (18, "2026-11-15", 45.00, "Entertainment & Leisure", "Bowling night"),
                (19, "2026-11-17", 120.00, "Shopping & Personal", "Winter jacket"),
                (20, "2026-11-19", 34.99, "Shopping & Personal", "Personal care products"),
                (21, "2026-12-01", 63.25, "Food", "Weekly groceries"),
                (22, "2026-12-03", 28.50, "Food", "Restaurant dinner"),
                (23, "2026-12-05", 15.40, "Transportation", "Bus tickets"),
                (24, "2026-12-07", 70.00, "Transportation", "Fuel"),
                (25, "2026-12-09", 850.00, "Housing & Utilities", "Monthly rent"),
                (26, "2026-12-11", 92.40, "Housing & Utilities", "Electricity bill"),
                (27, "2026-12-13", 29.99, "Entertainment & Leisure", "Cinema and snacks"),
                (28, "2026-12-15", 55.00, "Entertainment & Leisure", "Concert tickets"),
                (29, "2026-12-17", 79.90, "Shopping & Personal", "New clothes"),
                (30, "2026-12-19", 42.50, "Shopping & Personal", "Haircare products"),
            ]
            self.cursor.executemany(
                "INSERT INTO expenses (id, created, expense, category, description) VALUES (?,?,?,?,?)",
                sampleExpenses,
            )
            print(f"{self.cursor.rowcount} Rows changed")
            self.conn.commit()
            self.conn.close()
            print("Samples added Successfully!")
        except Exception as e:
            print(f"Something went wrong! {e}")
        
if __name__ =="__main__":
    x = StorageManipulation()
    #"Food","Transportation","Housing & Utilities","Entertainment & Leisure","Shopping & Personal"
    testFilters = {
        "category": "Food",
        "startDate": "2026-10-25",
        "endDate": None,
        "startAmount": 30,
        "endAmount": 60,
    }
    print(x.getRowsBackend(filters=testFilters))
    print(len(x.getRowsBackend(filters=testFilters)))
    """Connected Successfully! (getRowsBackend)
    [(11, '2026-11-01', 52.75, 'Food', 'Supermarket shopping')]
    Connected Successfully! (getRowsBackend)
    1"""
    #x.addSampleData()