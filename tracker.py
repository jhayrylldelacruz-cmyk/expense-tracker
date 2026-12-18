# Expense Tracker - Installment 7: remembers and never crashes


def print_banner():
    """Print the program banner."""
    print("=" * 48)
    print("EXPENSE TRACKER | Installment 7")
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
    print(f"Made by: {name} | Installment 7")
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


def ask_number(prompt):
    """Ask until the user types a number and return it as a float."""
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("Please enter a number, e.g. 4.50")


def load_expenses():
    """Load expenses from expenses.csv if it exists and return the list."""
    expenses = []
    try:
        file = open("expenses.csv", "r")
    except FileNotFoundError:
        print("No saved expenses yet.")
        return expenses

    for line in file:
        clean_line = line.strip()
        if clean_line == "":
            continue
        parts = clean_line.split(",")
        item = parts[0].strip().replace(",", "")
        amount = float(parts[1].strip())
        category = parts[2].strip().lower()
        expenses.append({"item": item, "amount": amount, "category": category})

    file.close()
    print(f"Loaded {len(expenses)} saved expenses.")
    return expenses


def save_expenses(expenses):
    """Overwrite expenses.csv with all current expenses."""
    file = open("expenses.csv", "w")
    for expense in expenses:
        file.write(f"{expense['item']},{expense['amount']},{expense['category']}\n")
    file.close()


def add_expense(expenses):
    """Prompt for an expense, append it to expenses, and save to CSV."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()

    expenses.append({"item": item, "amount": amount, "category": category})
    print(size_message(amount))
    save_expenses(expenses)


def show_expenses(expenses):
    """Print all stored expenses numbered starting at 1."""
    if len(expenses) == 0:
        print("No expenses yet.")
        return

    index = 1
    for expense in expenses:
        print(f"{index}. {expense['item']} ({expense['category']}):\t${expense['amount']:.2f}")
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
    print(f"Subtotal:\t${subtotal:.2f}")
    print(f"Tax ({tax_percent:.1f}%):\t${tax_amount:.2f}")
    print(f"Grand total:\t${grand_total:.2f}")

    if grand_total > budget:
        diff = grand_total - budget
        print(f"Over budget by ${diff:.2f}!")
    elif budget > 0 and grand_total > budget * 0.9:
        left = budget - grand_total
        print(f"Careful: only ${left:.2f} left.")
    else:
        left = budget - grand_total
        print(f"Within budget. ${left:.2f} left.")


def main():
    """Run the expense tracker menu loop."""
    print_banner()
    expenses = load_expenses()

    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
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