# Bank Account
# Create a class BankAccount with fields: accountNumber, holderName, balance.
# Use setters to assign values. Add a method to display balance.
class Bank_Account:
    def __init__(self,accountNumber,holderName,balance):
        self.__accountNumber=accountNumber
        self.__holderName=holderName
        self.__balance=balance

    def set_accountNumber(self,accountNumber):
        self.__accountNumber=accountNumber

    def set_holderName(self,holderName):
        self.__holderName=holderName

    def set_balance(self,balance):
        self.__balance=balance

    def display(self):
        print(f'Customer1 "AccountNo" is {self.__accountNumber} , "HolderName" is {self.__holderName} and "Balance in its account is " RS.{self.__balance}')
c1=Bank_Account(1000912,'Akash',50000)
c2=Bank_Account(1000916,'Pradeep',50000)
c3=Bank_Account(1000918,'Payal',50000)
c1.display()
c2.display()
c3.display()