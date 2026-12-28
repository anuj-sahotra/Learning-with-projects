# Expense and Budget Tracker

A command-line app to record expenses and check monthly budgets.

## Features
- Add, list, update and delete expenses
- Monthly budgets with over-limit warnings
- CSV export and monthly chart

## Database design
```mermaid
erDiagram
    categories ||--o{ expenses : has
    categories ||--o{ budgets : has
```

## Run
    python database.py
    python main.py
