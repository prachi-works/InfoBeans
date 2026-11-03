# 7. Write a Java program to create a class called "Bank" with a collection of accounts and methods to add and remove accounts, and to deposit and withdraw money. Also define a class called "Account" to maintain account details of a particular customer.

class Account:
    def __init__(self, account_no, name, balance):
        self.__account_no = account_no
        self.__name = name
        self.__balance = balance

    def get_account_no(self):
        return self.__account_no

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print('Money deposited successfully')
        else:
            print('Invalid amount')

    def withdraw(self, amount):
        if amount <= 0:
            print('Invalid amount')
        elif amount <= self.__balance:
            self.__balance -= amount
            print('Money withdrawn successfully')
        else:
            print('Insufficient balance')

    def display_account(self):
        print('Account No:', self.__account_no)
        print('Name:', self.__name)
        print('Balance:', self.__balance)


class Bank:
    def __init__(self):
        self.__accounts = []

    def add_account(self, account):
        self.__accounts.append(account)
        print('Account added successfully')

    def remove_account(self, account_no):
        for account in self.__accounts:
            if account.get_account_no() == account_no:
                self.__accounts.remove(account)
                print('Account removed successfully')
                return

        print('Account not found')

    def deposit_money(self, account_no, amount):
        for account in self.__accounts:
            if account.get_account_no() == account_no:
                account.deposit(amount)
                return

        print('Account not found')

    def withdraw_money(self, account_no, amount):
        for account in self.__accounts:
            if account.get_account_no() == account_no:
                account.withdraw(amount)
                return

        print('Account not found')

    def display_accounts(self):
        if not self.__accounts:
            print('No accounts available')
            return

        for account in self.__accounts:
            account.display_account()
            print("------------------------")


# Creating Bank object
bank = Bank()

# Creating Account objects
a1 = Account(101, 'Rahul', 5000)
a2 = Account(102, 'Priya', 10000)

# Adding accounts
bank.add_account(a1)
bank.add_account(a2)

print("\n--- Deposit Money ---")
bank.deposit_money(101, 2000)

print("\n--- Withdraw Money ---")
bank.withdraw_money(102, 3000)

print("\n--- All Account Details ---")
bank.display_accounts()

print("\n--- Remove Account ---")
bank.remove_account(101)

print("\n--- Updated Account Details ---")
bank.display_accounts()
    