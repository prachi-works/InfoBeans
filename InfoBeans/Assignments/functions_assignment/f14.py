# 14. Remove all digits from a string.
def remove_digit():
    s='Prachi2004Daharwal'
    res=''
    for ch in s:
        if not ch.isdigit():
            res+=ch
    print(res)
remove_digit()