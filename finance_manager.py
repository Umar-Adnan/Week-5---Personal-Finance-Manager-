"""Core finance management logic with persistence."""

import json
import os
from datetime import datetime

from transaction import Transaction

DEFAULT_CATEGORIES = [
    "Food",
    "Transport",
    "Shopping",
    "Salary",
    "Freelancing",
    "Bills",
    "Entertainment",
]

DEFAULT_BUDGETS = {
    "Food": 10000,
    "Transport": 5000,
    "Shopping": 8000,
    "Bills": 15000,
    "Entertainment": 5000,
}


class FinanceManager:
    """Manages transactions, balance, search, filter, and JSON persistence."""

    def __init__(self, data_file=None):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        self.data_file = data_file or os.path.join(base_dir, "finance.json")
        self.budget_file = os.path.join(base_dir, "budgets.json")
        self.transactions = []
        self.budgets = dict(DEFAULT_BUDGETS)
        self._next_id = 1
        self.load_data()
        self.load_budgets()

    def _assign_id(self, transaction):
        transaction.transaction_id = self._next_id
        self._next_id += 1

    def add_transaction(self, t_type, amount, category, date):
        transaction = Transaction(t_type, amount, category, date)
        self._assign_id(transaction)
        self.transactions.append(transaction)
        self.save_data()
        return transaction

    def remove_transaction(self, transaction_id):
        for index, t in enumerate(self.transactions):
            if t.transaction_id == transaction_id:
                removed = self.transactions.pop(index)
                self.save_data()
                return removed
        return None

    def show_transactions(self):
        if not self.transactions:
            print("No transactions recorded yet.")
            return
        print(f"{'ID':<4} {'Type':<9} {'Amount':<10} {'Category':<14} {'Date'}")
        print("-" * 55)
        for t in self.transactions:
            print(t)

    def search_by_category(self, category):
        return [
            t
            for t in self.transactions
            if t.category.lower() == category.lower()
        ]

    def search_transaction(self, keyword):
        keyword = keyword.lower()
        return [
            t
            for t in self.transactions
            if keyword in t.category.lower()
            or keyword in t.t_type.lower()
            or keyword in t.date
        ]

    def search_by_date_range(self, start_date, end_date):
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")
        return [
            t
            for t in self.transactions
            if start <= datetime.strptime(t.date, "%Y-%m-%d") <= end
        ]

    def filter_by_type(self, t_type):
        return [t for t in self.transactions if t.t_type == t_type]

    def calculate_balance(self):
        income = sum(
            t.amount for t in self.transactions if t.t_type == "Income"
        )
        expense = sum(
            t.amount for t in self.transactions if t.t_type == "Expense"
        )
        return income, expense, income - expense

    def show_balance(self):
        income, expense, balance = self.calculate_balance()
        print(f"\nTotal Income:  {income:,.2f}")
        print(f"Total Expense: {expense:,.2f}")
        print(f"Balance:       {balance:,.2f}\n")

    def _transactions_in_month(self, year, month):
        return [
            t
            for t in self.transactions
            if self._parse_date(t.date).year == year
            and self._parse_date(t.date).month == month
        ]

    def _transactions_in_year(self, year):
        return [
            t
            for t in self.transactions
            if self._parse_date(t.date).year == year
        ]

    @staticmethod
    def _parse_date(date_str):
        return datetime.strptime(date_str, "%Y-%m-%d")

    def monthly_report(self, year, month):
        items = self._transactions_in_month(year, month)
        month_name = datetime(year, month, 1).strftime("%B %Y")
        return self._build_period_report(items, f"MONTHLY REPORT - {month_name}")

    def yearly_report(self, year):
        items = self._transactions_in_year(year)
        return self._build_period_report(items, f"YEARLY REPORT - {year}", savings_label=True)

    def _build_period_report(self, items, title, savings_label=False):
        income = sum(t.amount for t in items if t.t_type == "Income")
        expense = sum(t.amount for t in items if t.t_type == "Expense")
        balance = income - expense

        category_totals = {}
        for t in items:
            if t.t_type == "Expense":
                category_totals[t.category] = (
                    category_totals.get(t.category, 0) + t.amount
                )

        lines = [title, "=" * len(title), ""]
        for category, total in sorted(category_totals.items()):
            lines.append(f"  {category:<16} {total:,.2f}")
        if category_totals:
            lines.append("")

        lines.append(f"Income:  {income:,.2f}")
        lines.append(f"Expense: {expense:,.2f}")
        label = "Savings" if savings_label else "Balance"
        lines.append(f"{label}: {balance:,.2f}")
        return "\n".join(lines)

    def check_budget_warnings(self, year=None, month=None):
        """Warn when category spending exceeds configured budget."""
        if year and month:
            expenses = [
                t
                for t in self._transactions_in_month(year, month)
                if t.t_type == "Expense"
            ]
        else:
            expenses = [t for t in self.transactions if t.t_type == "Expense"]

        spending = {}
        for t in expenses:
            spending[t.category] = spending.get(t.category, 0) + t.amount

        warnings = []
        for category, limit in self.budgets.items():
            spent = spending.get(category, 0)
            if spent > limit:
                over = spent - limit
                warnings.append(
                    f"WARNING: {category} budget exceeded by Rs. {over:,.2f}"
                )
        return warnings

    def set_budget(self, category, limit):
        self.budgets[category] = float(limit)
        self.save_budgets()

    def get_transactions_as_dicts(self):
        return [t.to_dict() for t in self.transactions]

    def save_data(self):
        data = self.get_transactions_as_dicts()
        with open(self.data_file, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)

    def load_data(self):
        try:
            with open(self.data_file, "r", encoding="utf-8") as file:
                data = json.load(file)
        except FileNotFoundError:
            data = []
        except json.JSONDecodeError:
            print("Warning: finance.json is corrupted. Starting fresh.")
            data = []

        self.transactions = [Transaction.from_dict(item) for item in data]
        if self.transactions:
            self._next_id = max(t.transaction_id for t in self.transactions) + 1
        else:
            self._next_id = 1

    def save_budgets(self):
        with open(self.budget_file, "w", encoding="utf-8") as file:
            json.dump(self.budgets, file, indent=2)

    def load_budgets(self):
        try:
            with open(self.budget_file, "r", encoding="utf-8") as file:
                self.budgets = json.load(file)
        except FileNotFoundError:
            self.save_budgets()
