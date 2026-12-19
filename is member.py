# Check whether the customer is a member before deciding the discount rate.
# Use a nested if to select the discount and return the final payable amount.

def membership_discount(is_member, amount):
       if (is_member ):
           if(amount>=2000):
               amount-=(amount*0.20)
               return f'Your discounted bill is {amount}'
           else:
                amount-=(amount*0.1)
                return amount
       else:
           return 'non-Member'
is_member=input("Are you Member: ")
amount=int(input("Enter your Bill: "))
print(membership_discount(is_member,amount))
