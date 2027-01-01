import sqlite3


class StorageManipulation:
    def initializeDB(self, funct):
        try:
            self.conn = sqlite3.connect("./expenses.db")
            self.cursor = self.conn.cursor()
            self.cursor.execute("""CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY,
            created DATE,
            expense INTEGER NOT NULL CHECK(typeof(expense) = 'integer'),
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

            if filters["startAmount"] is not None:
                query += " AND expense >= ?"
                params.append(filters["startAmount"])

            if filters["endAmount"] is not None:
                query += " AND expense <= ?"
                params.append(filters["endAmount"])
            rows = self.cursor.execute(query, tuple(params)).fetchall()
            self.conn.close()
            return rows
        except Exception as e:
            raise Exception(f"Something went wrong while fetching the rows! \n {e}")

    def addExpenseBackend(self, expenseN, category, description,date):
        try:
            self.initializeDB("addExpenseBackend")
            expenseG = (date, expenseN, category, description)
            self.cursor.execute(
                "INSERT INTO expenses (created, expense, category, description) VALUES (?,?,?,?)",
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
                (1, "2026-10-01", 4550, "Food", "Weekly groceries"),
                (2, "2026-10-03", 1299, "Food", "Restaurant lunch"),
                (3, "2026-10-05", 850, "Transportation", "Bus ticket"),
                (4, "2026-10-07", 6500, "Transportation", "Fuel"),
                (5, "2026-10-09", 85000, "Housing & Utilities", "Monthly rent"),
                (6, "2026-10-11", 7540, "Housing & Utilities", "Electricity bill"),
                (7, "2026-10-13", 1499, "Entertainment & Leisure", "Netflix subscription"),
                (8, "2026-10-15", 3500, "Entertainment & Leisure", "Cinema tickets"),
                (9, "2026-10-17", 8999, "Shopping & Personal", "New shoes"),
                (10, "2026-10-19", 2450, "Shopping & Personal", "Skincare products"),
                (11, "2026-11-01", 5275, "Food", "Supermarket shopping"),
                (12, "2026-11-03", 1890, "Food", "Pizza dinner"),
                (13, "2026-11-05", 4900, "Transportation", "Monthly transport pass"),
                (14, "2026-11-07", 2250, "Transportation", "Taxi ride"),
                (15, "2026-11-09", 85000, "Housing & Utilities", "Monthly rent"),
                (16, "2026-11-11", 3999, "Housing & Utilities", "Internet bill"),
                (17, "2026-11-13", 1999, "Entertainment & Leisure", "Video game"),
                (18, "2026-11-15", 4500, "Entertainment & Leisure", "Bowling night"),
                (19, "2026-11-17", 12000, "Shopping & Personal", "Winter jacket"),
                (20, "2026-11-19", 3499, "Shopping & Personal", "Personal care products"),
                (21, "2026-12-01", 6325, "Food", "Weekly groceries"),
                (22, "2026-12-03", 2850, "Food", "Restaurant dinner"),
                (23, "2026-12-05", 1540, "Transportation", "Bus tickets"),
                (24, "2026-12-07", 7000, "Transportation", "Fuel"),
                (25, "2026-12-09", 85000, "Housing & Utilities", "Monthly rent"),
                (26, "2026-12-11", 9240, "Housing & Utilities", "Electricity bill"),
                (27, "2026-12-13", 2999, "Entertainment & Leisure", "Cinema and snacks"),
                (28, "2026-12-15", 5500, "Entertainment & Leisure", "Concert tickets"),
                (29, "2026-12-17", 7990, "Shopping & Personal", "New clothes"),
                (30, "2026-12-19", 4250, "Shopping & Personal", "Haircare products"),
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
        "category": "Entertainment & Leisure",
        "startDate": None,
        "endDate": None,
        "startAmount": None,
        "endAmount": 4500,
    }
    print(x.getRowsBackend(filters=testFilters))
    print(len(x.getRowsBackend(filters=testFilters)))
    """Connected Successfully! (getRowsBackend)
    [(11, '2026-11-01', 52.75, 'Food', 'Supermarket shopping')]
    Connected Successfully! (getRowsBackend)
    1"""
    #x.addSampleData()
    conn = sqlite3.connect("./expenses.db")
    cursor = conn.cursor()
    cursor.execute("")