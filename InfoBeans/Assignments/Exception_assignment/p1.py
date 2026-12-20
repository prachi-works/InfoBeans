#Zero Division Error
try :
    a=int(input('Enter the 1st Number'))
    b=int(input('Enter the 2nd Number'))
    c=a/b
    print(c)

except ZeroDivisionError as e:
    print(e)

finally:
    print('Operation Done')

