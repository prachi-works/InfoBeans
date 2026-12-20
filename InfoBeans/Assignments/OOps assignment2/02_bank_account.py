class BankAccount:
    interest_rate = 4.0

    def __init__(self, account_number, holder_name, balance):
        if not self.validate_minimum_balance(balance):
            raise ValueError("Initial balance is below minimum balance")
        self.account_number = account_number
        self.holder_name = holder_name
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            print("Insufficient balance")
            return False
        self.balance -= amount
        return True

    def display_summary(self):
        print("Account:", self.account_number)
        print("Holder:", self.holder_name)
        print("Balance:", self.balance)
        print("Interest rate:", BankAccount.interest_rate, "%")

    @staticmethod
    def validate_minimum_balance(balance):
        return balance >= 1000


if __name__ == "__main__":
    account = BankAccount("A101", "Rahul", 5000)
    account.deposit(1500)
    account.withdraw(2000)
    account.display_summary()
