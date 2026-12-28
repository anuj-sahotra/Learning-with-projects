import math
from datetime import date

from models import Expense
from reports import CSV_PATH, monthly_chart
from reports import export_csv
from tracker import ExpenseTracker

def ask_amount(prompt):
    value = float(input(prompt))
    if not math.isfinite(value) or round(value * 100) <= 0:
        raise ValueError("Amount should be greater than 0.")
    return value

def menu():
    tracker = ExpenseTracker()
    
    while True:
        print("""\n
              1. Add
              2. List 
              3. Update
              4. Delete
              5. Total
              6. Export
              7. Chart
              8. Set Budget
              9. Budget Status
              0. Exit
        """)
        
        choice = input("Choice : ").strip()
        
        try:
            if choice == "1":
                category = input("Category : ").strip()
                if not category:
                    raise ValueError("Enter Category!!")
                rupees = ask_amount("Amount : ₹")
                note = input("Note : ").strip()
                today = date.today().isoformat()
                tracker.add(Expense(category, rupees, today, note))
                print("Saved")
                
            elif choice == "2":
                for expense_id, day, category, paise, note in tracker.list_all():
                    print(expense_id, day, category, f"₹{paise / 100:.2f}", note)
                    
            elif choice == "3":
                expense_id = int(input("ID : "))
                ok = tracker.update_amount(expense_id, ask_amount("New amount : "))
                print("Updated." if ok else "ID not found.")

            elif choice == "4":
                ok = tracker.delete(int(input("ID : ")))
                print("Deleted." if ok else "ID not found")
                
            elif choice == "5":
                print(f"Total : ₹{tracker.total():.2f}")
                
            elif choice == "6":
                print("File : ", export_csv(tracker.list_all()))

            elif choice == "7":
                totals = tracker.monthly_totals()
                if totals:
                    print("Chart: ", monthly_chart(totals))
                else:
                    print("No expense yet")
            
            elif choice == "8":
                category = input("Category: ").strip()
                if not category:
                    raise ValueError("Category khali nahi ho sakti")
                month = date.today().isoformat()[:7]
                tracker.set_budget(category, month, ask_amount("Limit (₹): "))
                print("Budget set!")
                
            elif choice == "9":
                month = date.today().isoformat()[:7]
                rows = tracker.budget_status(month)
                if not rows:
                    print("Is mahine koi budget nahi hai.")
                for name, limit, spent in rows:
                    status = "⚠️ OVER" if spent > limit else "✅ OK"
                    print(f"{name}: ₹{spent / 100:.2f} / ₹{limit / 100:.2f} {status}")        

            elif choice == "0":
                break
            else:
                print("Inavlid Choice.")
        
        except ValueError as error:
            print("Invalid Input : ", error)
            
        except OSError as error:
            print("File error : ", error)
    tracker.close()
    
if __name__ == "__main__":
    menu()
                                                 