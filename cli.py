import argparse
import decimal
from models import ExpenseTracker

"""
Add and list entries.
Add filters.
Add editing and deleting.
Add summaries.
Test the storage layer with a temporary database.
"""



def display_expenses(expenses):

    padding = "    "

    print()

    if not expenses:
        print(padding + "No expenses found!")
        print()
        return

    headers = ["ID", "Date", "Expense", "Category", "Description"]

    rows = []

    for expense_id, details in expenses.items():
        rows.append([
            str(expense_id),
            str(details["date"]),
            f"{details['expense']:.2f}",
            str(details["category"]),
            str(details["description"])
        ])

    widths = [
        max(len(headers[i]), max(len(row[i]) for row in rows))
        for i in range(len(headers))
    ]

    def format_row(row):
        return padding + "  ".join(
            f"{value:<{widths[i]}}"
            for i, value in enumerate(row)
        )

    print(format_row(headers))

    print(padding + "-" * (sum(widths) + 2 * (len(headers) - 1)))

    for row in rows:
        print(format_row(row))

    print()

def main():
    ExpenseTrackerMain = ExpenseTracker()
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(
        help="Available commands", dest="command", metavar="command"
    )

    addExpense = subparsers.add_parser("add", help="add a Task")
    addExpense.add_argument(
        "amount", type=float, help="Amount of the expense (e.g., 25.50)"
    )
    addExpense.add_argument(
        "category",
        metavar="category",
        choices=[
            "Food",
            "Transportation",
            "Housing & Utilities",
            "Entertainment & Leisure",
            "Shopping & Personal",
        ],
        help="Choose a category: Food, Transportation, Housing & Utilities, Entertainment & Leisure, Shopping & Personal",
    )
    addExpense.add_argument(
        "description", help="Description of the expense (e.g., Weekly groceries)"
    )

    addExpense.add_argument(
        "-dt", "--date", help="Date of the expense in YYYY-MM-DD format (optional)"
    )

    removeExpense = subparsers.add_parser("remove", help="remove an Expense")
    removeExpense.add_argument("id", type=int, help="ID of the expense to remove")

    listExpenses = subparsers.add_parser("list", help="list Expenses")
    listExpenses.add_argument(
        "-c",
        "--category",
        choices=[
            "Food",
            "Transportation",
            "Housing & Utilities",
            "Entertainment & Leisure",
            "Shopping & Personal",
        ],
        help="Filter expenses by category",
    )

    listExpenses.add_argument(
        "-sD",
        "--start_Date", help="Filter expenses from this date (YYYY-MM-DD)"
    )
    listExpenses.add_argument(
        "-eD",
        "--end_Date", help="Filter expenses up to this date (YYYY-MM-DD)"
    )

    listExpenses.add_argument(
        "-sA"
        "--start_Amount",
        type=float,
        help="Minimum expense amount (e.g., 10.00)",
    )
    listExpenses.add_argument(
        "-eA"
        "--end_Amount",
        type=float,
        help="Maximum expense amount (e.g., 100.00)",
    )

    args = parser.parse_args()
    if args.command == "add":
        print(args)
        infoExpense = list(vars(args).values())[1:]
        ExpenseTrackerMain.addExpense(*infoExpense)
        print(args)

    if args.command == "list":
        filters = list(vars(args).values())[1:]
        print(filters)
        display_expenses(ExpenseTrackerMain.showExpenses(*filters)) 


if __name__ == "__main__":
    main()
