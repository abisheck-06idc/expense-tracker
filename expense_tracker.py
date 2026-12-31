"""Expense Tracker: a command-line app to track daily expenses.

Data is saved in expenses.json, so it stays after closing the program.
"""

import json

FILENAME = "expenses.json"


class Expense:
    def __init__(self, item, amount, category):
        self.item = item
        self.amount = amount
        self.category = category

    def show(self):
        print(f"{self.item} - {self.amount} ({self.category})")

    def to_dict(self):
        return {"item": self.item, "amount": self.amount, "category": self.category}

    @staticmethod
    def from_dict(d):
        return Expense(d["item"], d["amount"], d["category"])


def save_expenses(expenses, filename):
    with open(filename, "w") as f:
        json.dump([e.to_dict() for e in expenses], f)


def load_expenses(filename):
    try:
        with open(filename) as f:
            data = json.load(f)
            return [Expense.from_dict(d) for d in data]
    except FileNotFoundError:
        return []
    except (json.JSONDecodeError, KeyError, TypeError):
        print("File is corrupt, starting with an empty list.")
        return []


def add_expense(expenses, item, amount, category):
    expenses.append(Expense(item, amount, category))


def view_expenses(expenses):
    if len(expenses) == 0:
        print("No expenses yet.")
        return
    for i, expense in enumerate(expenses, 1):
        print(f"{i}. ", end="")
        expense.show()


def total_spent(expenses):
    total = 0
    for expense in expenses:
        total += expense.amount
    return total


def category_totals(expenses):
    totals = {}
    for expense in expenses:
        totals[expense.category] = totals.get(expense.category, 0) + expense.amount
    return totals


def delete_expense(expenses, number):
    if 1 <= number <= len(expenses):
        expenses.pop(number - 1)
        return True
    return False


def highest_expense(expenses):
    """Return the expense with the largest amount, or None if the list is empty."""
    if len(expenses) == 0:
        return None
    highest = expenses[0]
    for expense in expenses:
        if expense.amount > highest.amount:
            highest = expense
    return highest


def print_menu():
    print("\n1. Add expense")
    print("2. View all expenses")
    print("3. Total spent")
    print("4. Category-wise total")
    print("5. Delete an expense")
    print("6. Highest expense")
    print("7. Exit")


def main():
    expenses = load_expenses(FILENAME)

    while True:
        print_menu()
        choice = input("Choose: ").strip()

        if choice == "1":
            item = input("Item: ").strip()
            category = input("Category: ").strip().lower()
            if item == "" or category == "":
                print("Item and category cannot be empty.")
                continue
            try:
                amount = int(input("Amount: "))
            except ValueError:
                print("Invalid amount.")
                continue
            if amount <= 0:
                print("Amount must be greater than 0.")
                continue
            add_expense(expenses, item, amount, category)
            save_expenses(expenses, FILENAME)
            print("Added.")

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            print("Total spent:", total_spent(expenses))

        elif choice == "4":
            if len(expenses) == 0:
                print("No expenses yet.")
            else:
                for category, amount in category_totals(expenses).items():
                    print(f"{category}: {amount}")

        elif choice == "5":
            if len(expenses) == 0:
                print("No expenses yet.")
                continue
            view_expenses(expenses)
            try:
                number = int(input("Number to delete: "))
            except ValueError:
                print("Invalid number.")
                continue
            if delete_expense(expenses, number):
                save_expenses(expenses, FILENAME)
                print("Deleted.")
            else:
                print("Invalid number.")

        elif choice == "6":
            top = highest_expense(expenses)
            if top is None:
                print("No expenses yet.")
            else:
                print("Highest expense:")
                top.show()

        elif choice == "7":
            print("Bye.")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
