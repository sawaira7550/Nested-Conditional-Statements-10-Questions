def positive_even_or_odd(n):
    if(n>0):
     if(n%2==0):
            return 'Even'
     else:
         return 'Odd'
    else:
        return 'Not Positive'

n=int(input("Enter the NUmber: "))
print(positive_even_or_odd(n))
         
    
