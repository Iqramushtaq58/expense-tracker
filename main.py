from expense_manager import ExpenseManager


def main():
    manager = ExpenseManager()

    while True:
        print("\n=== Personal Expense Tracker ===")
        print("1. Add Expense")
        print("2. Add Income")
        print("3. View Report")
        print("4. Search Transactions")
        print("5. Export to CSV")
        print("6. Export to Excel")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            try:
                amount = float(input("Enter expense amount: "))
                category = input(
                    "Enter category (Food, Travel, Shopping, Bills, etc.): "
                )
                manager.add_expense(amount, category)
            except ValueError:
                print("❌ Invalid amount. Please enter a number.")
        elif choice == "2":
            try:
                amount = float(input("Enter income amount: "))
                manager.add_income(amount)
            except ValueError:
                print("❌ Invalid amount. Please enter a number.")
        elif choice == "3":
            manager.show_report()
        elif choice == "4":
            keyword = input("Enter category/type to search: ")
            manager.search_expenses(keyword)
        elif choice == "5":
            manager.export_to_csv()
        elif choice == "6":
            manager.export_to_excel()
        elif choice == "7":
            print("👋 Goodbye! Thanks for using Expense Tracker.")
            break
        else:
            print("❌ Invalid choice! Try again.")


if __name__ == "__main__":
    main()
