# 4. Count uppercase letters, lowercase letters, digits, and special characters.
def count():
    s='aAe9@21Baall%#'
    uc=lc=dc=sc=0
    for i in s:
        ascii=ord(i)
        if ascii>=65 and ascii<=90:
            uc+=1
        elif ascii>90 and ascii<=120:
            lc+=1
        elif ascii>=48 and ascii<=57:
            dc+=1
        else:
            sc+=1

    print(f'Uppercase letters are {uc}')
    print(f'Lowercase letters are {lc}')
    print(f'digits letters are {dc}')
    print(f'special character letters are {sc}')
count()

