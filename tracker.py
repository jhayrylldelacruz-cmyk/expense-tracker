# Expense Tracker - Installment 6: every job a function


def print_banner():
    """Print the program banner."""
    print("=" * 48)
    print("EXPENSE TRACKER | Installment 6")
    print("=" * 48)


def print_menu():
    """Print the main menu options."""
    print("\n1. Add expense")
    print("2. View expenses")
    print("3. View total & budget")
    print("4. Exit")


def print_footer(name):
    """Print the program footer."""
    print("-" * 48)
    print(f"Made by: {name} | Installment 6")
    print("=" * 48)


def calculate_tax(subtotal, tax_percent):
    """Return the tax amount for a subtotal and tax rate."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return the size label for an expense amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    """Prompt for an expense and append it to expenses."""
    item = input("Item? ").strip()
    amount = float(input("Amount? ").strip())
    category = input("Category? ").strip()

    expenses.append({"item": item, "amount": amount, "category": category})
    print(size_message(amount))


def show_expenses(expenses):
    """Print all stored expenses numbered starting at 1."""
    if len(expenses) == 0:
        print("No expenses yet.")
        return

    index = 1
    for expense in expenses:
        print(f"{index}. {expense['item']} ({expense['category']}):\t${expense['amount']}")
        index += 1


def show_total(expenses, tax_percent, budget):
    """Print count, subtotal, tax, grand total, and budget verdict."""
    count = len(expenses)
    subtotal = 0.0
    for expense in expenses:
        subtotal += expense["amount"]

    tax_amount = calculate_tax(subtotal, tax_percent)
    grand_total = subtotal + tax_amount

    print(f"Expenses:\t{count}")
    print(f"Subtotal:\t${subtotal}")
    print(f"Tax ({tax_percent}%):\t${tax_amount}")
    print(f"Grand total:\t${grand_total}")

    if grand_total > budget:
        diff = grand_total - budget
        print(f"Over budget by ${diff}!")
    elif budget > 0 and grand_total > budget * 0.9:
        left = budget - grand_total
        print(f"Careful: only ${left} left.")
    else:
        left = budget - grand_total
        print(f"Within budget. ${left} left.")


def main():
    """Run the expense tracker menu loop."""
    expenses = []
    print_banner()

    name = input("What's your name? ").strip()
    tax_percent = float(input("Tax rate %? ").strip())
    budget = float(input("Your budget? ").strip())
    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print(f"Goodbye, {name}!")
            print_footer(name)
            break
        else:
            print("Please choose 1, 2, 3 or 4.")


main()