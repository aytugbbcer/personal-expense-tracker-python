import csv
import os
from datetime import datetime
import matplotlib.pyplot as plt

DATA_FILE = "data/transactions.csv"

CATEGORIES = [
    "Food",
    "Transport",
    "Rent",
    "Education",
    "Entertainment",
    "Shopping",
    "Health",
    "Other"
]


def create_data_file():
    """Create the CSV file if it does not exist."""
    os.makedirs("data", exist_ok=True)

    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["date", "type", "category", "amount", "description"])


def get_transactions():
    """Read all transactions from the CSV file."""
    transactions = []

    with open(DATA_FILE, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["amount"] = float(row["amount"])
            transactions.append(row)

    return transactions


def save_transaction(transaction_type, category, amount, description):
    """Save a new income or expense transaction."""
    today = datetime.now().strftime("%Y-%m-%d")

    with open(DATA_FILE, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([today, transaction_type, category, amount, description])


def show_categories():
    print("\nCategories:")
    for index, category in enumerate(CATEGORIES, start=1):
        print(f"{index}. {category}")


def choose_category():
    show_categories()

    while True:
        try:
            choice = int(input("Choose a category number: "))

            if 1 <= choice <= len(CATEGORIES):
                return CATEGORIES[choice - 1]

            print("Invalid category number. Please try again.")
        except ValueError:
            print("Please enter a valid number.")


def get_amount():
    while True:
        try:
            amount = float(input("Enter amount: "))

            if amount <= 0:
                print("Amount must be greater than 0.")
            else:
                return amount
        except ValueError:
            print("Please enter a valid amount.")


def add_income():
    print("\n--- Add Income ---")
    amount = get_amount()
    description = input("Enter description: ")

    save_transaction("Income", "Income", amount, description)
    print("Income added successfully.")


def add_expense():
    print("\n--- Add Expense ---")
    category = choose_category()
    amount = get_amount()
    description = input("Enter description: ")

    save_transaction("Expense", category, amount, description)
    print("Expense added successfully.")


def view_all_transactions():
    transactions = get_transactions()

    print("\n--- All Transactions ---")

    if not transactions:
        print("No transactions found.")
        return

    print(f"{'Date':<12} {'Type':<10} {'Category':<15} {'Amount':<10} Description")
    print("-" * 70)

    for transaction in transactions:
        print(
            f"{transaction['date']:<12} "
            f"{transaction['type']:<10} "
            f"{transaction['category']:<15} "
            f"{transaction['amount']:<10.2f} "
            f"{transaction['description']}"
        )


def show_summary():
    transactions = get_transactions()

    total_income = 0
    total_expense = 0

    for transaction in transactions:
        if transaction["type"] == "Income":
            total_income += transaction["amount"]
        elif transaction["type"] == "Expense":
            total_expense += transaction["amount"]

    balance = total_income - total_expense

    print("\n--- Financial Summary ---")
    print(f"Total Income : {total_income:.2f}")
    print(f"Total Expense: {total_expense:.2f}")
    print(f"Balance      : {balance:.2f}")

    if balance < 0:
        print("Warning: You spent more than your income.")
    elif balance == 0:
        print("Your income and expenses are equal.")
    else:
        print("Good job! You still have money left.")


def show_category_summary():
    transactions = get_transactions()
    category_totals = {}

    for category in CATEGORIES:
        category_totals[category] = 0

    for transaction in transactions:
        if transaction["type"] == "Expense":
            category = transaction["category"]
            category_totals[category] += transaction["amount"]

    print("\n--- Expense Summary by Category ---")

    has_expenses = False

    for category, total in category_totals.items():
        if total > 0:
            has_expenses = True
            print(f"{category:<15}: {total:.2f}")

    if not has_expenses:
        print("No expenses found.")

def show_expense_chart():
    transactions = get_transactions()
    category_totals = {}

    for category in CATEGORIES:
        category_totals[category] = 0

    for transaction in transactions:
        if transaction["type"] == "Expense":
            category = transaction["category"]
            category_totals[category] += transaction["amount"]

    categories = []
    amounts = []

    for category, total in category_totals.items():
        if total > 0:
            categories.append(category)
            amounts.append(total)

    if not categories:
        print("No expense data available for chart.")
        return

    plt.figure(figsize=(10, 6))
    plt.bar(categories, amounts)
    plt.title("Expenses by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.show()


def show_income_expense_chart():
    transactions = get_transactions()

    total_income = 0
    total_expense = 0

    for transaction in transactions:
        if transaction["type"] == "Income":
            total_income += transaction["amount"]
        elif transaction["type"] == "Expense":
            total_expense += transaction["amount"]

    labels = ["Income", "Expense"]
    values = [total_income, total_expense]

    plt.figure(figsize=(7, 5))
    plt.bar(labels, values)
    plt.title("Income vs Expense")
    plt.ylabel("Amount")
    plt.tight_layout()
    plt.show()


def show_expense_pie_chart():
    transactions = get_transactions()
    category_totals = {}

    for category in CATEGORIES:
        category_totals[category] = 0

    for transaction in transactions:
        if transaction["type"] == "Expense":
            category = transaction["category"]
            category_totals[category] += transaction["amount"]

    categories = []
    amounts = []

    for category, total in category_totals.items():
        if total > 0:
            categories.append(category)
            amounts.append(total)

    if not categories:
        print("No expense data available for pie chart.")
        return

    plt.figure(figsize=(7, 7))
    plt.pie(amounts, labels=categories, autopct="%1.1f%%", startangle=90)
    plt.title("Expense Distribution by Category")
    plt.tight_layout()
    plt.show()       


def search_transactions():
    transactions = get_transactions()

    keyword = input("\nEnter search keyword: ").lower()

    results = [
        transaction for transaction in transactions
        if keyword in transaction["description"].lower()
        or keyword in transaction["category"].lower()
        or keyword in transaction["type"].lower()
    ]

    print("\n--- Search Results ---")

    if not results:
        print("No matching transactions found.")
        return

    print(f"{'Date':<12} {'Type':<10} {'Category':<15} {'Amount':<10} Description")
    print("-" * 70)

    for transaction in results:
        print(
            f"{transaction['date']:<12} "
            f"{transaction['type']:<10} "
            f"{transaction['category']:<15} "
            f"{transaction['amount']:<10.2f} "
            f"{transaction['description']}"
        )


def delete_all_transactions():
    confirm = input("\nAre you sure you want to delete all transactions? (yes/no): ").lower()

    if confirm == "yes":
        with open(DATA_FILE, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["date", "type", "category", "amount", "description"])

        print("All transactions deleted.")
    else:
        print("Delete cancelled.")


def show_menu():
    print("\n==============================")
    print(" Personal Expense Tracker")
    print("==============================")
    print("1. Add income")
    print("2. Add expense")
    print("3. View all transactions")
    print("4. Show financial summary")
    print("5. Show category summary")
    print("6. Search transactions")
    print("7. Show expense bar chart")
    print("8. Show income vs expense chart")
    print("9. Show expense pie chart")
    print("10. Delete all transactions")
    print("11. Exit")

def main():
    create_data_file()

    while True:
        show_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            add_income()
        elif choice == "2":
            add_expense()
        elif choice == "3":
            view_all_transactions()
        elif choice == "4":
            show_summary()
        elif choice == "5":
            show_category_summary()
        elif choice == "6":
            search_transactions()
        elif choice == "7":
            show_expense_chart()
        elif choice == "8":
            show_income_expense_chart()
        elif choice == "9":
            show_expense_pie_chart()
        elif choice == "10":
            delete_all_transactions()
        elif choice == "11":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose between 1 and 11.")


if __name__ == "__main__":
    main()
