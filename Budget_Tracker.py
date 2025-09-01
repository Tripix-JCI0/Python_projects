import json
import os 
import uuid
from datetime import datetime
FILE_PATH = "budget.json"


def load_data():
    if not os.path.exists(FILE_PATH):
        return []
    with open(FILE_PATH,'r')as file:
        return json.load(file)
    
def save_data(data):
    with open(FILE_PATH,"w")as file:
        json.dump(data,file,indent=4)

def add_transaction(data):
    while True:
        trans_type = input("\nEnter the type(income/expense): ").lower()
        if trans_type not in("income","expense"):
            print("\nInput Incorrect!")
            continue
        
        description = input("Enter description: ")
        amount = input("Enter the amount: ")

        if not amount.replace(".","",1).isdigit():
            print("\nPlease input a numeric!")
            continue
        
        trans_id = (len(data)+1)
        
        amount= float(amount)
        transaction = {
            "id" : trans_id,
            "hasd_id": str(uuid.uuid4),
            "type" : trans_type,
            "description" : description,
            "amount" : amount,
            "date/time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        data.append(transaction)
        save_data(data)
        print("\nTransaction added successfully!")
        break

def view_transactions(data):
    if not any(money["id"]for money in data):
        print("\nTheres no Bugdet yet!")
        return
    
    print("\nTransaction History:")
    for i in data:
        print(f"ID: {i['id']},Type: {i['type']},Description: {i['description']},Amount: {i['amount']},Date/Time: {i['date/time']},")
        
    types = {
            t["type"] for t in data
        }
    print("\nUnique transaction types:", types)
    calculate_balance(data)
def update_transaction(data):
    if not data:
        print("\nTheres no Bugdet yet!")
        return
    while True:
        trans_id = input("\nEnter Transaction ID to Update: ")

        if not trans_id.isdigit():
            print("\nPlease input a numeric!")
            continue

        trans_id = int(trans_id)

        for t in data:
            if t["id"] == trans_id:
                inp = input("\nLeave blank to keep current value: ")
                if inp =="":
                    return
                new_type = input(f"Type ({t['type']}): ").lower() or t["type"]
                if new_type not in ("income","expense"):
                    print("\nChoose Income or Expense")
                    return
                new_desc = input(f"Description ({t['description']}): ") or t["description"]
                new_amount = input(f"Amount ({t['amount']}): ") or t["amount"]
                
                if not new_amount.replace(".","",1).isdigit():
                    print("\nPlease input a numeric!")
                    return
                
                try:
                    new_amount = float(new_amount)
                except ValueError:
                    print("\nPlease input a numeric!")
                    continue
                t["type"] = new_type
                t["decription"] = new_desc
                t['amount'] = new_amount
                
                save_data(data)
                print("Transaction updated successfully!")
                return
        print("Transaction ID not found.")

def delete_transaction(data):
    while True:

        if not data:
            print("\nTheres no budget yet!")
            return
        
        trans_id = input("\nEnter Transaction ID to delete: ")

        if not trans_id.isdigit():
            print("\nEnter a numeric")
            continue
        trans_id = int(trans_id)
        for t in data:
            if t["id"] == trans_id:
                data.remove(t)
                save_data(data)
                print("Transaction deleted successfully!")
                return
        print("Transaction ID not found.")

def calculate_balance(data):
    income = sum(t["amount"] for t in data if t["type"] == "income")
    expense = sum(t["amount"] for t in data if t["type"] == "expense")
    balance = income - expense

    print(f"\nCurrent Balance: {balance}")
    if balance < 0:
        print("Warning: deficit!")
def main():
    data = load_data()
    while True:
        print("""\nSimple Budget Tracker
        1. Add Transaction
        2. View Transactions
        3. Update Transaction
        4. Delete Transaction
        5. Exit""")

        choice = input("\nEnter your choice: ")

        if not choice.isdigit():
            print("\nPlease put numeric!")
            continue

        choice = int(choice)

        if choice == 1:
            add_transaction(data)
        elif choice == 2:
            view_transactions(data)
        elif choice == 3:
            update_transaction(data)
        elif choice == 4:
            delete_transaction(data)
        elif choice == 5:
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()