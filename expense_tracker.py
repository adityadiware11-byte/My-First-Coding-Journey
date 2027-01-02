# Personal Expense Tracker
# Created by Aditya Diware

expenses = []

def add_expense():
    print("\n--- Add New Expense ---")

    description = input("Enter expense description: ")
    category = input("Enter category: ")

    try:
        amount = float(input("Enter amount (Rs): "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        expense = {
            "description": description,
            "category": category,
            "amount": amount
        }

        expenses.append(expense)

        print("Expense added successfully!")

    except ValueError:
        print("Please enter a valid amount.")

def view_expenses():
    print("\n--- All Expenses ---")

    if not expenses:
        print("No expenses recorded yet.")
        return

    for index, expense in enumerate(expenses, 1):
        print(f"\nExpense {index}")
        print("Description:", expense["description"])
        print("Category:", expense["category"])
        print("Amount: Rs.", expense["amount"])

def total_expenses():
    total = sum(expense["amount"] for expense in expenses)

    print("\nTotal Expenses: Rs.", round(total, 2))

def category_summary():
    print("\n--- Category Summary ---")

    if not expenses:
        print("No expenses available.")
        return

    categories = {}

    for expense in expenses:
        category = expense["category"]

        categories[category] = (
            categories.get(category, 0) + expense["amount"]
        )

    for category, amount in categories.items():
        print(category, ": Rs.", round(amount, 2))

def main():

    while True:

        print("\n==========================")
        print("    PERSONAL EXPENSE TRACKER")
        print("==========================")

        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Calculate Total")
        print("4. Category Summary")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            total_expenses()

        elif choice == "4":
            category_summary()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
