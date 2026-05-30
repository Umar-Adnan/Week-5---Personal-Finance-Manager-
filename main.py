"""Menu-driven Personal Finance Manager application."""

from datetime import datetime

from finance_manager import DEFAULT_CATEGORIES, FinanceManager
from reports import (
    category_spending_summary,
    export_to_csv,
    plot_income_vs_expense,
    plot_monthly_spending,
    top_spending_categories,
    transaction_statistics,
)


def prompt_amount():
    while True:
        try:
            return float(input("Amount: "))
        except ValueError:
            print("Invalid amount. Please enter a number.")


def prompt_date():
    while True:
        date_str = input("Date (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            return date_str
        except ValueError:
            print("Invalid date. Use format YYYY-MM-DD.")


def prompt_type():
    while True:
        t_type = input("Type (Income / Expense): ").strip().title()
        if t_type in ("Income", "Expense"):
            return t_type
        print("Type must be Income or Expense.")


def prompt_category():
    print("\nSuggested categories:", ", ".join(DEFAULT_CATEGORIES))
    return input("Category: ").strip()


def prompt_year_month():
    try:
        year = int(input("Year (e.g. 2026): "))
        month = int(input("Month (1-12): "))
        if not 1 <= month <= 12:
            raise ValueError
        return year, month
    except ValueError:
        print("Invalid year or month.")
        return None, None


def add_transaction(manager: FinanceManager):
    print("\n--- Add Transaction ---")
    t_type = prompt_type()
    amount = prompt_amount()
    category = prompt_category()
    date = prompt_date()
    txn = manager.add_transaction(t_type, amount, category, date)
    print(f"\nTransaction added with ID {txn.transaction_id}.")

    warnings = manager.check_budget_warnings()
    for w in warnings:
        if category.lower() in w.lower():
            print(w)


def remove_transaction(manager: FinanceManager):
    print("\n--- Remove Transaction ---")
    manager.show_transactions()
    try:
        txn_id = int(input("\nEnter transaction ID: "))
    except ValueError:
        print("Invalid ID.")
        return
    removed = manager.remove_transaction(txn_id)
    if removed:
        print(f"Removed: {removed}")
    else:
        print("Transaction ID not found.")


def search_transactions(manager: FinanceManager):
    print("\n--- Search ---")
    print("1. By category")
    print("2. By keyword")
    print("3. By date range")
    choice = input("Select: ").strip()

    if choice == "1":
        category = input("Category: ").strip()
        results = manager.search_by_category(category)
    elif choice == "2":
        keyword = input("Keyword: ").strip()
        results = manager.search_transaction(keyword)
    elif choice == "3":
        start = input("Start date (YYYY-MM-DD): ").strip()
        end = input("End date (YYYY-MM-DD): ").strip()
        try:
            results = manager.search_by_date_range(start, end)
        except ValueError:
            print("Invalid date range.")
            return
    else:
        print("Invalid option.")
        return

    if not results:
        print("No matching transactions.")
        return
    print(f"\n{'Type':<9} {'Amount':<10} {'Category':<14} {'Date'}")
    for t in results:
        print(f"{t.t_type:<9} {t.amount:<10.2f} {t.category:<14} {t.date}")


def filter_transactions(manager: FinanceManager):
    print("\n--- Filter ---")
    t_type = prompt_type()
    results = manager.filter_by_type(t_type)
    if not results:
        print("No transactions of that type.")
        return
    print(f"\n{'ID':<4} {'Type':<9} {'Amount':<10} {'Category':<14} {'Date'}")
    for t in results:
        print(t)


def monthly_report_menu(manager: FinanceManager):
    year, month = prompt_year_month()
    if year is None:
        return
    print("\n" + manager.monthly_report(year, month))
    warnings = manager.check_budget_warnings(year, month)
    for w in warnings:
        print(w)


def yearly_report_menu(manager: FinanceManager):
    try:
        year = int(input("Year (e.g. 2026): "))
    except ValueError:
        print("Invalid year.")
        return
    print("\n" + manager.yearly_report(year))


def insights_menu(manager: FinanceManager):
    print("\n--- Insights (Pandas) ---")
    print("1. Category spending summary (all time)")
    print("2. Category spending for month")
    print("3. Transaction statistics")
    print("4. Top spending categories")
    print("5. Export to CSV")
    print("6. Monthly spending chart")
    print("7. Income vs expense chart (year)")
    choice = input("Select: ").strip()

    if choice == "1":
        category_spending_summary(manager)
    elif choice == "2":
        year, month = prompt_year_month()
        if year:
            category_spending_summary(manager, year, month)
    elif choice == "3":
        transaction_statistics(manager)
    elif choice == "4":
        top_spending_categories(manager)
    elif choice == "5":
        export_to_csv(manager)
    elif choice == "6":
        year, month = prompt_year_month()
        if year:
            plot_monthly_spending(manager, year, month)
    elif choice == "7":
        try:
            year = int(input("Year: "))
            plot_income_vs_expense(manager, year)
        except ValueError:
            print("Invalid year.")
    else:
        print("Invalid option.")


def budget_menu(manager: FinanceManager):
    print("\n--- Budget Settings ---")
    print("Current budgets:")
    for cat, limit in sorted(manager.budgets.items()):
        print(f"  {cat}: Rs. {limit:,.2f}")
    category = input("\nCategory to update (or Enter to skip): ").strip()
    if not category:
        return
    try:
        limit = float(input(f"New budget limit for {category}: "))
        manager.set_budget(category, limit)
        print("Budget updated.")
    except ValueError:
        print("Invalid amount.")


def print_menu():
    print("\n" + "=" * 40)
    print("   PERSONAL FINANCE MANAGER")
    print("=" * 40)
    print("1.  Add Transaction")
    print("2.  Remove Transaction")
    print("3.  View Transactions")
    print("4.  Search Transaction")
    print("5.  Filter by Type")
    print("6.  Monthly Report")
    print("7.  Yearly Report")
    print("8.  Show Balance")
    print("9.  Insights & Charts (Pandas)")
    print("10. Budget Settings & Warnings")
    print("11. Exit")
    print("-" * 40)


def main():
    manager = FinanceManager()
    print("Welcome to Personal Finance Manager!")
    print("Data loads automatically from finance.json")

    while True:
        print_menu()
        choice = input("Select option: ").strip()

        if choice == "1":
            add_transaction(manager)
        elif choice == "2":
            remove_transaction(manager)
        elif choice == "3":
            print("\n--- All Transactions ---")
            manager.show_transactions()
        elif choice == "4":
            search_transactions(manager)
        elif choice == "5":
            filter_transactions(manager)
        elif choice == "6":
            monthly_report_menu(manager)
        elif choice == "7":
            yearly_report_menu(manager)
        elif choice == "8":
            manager.show_balance()
        elif choice == "9":
            insights_menu(manager)
        elif choice == "10":
            budget_menu(manager)
            warnings = manager.check_budget_warnings()
            if warnings:
                print("\nBudget warnings:")
                for w in warnings:
                    print(w)
            else:
                print("\nAll categories within budget.")
        elif choice == "11":
            print("Goodbye! Your data has been saved.")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
