import json
import os

FILE = "expenses.json"

# Load data
def load_data():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        return json.load(f)

# Save data
def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

# Add transaction
def add_transaction():
    title = input("Enter title: ")
    amount = float(input("Enter amount: "))
    type_ = input("Type (income/expense): ").lower()

    if type_ not in ("income", "expense"):
        print("Invalid type!")
        return
    
    entry = {
        "title": title,
        "amount": amount,
        "type": type_
    }

    data = load_data()
    data.append(entry)
    save_data(data)
    print("Transaction added successfully!")

# View all transactions
def view_transactions():
    data = load_data()
    if not data:
        print("No transactions found!")
        return
    
    print("\n--- All Transactions ---")
    for i, t in enumerate(data, 1):
        print(f"{i}. {t['title']} - ₹{t['amount']} ({t['type']})")

# Show balance
def show_balance():
    data = load_data()
    income = sum(t["amount"] for t in data if t["type"] == "income")
    expense = sum(t["amount"] for t in data if t["type"] == "expense")
    balance = income - expense

    print("\n--- Balance Summary ---")
    print(f"Total Income: ₹{income}")
    print(f"Total Expense: ₹{expense}")
    print(f"Balance: ₹{balance}")

# Delete a transaction
def delete_transaction():
    data = load_data()
    if not data:
        print("No transactions to delete!")
        return

    view_transactions()
    idx = int(input("Enter number to delete: ")) - 1

    if idx < 0 or idx >= len(data):
        print("Invalid number!")
        return

    removed = data.pop(idx)
    save_data(data)
    print(f"Removed: {removed['title']} - ₹{removed['amount']}")

# Main menu
def main():
    while True:
        print("\n====== Expense Tracker ======")
        print("1. Add Transaction")
        print("2. View Transactions")
        print("3. Show Balance")
        print("4. Delete Transaction")
        print("5. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_transaction()
        elif choice == "2":
            view_transactions()
        elif choice == "3":
            show_balance()
        elif choice == "4":
            delete_transaction()
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid option!")

if __name__ == "__main__":
    main()
