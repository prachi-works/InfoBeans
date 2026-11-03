# 29. Remove a particular character from a string without using replace().
def remove_particular_chr(s):
    l=list(s)
    target=input('enter the target:')
    result=[]
    for i in range(len(l)):
        if l[i]!= target:
            result.append(l[i])
    return ''.join(result)
s=input('enter the string:')
print(remove_particular_chr(s))