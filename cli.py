import argparse
import decimal
import json
"""
Add and list entries.
Add filters.
Add editing and deleting.
Add summaries.
Test the storage layer with a temporary database.
"""
listExpenses = dict()

def add(expense,category,description,date=None):
    listExpenses[len(listExpenses)] = {
        "expense": expense,
        "category": category,
        "description": description,
        "date": date
        }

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

    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(help='subcommand help',dest="command")

    add = subparsers.add_parser("add", help="add a Task")
    add.add_argument("amount",type=decimal.Decimal)
    add.add_argument("category", choices=["Food","Transportation","Housing & Utilities","Entertainment & Leisure","Shopping & Personal"])
    add.add_argument("description")            
    add.add_argument("-d","--date")
    
    args = parser.parse_args()
    if args.command == "add":
        add(args)

if __name__ == "__main__":
    main()