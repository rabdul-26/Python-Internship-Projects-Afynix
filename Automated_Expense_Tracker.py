import csv
from datetime import datetime

FILE_NAME = "expenses.csv"


def add_expense():
    amount = input("Enter amount: ")
    category = input("Enter category: ")
    date = datetime.now().strftime("%Y-%m-%d")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([amount, category, date])

    print("Expense added!")


def view_summary():
    total = 0
    category_data = {}

    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                amount = float(row[0])
                category = row[1]

                total += amount

                if category in category_data:
                    category_data[category] += amount
                else:
                    category_data[category] = amount

        print(f"\nTotal Expense: {total}")

        print("\nCategory-wise:")
        for cat, amt in category_data.items():
            print(f"{cat}: {amt}")

    except FileNotFoundError:
        print("No data found.")


def main():
    while True:
        print("\n1. Add Expense")
        print("2. View Summary")
        print("3. Exit")

        choice = input("Choose option: ")

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_summary()
        elif choice == '3':
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()