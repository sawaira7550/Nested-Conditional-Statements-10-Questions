# Check that the withdrawal amount is positive first.
# Inside that branch, compare the amount with the balance and return a status.

def atm_withdrawal_validation(balance, amount):
    if(amount>0):
        if(amount>balance):
            return "Insufficient Balance"
        else:
           return "Withdrawal Approved"
    else:
       return "Invalid Amount"
balance=eval(input("Enter the Balanace: "))
amount=eval(input("Enter the amount: "))
print(atm_withdrawal_validation(balance,amount))
