from random import randint

class Bank:

    def __init__(self):
        print("\n--- Create New Account ---")

        self.account = randint(100000, 999999)
        self.full_name = input("Enter your name: ")
        self.phone = int(input("Enter phone number: "))
        self.balance = 0

        print(f"Account created successfully! Your account number is {self.account}")

# -----  show detaiks
    def show_info(self):
        print("\n----- Account Details -----")
        print(f"Account Number : {self.account}")
        print(f"Name           : {self.full_name}")
        print(f"Balance        : {self.balance}")
        print("----------------------------")

#---- Deposit money
    def deposit(self):
        amount = float(input("Enter amount to deposit: "))

        if amount > 0:
            self.balance = self.balance + amount
            print("Deposit successful!")
        else:
            print("Invalid amount")

#------ Withdraw money
    def withdraw(self):
        amount = float(input("Enter amount to withdraw: "))

        # Nested if
        if amount > 0:
            if amount <= self.balance:
                self.balance = self.balance - amount
                print("Withdrawal successful!")
            else:
                print("Insufficient balance")
        else:
            print("Invalid amount")


banks = []


def find_account(acc_no):

    for obj in banks:   # loop
        if obj.account == acc_no:
            return obj

    return None


# menu driven system
while True:

    print("\n====== BANK MENU ======")
    print("1. Create Account")
    print("2. Show All Accounts")
    print("3. Deposit Money")
    print("4. Withdraw Money")
    print("5. Transfer Money")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    # match-case statement
    match choice:

        case 1:
            obj = Bank()
            banks.append(obj)

        # Show all accounts
        case 2:

            if len(banks) == 0:
                print("No accounts created yet")

            else:
                for account in banks:
                    account.show_info()

        # Deposit
        case 3:

            acc_no = int(input("Enter account number: "))

            obj = find_account(acc_no)

            if obj != None:
                obj.deposit()
            else:
                print("Account not found")

        # Withdraw
        case 4:

            acc_no = int(input("Enter account number: "))

            obj = find_account(acc_no)

            if obj != None:
                obj.withdraw()
            else:
                print("Account not found")

        # Transfer money
        case 5:

            from_acc = int(input("Enter sender account number: "))
            to_acc = int(input("Enter receiver account number: "))

            sender = find_account(from_acc)
            receiver = find_account(to_acc)

            if sender != None and receiver != None:

                amount = float(input("Enter transfer amount: "))

                if amount > 0:
                    if amount <= sender.balance:   # nested if
                        sender.balance -= amount
                        receiver.balance += amount
                        print("Transfer successful!")
                    else:
                        print("Insufficient balance")
                else:
                    print("Invalid amount")

            else:
                print("One or both accounts not found")

        # Exit
        case 6:
            print("Thank you for using the banking system!")
            break

        case _:
            print("Invalid choice. Try again.")