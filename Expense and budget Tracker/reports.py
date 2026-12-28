import csv
import matplotlib.pyplot as plt

from pathlib import Path

CSV_PATH = Path(__file__).with_name("expenses.csv")
CHART_PATH = Path(__file__).with_name("monthly.png")

def export_csv(rows):
    """Write all expenses to CSV file."""
    with open(CSV_PATH, "w", newline= "", encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "DATE", "Category", "Amount", "Note"])
        for expense_id, day, category, paise, note in rows:
            writer. writerow([expense_id, day, category, paise / 100, note])
    return CSV_PATH

def monthly_chart(totals):
    """Save a bar chart of monthly spending."""
    
    months = [month for month, paise in totals]
    amounts = [paise/100 for month, paise in totals]
    
    fig, ax = plt.subplots()  # blank page and drwaing area
    ax. bar(months, amounts)  # x = months , y = rupees
    ax.set_title("Monthly Expenses")
    ax.set_xlabel("Month")
    ax.set_ylabel("Amount(₹)")
    fig.tight_layout()  # keep labels from being cut off
    fig.savefig(CHART_PATH)  # save  as an image
    plt.close(fig)           # free memory
    return CHART_PATH