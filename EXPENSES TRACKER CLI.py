from openpyxl import Workbook

import os
def export_to_excel():
    try:
        wb = Workbook()
        ws = wb.active
        ws.title = "Expenses"

        with open("expenses.csv", "r") as file:
            reader = csv.reader(file)
            for row in reader:
                ws.append(row)

        wb.save(r"C:\Users\HP\Desktop\expenses.xlsx")
        print("Data exported to Desktop successfully!\n")

    except Exception as e:
        print("Error:", e)





import csv
from datetime import datetime

FILE_NAME = "expenses.csv"

def create_file():
    try:
        with open(FILE_NAME, "x", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount"])
    except FileExistsError:
        pass


                                                         # Add expense
def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category (Food, Travel, etc): ")
    amount = input("Enter amount: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount])

    print("Expense added successfully!\n")


                                                      # View all expenses
def view_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                print(row)
    except FileNotFoundError:
        print("No data found.\n")


                                                        # Monthly summary
def monthly_summary():
    month = input("Enter month (YYYY-MM): ")
    total = 0

    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row["Date"].startswith(month):
                    total += float(row["Amount"])

        print(f"Total expense for {month}: {total}\n")

    except:
        print("Error reading file\n")


                                                          # Main menu
def main():
    create_file()

    while True:
        print("==== Expense Tracker ====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Monthly Summary")
        print("4. Export to Excel")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            monthly_summary()
        elif choice == "4":
            export_to_excel()
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice\n")


if __name__ == "__main__":
    main()
