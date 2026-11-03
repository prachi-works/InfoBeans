# 28. Check whether one string is a rotation of another.
# Example: "abcd" and "cdab" → True
def check_rotations(s1,s2):
    if len(s1)!=len(s2):
        return False
    s=s1+s1

    if s2 in s:
        return True
    else:
        return False
s1=input('enter the first  string')
s2=input('entre the second string')
print(f'{check_rotations(s1,s2)}')