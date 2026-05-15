# Personal Expense Tracker - Python

A terminal-based expense tracking application built with Python.  
The project allows users to record income and expenses, view all transactions, search records, and analyze spending by category.

## Overview

Personal Expense Tracker is a beginner-friendly Python project designed to manage simple personal finance records from the command line.

The application stores transactions in a CSV file, making it easy to keep and review financial data without using a database.

## Features

- Add income records
- Add expense records
- Categorize expenses
- View all transactions
- Show total income, total expenses and balance
- Show expense summary by category
- Search transactions
- Visualize expenses with a bar chart
- Compare income and expenses with a chart
- Analyze expense distribution with a pie chart
- Delete all transactions
- Save data permanently using CSV file storage

## Technologies Used

- Python
- CSV file handling
- Matplotlib
- Functions
- Lists and dictionaries
- Basic input validation

## Project Structure

```text
personal-expense-tracker-python/
│
├── main.py
├── README.md
├── data/
│   └── transactions.csv
└── screenshots/
```

## How to Run

1. Make sure Python is installed.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

```bash
python main.py
```

If that does not work, try:

```bash
python3 main.py
```

## Menu Options

```text
1. Add income
2. Add expense
3. View all transactions
4. Show financial summary
5. Show category summary
6. Search transactions
7. Show expense bar chart
8. Show income vs expense chart
9. Show expense pie chart
10. Delete all transactions
11. Exit
```

## Sample Output

```text
==============================
 Personal Expense Tracker
==============================
1. Add income
2. Add expense
3. View all transactions
4. Show financial summary
5. Show category summary
6. Search transactions
7. Show expense bar chart
8. Show income vs expense chart
9. Show expense pie chart
10. Delete all transactions
11. Exit
Choose an option:
```

## Screenshots

### Main Menu
![Main Menu](screenshots/menu.png)

### All Transactions

![All Transactions](screenshots/transactions.png)

### Financial Summary

![Financial Summary](screenshots/summary.png)

### Category Summary

![Category Summary](screenshots/category-summary.png)

### Expense Bar Chart

![Expense Bar Chart](screenshots/expense-bar-chart.png)

### Income vs Expense Chart

![Income vs Expense Chart](screenshots/income-expense-chart.png)

### Expense Pie Chart

![Expense Pie Chart](screenshots/expense-pie-chart.png)


## What I Learned

- How to build a menu-based Python application
- How to use CSV files for permanent data storage
- How to structure Python functions
- How to validate user input
- How to calculate financial summaries
- How to search and filter data
- How to visualize financial data using Matplotlib