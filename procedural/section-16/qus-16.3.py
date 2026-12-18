# Mini ATM
import time
acc_balance = 0.0
counter = 0

def deposit(acc_balance , amount_to_deposit):
    return acc_balance + amount_to_deposit 

def withdraw(acc_balance , amount_to_withdraw):
    if amount_to_withdraw > acc_balance:
        print("Insufficient balance!")
        return acc_balance
    else:
        print(f"Amount {amount_to_withdraw} withdrawn successfully! ")
        return acc_balance - amount_to_withdraw


while(True):
    if counter != 0:
        time.sleep(2)
    print("******* MINI ATM **********")
    print("*1. For Balance Enquiry   *")
    print("*2. For Deposit           *")
    print("*3. For Withdrawal        *")
    print("*4. For Exit              *")
    print("* Choose your option      *")

    option = int(input("Choose option ==> "))

    match(option):
        case 1:        
            print("********************************************")
            print(f"Your current account balance: {acc_balance}")
            print("********************************************")
            print()

        case 2:
            amount_to_deposit = float(input("Enter the amount to deposit ==> "))
            print("********************************************")            
            acc_balance = deposit(acc_balance,amount_to_deposit)
            print(f"Amount Rs. {amount_to_deposit} deposited successfully!")
            print(f"Current balance: {acc_balance}")
            print("********************************************")
            print()
        
        case 3:
            amount_to_withdraw = float(input("Enter the amount to withdraw ==> "))
            print("********************************************")                       
            acc_balance = withdraw(acc_balance, amount_to_withdraw)
            print(f"Current balance: {acc_balance}")
            print("********************************************")
            print()

        case 4:
            print("Exiting.....")
            time.sleep(2)
            print("Thanks you")
            break
    counter += 1
        
