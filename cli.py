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

    # Print the table header
    print(
        f"{'ID':<6}"
        f"{'Date':<15}"
        f"{'Expense':<12}"
        f"{'Category':<18}"
        f"{'Description':<30}"
    )

    # Print a separator line
    print("-" * 81)

    # Iterate through every expense in the dictionary
    for expense_id, details in expenses.items():

        # Extract the individual values
        date = details["date"]
        expense = details["expense"]
        category = details["category"]
        description = details["description"]

        # Print the values in aligned columns
        print(
            f"{expense_id:<6}"
            f"{date:<15}"
            f"{expense:<12.2f}"
            f"{category:<18}"
            f"{description:<30}"
        )


def main():
    ExpenseTrackerMain = ExpenseTracker()
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(
        help="Available commands", dest="command", metavar="command"
    )

    addExpense = subparsers.add_parser("add", help="add a Task")
    addExpense.add_argument(
        "amount", type=decimal.Decimal, help="Amount of the expense (e.g., 25.50)"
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
        type=decimal.Decimal,
        help="Minimum expense amount (e.g., 10.00)",
    )
    listExpenses.add_argument(
        "-eA"
        "--end_Amount",
        type=decimal.Decimal,
        help="Maximum expense amount (e.g., 100.00)",
    )

    args = parser.parse_args()
    if args.command == "add":
        ExpenseTrackerMain.addExpense(args)

    if args.command == "list":
        filters = list(vars(args).values())[1:]
        ExpenseTrackerMain.showExpenses(filters)


if __name__ == "__main__":
    main()
