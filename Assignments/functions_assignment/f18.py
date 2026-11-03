# 18. Find the first repeating character.
# Example: "programming" → r
def first_repeat_chr(s):
    res={}
    for ch in s:
        res[ch]=res.get(ch,0)+1
        if res[ch]>1:
            return ch
    else:
        return None
s=input('enter the  string:')
print(f'First repeating character is: {first_repeat_chr(s)}')
    