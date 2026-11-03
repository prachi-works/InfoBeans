# 3. ATM Banking Simulator
# Beginner–Intermediate
# Concepts: Nested conditions, loops, functions
# Requirements
# •	Verify a PIN.
# •	Display balance, deposit, withdrawal, and exit options.
# •	Prevent withdrawals exceeding the available balance.
# •	Reject invalid amounts.
# •	Use separate functions for deposit, withdrawal, and balance enquiry.
# Bonus: Allow only three PIN attempts.

def deposit(balance):
    amount=int(input('enter your deposit amount:'))

    if amount<=0:
        print('Invalid amount:Enter a no. greater than 0')
    else:
        balance=balance+amount
        print('Amount deposit successfuly!!.....')

    return balance

def withdrawal(balance):
    amount=int(input('Enter the your withdrawal amount:'))

    if amount<=0:
        print('Invalid amount : Enter no. greater than 0')
    elif amount>balance:
        print('Insufficient balance!')
    else:
        balance=balance-amount
        print('Amount deposit successfuly.....')

    return balance

def check_balance(balance):
    print('Your current balance is :',balance)

correct_pin='1234'
balance=1000
pin_verified=False

#verify pin : maximum 3 attempts
for attempts in range(3):
    pin=input('Enter your Pin :')

    if pin==correct_pin:
        pin_verified=True
        break
    else:
        print('Incorrect Pin')

        if attempts <2:
            print('Attempt remaining:',2-attempts)

#display Atm menu if pin is correct
if pin_verified:
    while True:
        print('\n-------ATM Menu--------')
        print('1. Check Balance')
        print('2. Deposit')
        print('3. Withdraw')
        print('4. Exit')

        choice=input('Enter your choice:')
        if choice=='1':
            check_balance(balance)
        elif choice=='2':
            balance=deposit(balance)
        elif choice=='3':
            balance=withdrawal(balance)
        elif choice=='4':
            print('Thank You!! for using your ATM!')
            break
        else:
            print('Invalid Choice! Please select 1,2,3 or 4.')
else:
    print('Too many incorrect attempts . Access denied.')


