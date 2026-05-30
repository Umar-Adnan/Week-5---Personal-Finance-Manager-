"""Pandas insights, CSV export, and Matplotlib charts."""

import os
from datetime import datetime

import matplotlib.pyplot as plt
import pandas as pd

from finance_manager import FinanceManager


def transactions_to_dataframe(manager: FinanceManager) -> pd.DataFrame:
    """Convert all transactions to a pandas DataFrame."""
    records = manager.get_transactions_as_dicts()
    if not records:
        return pd.DataFrame(columns=["id", "type", "amount", "category", "date"])
    return pd.DataFrame(records)


def category_spending_summary(manager: FinanceManager, year=None, month=None):
    """Print category-wise expense totals using pandas groupby."""
    df = transactions_to_dataframe(manager)
    if df.empty:
        print("No data for category summary.")
        return

    df["date"] = pd.to_datetime(df["date"])
    expenses = df[df["type"] == "Expense"]

    if year is not None:
        expenses = expenses[expenses["date"].dt.year == year]
    if month is not None:
        expenses = expenses[expenses["date"].dt.month == month]

    if expenses.empty:
        print("No expenses found for the selected period.")
        return

    summary = expenses.groupby("category")["amount"].sum().sort_values(ascending=False)
    print("\nCategory-wise Spending")
    print("-" * 30)
    for category, total in summary.items():
        print(f"  {category:<16} {total:,.2f}")
    print()


def transaction_statistics(manager: FinanceManager):
    """Display basic transaction statistics."""
    df = transactions_to_dataframe(manager)
    if df.empty:
        print("No transactions for statistics.")
        return

    print("\nTransaction Statistics")
    print("-" * 30)
    print(f"  Total transactions: {len(df)}")
    print(f"  Income count:       {(df['type'] == 'Income').sum()}")
    print(f"  Expense count:      {(df['type'] == 'Expense').sum()}")
    print(f"  Average income:     {df[df['type'] == 'Income']['amount'].mean():,.2f}")
    print(f"  Average expense:    {df[df['type'] == 'Expense']['amount'].mean():,.2f}")
    print(f"  Largest expense:    {df[df['type'] == 'Expense']['amount'].max():,.2f}")
    print()


def top_spending_categories(manager: FinanceManager, top_n=5):
    """Show top N spending categories."""
    df = transactions_to_dataframe(manager)
    expenses = df[df["type"] == "Expense"]
    if expenses.empty:
        print("No expenses recorded.")
        return

    top = (
        expenses.groupby("category")["amount"]
        .sum()
        .sort_values(ascending=False)
        .head(top_n)
    )
    print(f"\nTop {top_n} Spending Categories")
    print("-" * 30)
    for i, (category, total) in enumerate(top.items(), 1):
        print(f"  {i}. {category:<14} {total:,.2f}")
    print()


def export_to_csv(manager: FinanceManager, filename="transactions_export.csv"):
    """Export all transactions to CSV."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(base_dir, filename)
    df = transactions_to_dataframe(manager)
    if df.empty:
        print("No transactions to export.")
        return
    df.to_csv(path, index=False)
    print(f"Exported {len(df)} transactions to {path}")


def plot_monthly_spending(manager: FinanceManager, year, month):
    """Bar chart of category spending for a given month."""
    df = transactions_to_dataframe(manager)
    if df.empty:
        print("No data to plot.")
        return

    df["date"] = pd.to_datetime(df["date"])
    mask = (df["date"].dt.year == year) & (df["date"].dt.month == month)
    expenses = df[(mask) & (df["type"] == "Expense")]

    if expenses.empty:
        print("No expenses for this month to chart.")
        return

    summary = expenses.groupby("category")["amount"].sum()

    plt.figure(figsize=(10, 6))
    summary.plot(kind="bar", color="steelblue", edgecolor="black")
    month_name = datetime(year, month, 1).strftime("%B %Y")
    plt.title(f"Monthly Spending by Category - {month_name}")
    plt.xlabel("Category")
    plt.ylabel("Amount (Rs.)")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    base_dir = os.path.dirname(os.path.abspath(__file__))
    chart_path = os.path.join(
        base_dir, "screenshots", f"spending_{year}_{month:02d}.png"
    )
    os.makedirs(os.path.dirname(chart_path), exist_ok=True)
    plt.savefig(chart_path)
    plt.close()
    print(f"Chart saved to {chart_path}")


def plot_income_vs_expense(manager: FinanceManager, year):
    """Bar chart comparing total income and expense for a year."""
    year_items = manager._transactions_in_year(year)
    y_income = sum(t.amount for t in year_items if t.t_type == "Income")
    y_expense = sum(t.amount for t in year_items if t.t_type == "Expense")

    plt.figure(figsize=(8, 5))
    plt.bar(["Income", "Expense"], [y_income, y_expense], color=["green", "coral"])
    plt.title(f"Income vs Expense - {year}")
    plt.ylabel("Amount (Rs.)")
    plt.tight_layout()

    base_dir = os.path.dirname(os.path.abspath(__file__))
    chart_path = os.path.join(base_dir, "screenshots", f"income_expense_{year}.png")
    os.makedirs(os.path.dirname(chart_path), exist_ok=True)
    plt.savefig(chart_path)
    plt.close()
    print(f"Chart saved to {chart_path}")
