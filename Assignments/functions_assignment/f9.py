# 9. Find the first and last character of a string.
def firstchr_lastchr():
    s='vaishali'
    for i in range(len(s)):
        if i==0:
            print('First Character is :',s[i])
        elif i==len(s)-1:
            print('Last Character is :',s[i])
firstchr_lastchr()

#without slicing
def firstchr_lastchr():
    s='Prachi'
    first_ch=''
    last_ch=''
    for i in s:
        if first_ch=='':
            first_ch=i
        last_ch=i
    print('First character:',first_ch)
    print('Last character:',last_ch)
firstchr_lastchr()