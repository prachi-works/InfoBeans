# 21. Find the most frequent character in a string.
def most_frequent_chr(s):
    d={}
    for ch in s:
        d[ch]=d.get(ch,0)+1
    max=0
    mfc=None
    for key,value in d.items():
        if max<value:
            max=value
            mfc=key
    return mfc
s=input('enter the string:')
print(f'Most frequent character is :{most_frequent_chr(s)}')