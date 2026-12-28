# Create an Account class with 2 attributes: balance and
# account number. Create methods for debit, credit and printing
# the balance.

class Account:
    def __init__(self , Balance , Account_Number): #Constructer 
        self.balance = Balance
        self.Acc_No = Account_Number

    def Debit(self, amount): #Method
        self.balance -= amount 
        print(" RS" , amount, "/- is Debited From Your Account ending in : " , self.Acc_No)
        print(" Your Remaining Balance is : " , self.balance)

    def Credit(self, amount):
        self.balance += amount
        print(" RS" , amount, "/- is Credit to Your Account ending in : " , self.Acc_No)
        print(" Your New Balance is : " , self.balance)

    def total_balance(self):
        return self.balance

Customer1 = Account(9500 , 12345) #Object
Customer1.Debit(500) #Method Call
Customer1.Credit(50000)

        
