# 12. Check whether two strings are equal without using == for the complete strings.
def string_equal():
    s1='aazad'
    s2='aazadi'

    if len(s1) != len(s2):
        print('both are not equal')
    else:
        flag=True
        for i in range(len(s1)):
            if s1[i] != s2[i]:
                flag=False
                break
        if flag:
            print('Both are equal')
        else:
            print('Both are not')
string_equal()
    