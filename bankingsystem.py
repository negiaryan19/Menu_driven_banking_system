from random import randint

class Bank :
    def __init__(self) -> None:
        self.account = randint(100000,999999)
        self.full_name = input("enter name = ")
        self.phone_number = int(input("Enter phone number = "))
        self.balance = 0

    def show_info(self):
        print(f"Account number = {self.account}")
        print(f"Full name = {self.full_name}")
        print(f"Balance = {self.balance}\n")


    def show_balance(self) -> None:
        print(f"Current balance = {self.balance}")

    def transfer(self) -> None:
        pass      

    def withdraw(self) -> None:
        amount = int(input("Enter amount to withdraw = ")) 
        if amount > self.balance:
            print("insufficient balance")   
        else:
            # self.balance = self.balance - amount
            self.amount -=amount 

    def deposite(self) -> None:
        amount = int(input("enter amount to deposite = "))
        self.balance = self.balance + amount 

banks = []        

# 1<----- show_all the bank details----->
# banks = []
# x = Bank()
# banks.append(x)
# print(banks)

# y = Bank()
# banks.append(y)
# print(banks)

# banks[0].show_balance()
# banks[1].deposite()
# banks[1].show_balance()

#2 
banks = []

def check_account_exists() -> bool:
    global banks
    for obj in banks:
        if obj.account == acc_no:
            return True
        return False
    



while True: # agar while loop chl rha hai to hume break likhna hoga
    print("1.create account ")
    print("2. show all bank details")
    print("3.deposite amount")
    print("4.withdraw amount")
    print("5.Transfer amount")
    print("6.exit")
    choice = int(input("enter choice :"))
    if choice == 1:
        obj = Bank()
        banks.append(obj)
        print(banks)

    elif choice == 2:
        if len(banks) == 0:
            print("no accounts have been created yet ")
        else:
            for account in banks:
                account.show_info()


    elif choice == 3 :
        if len(banks) ==0:
            print("no account has been created yet")
        else:
            acc_no = int(input("enter account number to deposite :"))  
            for obj in banks: 
                if obj.account == acc_no:
                    obj.deposite()
                    break 
    elif choice == 4 :  
        if len(banks) == 0:
            print("no account has been created yet")
        else:
            acc_no = int(input("enter account number to withdraw :"))  
            for obj in banks: 
                if obj.account == acc_no:
                    obj.withdraw()
                    break 
    # elif choice == 5 :
    #     from_acc_no = int(input("enter your number from which you want to transfer = "))
    #     to_acc_no = int(input("enter account number to which you want to transfer = "))
    #     from_acc_obj = check_account_exists(from_acc_no)
    #     if from_acc_obj  != None and to_acc_obj != None:
    #        transfer_amount = int(input("Enter transfer amount = "))
    #        if from_acc_obj.balance < transfer_amount:
    #            print("insufficient balance")
    #         else:
    #            from_acc_obj.balance -=transfer_amount
    #            to_acc_obj.balance += transfer_amount
          
               
    #     else:
    #         print("Account does not exists")


    # elif choice == 6 :
    #     break
    # else:
    #     print("invalid choice")
        

