import json
import os

class Transaction:
    def __init__(self, category, amount, type):
        self.category = category
        self.amount = amount
        self.type = type # 'Income' or 'Expense'

class FinanceManager:
    def __init__(self):
        self.data_file = "finance_data.json"
        self.transactions = []
        self.load_data()

    def add_record(self, category, amount, t_type):
        try:
            amount = float(amount)
            new_t = {"category": category, "amount": amount, "type": t_type}
            self.transactions.append(new_t)
            self.save_data()
            print(f"Successfully added {t_type}!")
        except ValueError:
            print("Error: Please enter a valid numerical amount.")

    def get_balance(self):
        total = 0
        for t in self.transactions:
            if t['type'] == 'Income':
                total += t['amount']
            else:
                total -= t['amount']
        return total

    def save_data(self):
        with open(self.data_file, "w") as f:
            json.dump(self.transactions, f)

    def load_data(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, "r") as f:
                self.transactions = json.load(f)

def main_menu():
    manager = FinanceManager()
    
    while True:
        print("\n--- Personal Finance Manager ---")
        print(f"Current Balance: ${manager.get_balance()}")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View All Transactions")
        print("4. Exit")
        
        choice = input("Select an option: ")

        if choice == '1':
            cat = input("Enter source (e.g., Salary): ")
            amt = input("Enter amount: ")
            manager.add_record(cat, amt, "Income")
        elif choice == '2':
            cat = input("Enter category (e.g., Food): ")
            amt = input("Enter amount: ")
            manager.add_record(cat, amt, "Expense")
        elif choice == '3':
            print("\nHistory:")
            for t in manager.transactions:
                print(f"[{t['type']}] {t['category']}: ${t['amount']}")
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main_menu()