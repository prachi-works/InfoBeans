# 15. Find the ASCII/Unicode value of each character using ord().
def ascii_value():
    s='hello'
    for ch in s:
        value=ord(ch)
        print(value,end=' ')
ascii_value()