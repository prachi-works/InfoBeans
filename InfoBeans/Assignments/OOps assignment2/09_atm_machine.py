class ATM:
    def __init__(self, account_number, pin, balance):
        self.account_number = account_number
        self.__pin = str(pin)
        self.__balance = balance
        self.__wrong_attempts = 0
        self.__is_locked = False
        self.__statement = []

    def login(self, entered_pin):
        if self.__is_locked:
            print("Account is locked")
            return False
        if str(entered_pin) == self.__pin:
            self.__wrong_attempts = 0
            print("Login successful")
            return True
        self.__wrong_attempts += 1
        print("Incorrect PIN")
        if self.__wrong_attempts >= 3:
            self.__is_locked = True
            print("Account locked after 3 incorrect attempts")
        return False

    def withdraw(self, amount):
        if self.__is_locked:
            print("Account is locked")
            return False
        if amount <= 0 or amount > self.__balance:
            print("Invalid amount or insufficient balance")
            return False
        self.__balance -= amount
        self.__statement.append("Withdraw: " + str(amount))
        return True

    def deposit(self, amount):
        if self.__is_locked:
            print("Account is locked")
            return False
        if amount <= 0:
            print("Deposit must be positive")
            return False
        self.__balance += amount
        self.__statement.append("Deposit: " + str(amount))
        return True

    def change_pin(self, old_pin, new_pin):
        if str(old_pin) != self.__pin:
            print("Old PIN is incorrect")
            return False
        if len(str(new_pin)) != 4 or not str(new_pin).isdigit():
            print("New PIN must contain exactly 4 digits")
            return False
        self.__pin = str(new_pin)
        return True

    def mini_statement(self):
        print("Account:", self.account_number)
        print("Balance:", self.__balance)
        for transaction in self.__statement:
            print(transaction)


if __name__ == "__main__":
    atm = ATM("AC101", "1234", 10000)
    if atm.login("1234"):
        atm.withdraw(1500)
        atm.deposit(500)
        atm.change_pin("1234", "5678")
        atm.mini_statement()
