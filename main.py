from work import CreditAccount, BankAccount, SavingsAccount
import json
import os

SAVE_FILE = os.path.join(os.path.dirname(__file__), "accounts.json")
accounts = {}  


def create_account():
    print("\n=== Create Account ===")
    print("1. Checking Account")
    print("2. Savings Account (5% per annum)")
    print("3. Credit Account (with limit)")

    choice = input("Choose account type: ")
    name = input("What is your name? ")
    
    try:
        balance = float(input("Initial Balance: "))
    except ValueError:
        balance = 0
    
    if choice == "1":
        account = BankAccount(name, balance)
    elif choice == "2":
        account = SavingsAccount(name, balance)
    elif choice == "3":
        try:
            limit = float(input("Credit Limit: "))
        except ValueError:
            limit = 1000
        account = CreditAccount(name, balance, limit)
    else:
        print("Invalid selection!")
        return None
    
    # Add to list of accounts for this name
    if name not in accounts:
        accounts[name] = []
    accounts[name].append(account)
    
    print(f"Account created: {account.account_type()} for {name}")
    print(f"Total accounts for {name}: {len(accounts[name])}")
    return account


def select_account(name):
    """Select which account to operate"""
    acc_list = accounts[name]
    
    if len(acc_list) == 1:
        return acc_list[0]
    
    print(f"\n{name} has {len(acc_list)} accounts:")
    for i, acc in enumerate(acc_list, 1):
        print(f"{i}. {acc.account_type()} - Balance: {acc.balance}")
    
    while True:
        try:
            choice = int(input("Select account number: "))
            if 1 <= choice <= len(acc_list):
                return acc_list[choice - 1]
            print("Invalid number. Try again.")
        except ValueError:
            print("Please enter a number.")


def operate_account(account):
    """Operations menu for a specific account"""
    while True:
        print(f"\n=== Transactions for {account.name} ===")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Transfer")
        print("5. Back")
        
        if isinstance(account, SavingsAccount):
            print("6. Apply Interest")
        
        choice = input("Choice: ")
        
        if choice == "1":
            try:
                amount = float(input("Amount: "))
                print(account.deposit(amount))
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == "2":
            try:
                amount = float(input("Amount: "))
                print(account.withdraw(amount))
            except ValueError as e:
                print(f"Error: {e}")
                
        elif choice == "3":
            print(f"Balance: {account.balance}")

        elif choice == "4":
            try:
                recipient_name = input("Recipient account name: ")
                if recipient_name not in accounts:
                    print("Recipient not found!")
                    continue
                recipient = select_account(recipient_name)
                amount = float(input("Amount: "))
                print(account.transfer(recipient, amount))
            except ValueError as e:
                print(f"Error: {e}")
            
        elif choice == "5":
            break
            
        elif choice == "6" and isinstance(account, SavingsAccount):
            print(account.apply_interest())


def save_accounts():
    """Save all accounts to file"""
    data = {}
    for name, acc_list in accounts.items():
        data[name] = [acc.to_dict() for acc in acc_list]
    
    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Saved {sum(len(v) for v in accounts.values())} accounts")


def load_accounts():
    """Load accounts from file"""
    global accounts
    
    if not os.path.exists(SAVE_FILE):
        print("Save file not found")
        return
    
    with open(SAVE_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    accounts.clear()
    for name, acc_list in data.items():
        accounts[name] = []
        for acc_data in acc_list:
            if acc_data["type"] == "Savings":
                account = SavingsAccount.from_dict(acc_data)
            elif acc_data["type"] == "Credit":
                account = CreditAccount.from_dict(acc_data)
            else:
                account = BankAccount.from_dict(acc_data)
            
            accounts[name].append(account)
    
    print(f"Loaded {sum(len(v) for v in accounts.values())} accounts")


def main():
    load_accounts()
    
    while True:
        print("\n=== Bank System ===")
        print("1. Create Account")
        print("2. Account Operations")
        print("3. Show All Accounts")
        print("4. Save")
        print("5. Load")
        print("0. Exit")
        
        choice = input("Choice: ")

        if choice == "1":
            create_account()
                
        elif choice == "2":
            name = input("Owner name: ")
            if name in accounts:
                account = select_account(name)
                operate_account(account)
            else:
                print("Account not found!")
                
        elif choice == "3":
            if not accounts:
                print("No accounts!")
            else:
                for name, acc_list in accounts.items():
                    print(f"\n{name}:")
                    for i, acc in enumerate(acc_list, 1):
                        print(f"  {i}. {acc.account_type()} - Balance: {acc.balance}")
        
        elif choice == "4":
            save_accounts()
            
        elif choice == "5":
            load_accounts()
                
        elif choice == "0":
            save_accounts() 
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()