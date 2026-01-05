class BankAccount:
    def __init__(self, account_number, account_holder, initial_balance, account_type):
        self._account_number = account_number
        self._account_holder = account_holder
        self._balance = initial_balance
        self._account_type = account_type

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            print(f"Deposited: €{amount}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount <= self._balance:
            self._balance -= amount
            print(f"Withdrew: €{amount}")
        else:
            print("Insufficient funds.")

    def get_balance(self):
        return self._balance

    def display_info(self):
        print(f"Account Holder: {self._account_holder}")
        print(f"Account Number: {self._account_number}")
        print(f"Account Type: {self._account_type}")
        print(f"Current Balance: €{self._balance}")


class SavingsAccount(BankAccount):
    def __init__(self, account_number, account_holder, initial_balance, interest_rate):
        super().__init__(account_number, account_holder, initial_balance, "Savings")
        self._interest_rate = interest_rate

    def add_interest(self):
        interest = self._balance * self._interest_rate
        self._balance += interest
        print(f"Interest of €{interest} added at {self._interest_rate*100:.2f}% rate.")


class CurrentAccount(BankAccount):
    def __init__(self, account_number, account_holder, initial_balance, overdraft_limit):
        super().__init__(account_number, account_holder, initial_balance, "Current")
        self._overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif self._balance - amount >= -self._overdraft_limit:
            self._balance -= amount
            print(f"Withdrew: €{amount}")
        else:
            print("Exceeded overdraft limit.")

savings = SavingsAccount("SA123", "Alice", 1000.0, 0.05)
savings.display_info()
savings.deposit(200)
savings.withdraw(100)
savings.add_interest()
print(f"Balance after interest: €{savings.get_balance():.2f}\n")

current = CurrentAccount("CA456", "Bob", 500.0, 300.0)
current.display_info()
current.withdraw(700)
current.withdraw(200)
print(f"Balance after withdrawals: €{current.get_balance():.2f}")
