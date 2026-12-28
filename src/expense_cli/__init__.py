import csv
import os
from datetime import datetime 

filename = "expense_details.csv"
fieldnames = ["date","category","amount","note"]

def add_expense():
    while True:
        try:
            date = datetime.strptime(input("enter date(DD-MM-YYYY): "), "%d-%m-%Y").strftime("%d-%m-%Y")
            break
        except ValueError:
            print("enter correct format")
    category = input("enter category:")
    while True:
        try:
            amount = float(input("enter amount:"))
            if amount < 0:
                print("amount must be 0 or greater than 0")
                continue
            break
        except ValueError:
            print("please enter valid amount")
    note = input("enter note:")
    write_header = not os.path.exists(filename) or os.path.getsize(filename) ==0
   
    with open(filename,"a",newline='',encoding="utf-8") as file:
        writer = csv.DictWriter(file,fieldnames=fieldnames)
        if write_header:
            writer.writeheader()
        writer.writerow(
           { "date": date,
           "category":category,
           "amount":amount,
           "note":note}
        )
def view_expense():
    if not os.path.exists(filename):
        print("no expenses")
        return

    print("----YOUR EXPENSES----")
    print(f"{'DATE':<14} {'CATEGORY':<14} {'AMOUNT':>10}  {'NOTE'}")
    print("-" * 58)

    with open(filename, "r", newline="", encoding="utf-8") as file1:
        reader = csv.DictReader(file1)
        for row in reader:
            date = row["date"]
            category = row["category"]
            amount = float(row["amount"])
            note = row["note"]
            print(f"{date:<14} {category:<14} {amount:>10.2f}  {note}")


def total_expense():
    if not os.path.exists(filename) :
        print("no expenses")
        return

    with open(filename, "r", newline="", encoding="utf-8") as file1:
        reader = csv.DictReader(file1)
        total = 0.0
        for row in reader:
            amount =float(row["amount"])
            total+= amount
        if total == 0:
            print("your expense amount is 0")
        else:
            print("your total expenses are",total)

    
def main():
    print("-"*20, "EXPENSE-CLI", "-"*20)
    print("1.add expenses")
    print("2.view expenses")
    print("3.total expenses")
    print("4.quit session")
    print("-"*20, "EXPENSE-CLI", "-"*20)
    while True:
        try:
            choice = input("enter your choice=").strip()
        except ValueError:
            print("enter only given numbers")     
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expense()
        elif choice == "3":
            total_expense()


        elif choice == "4":
            break
        else:
            print("plese choose between given options")

if __name__ == "__main__":
    main()


