# 8. Remove all spaces from a string.
def remove_spaces():
    s='Hello!! Guys. This Your Friend'
    s=list(s)
    for i in range(len(s)):
        if s[i]==' ':
            s[i]=''
    s=''.join(s)
    print(s)
remove_spaces()