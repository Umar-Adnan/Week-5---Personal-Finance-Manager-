# Personal Finance Manager

A capstone-style Python application that combines fundamentals, OOP, file handling, data analysis, exception handling, and reporting.

## Features

### Core
- Add / remove income and expense transactions
- Categorize transactions (Food, Transport, Salary, etc.)
- View balance (total income, expense, net balance)
- Search by category, keyword, or date range
- Filter by Income or Expense
- Monthly and yearly reports
- Persistent storage via `finance.json`

### Advanced (Portfolio)
- **Pandas** — category-wise spending, statistics, top categories
- **CSV export** — `transactions_export.csv`
- **Matplotlib** — monthly spending bar chart, yearly income vs expense chart
- **Budget warnings** — alerts when category spending exceeds limits
- **Exception handling** — invalid amounts, dates, missing/corrupt JSON files

## Project Structure

```
Personal Finance Manager/
├── main.py              # Menu-driven CLI
├── transaction.py       # Transaction class
├── finance_manager.py   # FinanceManager class + JSON persistence
├── reports.py           # Pandas insights, CSV, charts
├── finance.json         # Saved transactions
├── budgets.json         # Category budget limits
├── requirements.txt
├── screenshots/         # Generated chart images
└── README.md
```

## Setup

```bash
cd "Personal Finance Manager"
pip install -r requirements.txt
python main.py
```

## Menu Options

| # | Action |
|---|--------|
| 1 | Add transaction |
| 2 | Remove transaction |
| 3 | View all transactions |
| 4 | Search (category / keyword / date range) |
| 5 | Filter by Income or Expense |
| 6 | Monthly report |
| 7 | Yearly report |
| 8 | Show balance |
| 9 | Insights & charts (Pandas / Matplotlib / CSV) |
| 10 | Budget settings & warnings |
| 11 | Exit |

## Example: Monthly Report (May 2026)

Sample data in `finance.json` produces:

```
MONTHLY REPORT — May 2026
==========================

  Food             5,000.00
  Shopping         3,000.00
  Transport        2,000.00

Income:  50,000.00
Expense: 10,000.00
Balance: 40,000.00
```

## Skills Demonstrated

- Python fundamentals & control flow
- Object-oriented design (`Transaction`, `FinanceManager`)
- File I/O with JSON
- List comprehensions & filtering
- Exception handling (`ValueError`, `FileNotFoundError`, `JSONDecodeError`)
- Data analysis with Pandas
- Visualization with Matplotlib
- CLI UX with validation loops

## Author

Built as a Week 5 internship capstone project for Afyniix Digital.
