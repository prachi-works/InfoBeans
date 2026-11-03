# Python Project Practice

# 1. Smart Calculator
# Beginner
# Concepts: if-elif-else, while, functions
# Requirements
# •	Display a menu for addition, subtraction, multiplication, division, and modulus.
# •	Take two numbers from the user.
# •	Use separate functions for each operation.
# •	Handle division by zero.
# •	Repeat until the user selects Exit.
# Bonus: Add power and floor division operations.

def addition(n1,n2):
    return n1+n2

def subtraction(n1,n2):
    return n1-n2

def multiplication(n1,n2):
    return n1*n2

def division(n1,n2):
    return n1/n2

def modulus(n1,n2):
    return n1%n2


while True:
    print('\n1.Addition')
    print('2.Subtraction')
    print('3.Multiplication')
    print('4.Division')
    print('5.Modulus')
    print('6.Exit')

    choice=int(input('enter the choice:'))
    n1=int(input('enter the  firstnumber:'))
    n2=int(input('enter the second number'))
    if choice==1:
        print(addition(n1,n2))
    elif choice==2:
        print(subtraction(n1,n2))
    elif choice==3:
        print(multiplication(n1,n2))
    elif choice==4:
        if n2==0:
            print("not divisble by 0")
        else:
            print(division(n1,n2))
    elif choice==5:
        if n2==0:
            print('not divisble by 0')
        else:
            print(modulus(n1,n2))
    elif choice==6:
        print('Calculator Closed.')
        break
    
    
