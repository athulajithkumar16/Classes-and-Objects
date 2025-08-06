class BankAccount():
    def __init__(self, name, account_number, balance):
        self.name = name
        self.account_number = account_number
        self.balance = balance

    def deposit(self, deposit_amount):
        self.balance += deposit_amount
        print(f'{deposit_amount} credited to {self.account_number} \nNew Balance : {self.balance}')

    def withdraw(self, withdraw_amount):
        if withdraw_amount < self.balance:
            print(f'{withdraw_amount} debited from {self.account_number} \nNew Balance : {self.balance - withdraw_amount}')
        
        else:
            print('Insufficient Balance !!')

    def display(self):
        print(f'Balance : {self.balance}')

class SavingsAccount(BankAccount):
    def apply_interest(self, interest):
        interest = self.balance * (interest / 100)
        self.balance += interest
        print(f'Account Type: Savings\nBalance after interest: {self.balance}')

class CurrentAccount(BankAccount):
    def __init__(self, name, account_number, balance):
        super().__init__(name, account_number, balance)
        self.overdraft_limit = 10000

    def withdraw(self, withdraw_amount):
        if self.balance - withdraw_amount >= self.overdraft_limit:
            self.balance -= withdraw_amount
            print(f'{withdraw_amount} debited from {self.account_number} \nNew Balance: {self.balance}')
        
        else:
            print('Overdraft limit exceeded !!!')
    