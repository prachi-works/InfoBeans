# 25. Check whether a string contains only digits without using isdigit().
def check_only_digit(s):
    for element in s:
        if not (ord(element)>=48 and ord(element)<=57):
            return False
             
    return True
s=input('enter the string:')
print(f'string contain only digits is:{check_only_digit(s)}')