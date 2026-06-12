class BankAccount:
    
    def __init__(self,account_name):
        self.account_name = account_name
        self.balance = 0.0 # default balance

    def deposit(self,amount):
       if amount > 0:
        self.balance += amount
        print(f"{self.account_name}:Deposit of {amount}successful.")
       else:
        print("invalid deposit amount.")

    def withdraw(self,amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"{self.account_name}: withdrawl of {amount}successful.")
        else:
            print(f"{self.account_name}:insufficient funds!")

    def display_balance(self):
        print(f'{self.account_name}:current balance = {self.balance}')



# Test Case A
print("=== Test Case A ===")
account1 = BankAccount("chibuike")
account1.deposit(500)
account1.withdraw(200)
account1.display_balance()

print("\n")

# Test Case B
print("== Test Case B ==")
account2 = BankAccount("Daniel")
account2.deposit(1500)
account2.withdraw(2000) # should fail
account2.display_balance()

    
