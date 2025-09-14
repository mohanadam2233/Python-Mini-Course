class Banckaccount:
    def __init__(self,owner,balance=0):
        self.__owner=owner
        self.__balance=balance

    def deposit(self,amount):
        try:
          if (amount >0):
            self.__balance += amount
            print(f"Added ${amount} to the balance") 
          else:
            print("Deposit amount must be positive")
        except Exception as e:
            print("Enter a number..!", e)   
    def withdraw(self, amount):
        if amount > self.__balance:
         print("Insufficient funds..!")
        else:
          self.__balance -= amount
          print(f"Withdrew ${amount} from the balance")


    def get_balance(self):
        return self.__balance

 
if __name__=="__main__": 
 account=Banckaccount("John",100)
 print(account.get_balance())
 account.deposit(50)
 print(account.get_balance())
 account.withdraw(30)
 print(account.get_balance())
 account.withdraw(150)
 print(account.get_balance())                
    
    
     
    