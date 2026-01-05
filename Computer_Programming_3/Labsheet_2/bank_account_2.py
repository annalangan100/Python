class BankAccount:
    def __init__(self, account_holder, account_number, initial_balance):
        self._account_holder = account_holder
        self._account_number = account_number
        self._balance = initial_balance
        self._account_type = "Bank Account"

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
        else:
            print("Deposit must be a positive number.")

    def withdraw(self, amount):
        if amount > 0 and amount <= self._balance:
            self._balance -= amount
        else:
            print("Insufficient funds or invalid withdrawal amount.")

    def get_balance(self):
        return self._balance

    def get_account_type(self):
        return self._account_type

    def apply_interest(self, rate):
        interest = self._balance * rate
        self._balance += interest


class SavingsAccount(BankAccount):
    def __init__(self, account_holder, account_number, initial_balance=0):
        super().__init__(account_holder, account_number, initial_balance)
        self._account_type = "Savings Account"


class CurrentAccount(BankAccount):
    def __init__(self, account_holder, account_number, initial_balance=0):
        super().__init__(account_holder, account_number, initial_balance)
        self._account_type = "Current Account"


account = BankAccount("Joe", "Bloggs", 0)
savings_account = SavingsAccount("Peter", "Jones", 0)
current_account = CurrentAccount("Jane", "Doe", 0)

print(account.get_account_type())
print(savings_account.get_account_type())

savings_account.apply_interest(.02)
current_account.apply_interest(.01)

savings_account.deposit(100)
current_account.deposit(500)

print(savings_account.get_balance())
print(current_account.get_balance())