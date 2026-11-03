# 17. Find the first non-repeating character in a string.
# Example: "aabbcddee" → c
# def non_repeating_chr():
#     s='aabbcddee'
#     res={}
#     for ch in s:
#         res[ch]=res.get(ch,0)+1
#     for ch in s:
#         if res[ch]==1:
#             print('first non-repeating character:',ch)
#             break
#     print(res)  
# non_repeating_chr()    

def non_repeat_chr(s):
    d={}
    for ch in s:
        d[ch]=d.get(ch,0)+1

    for key,value in d.items():
        if value==1:
            return key
    else:
        return None
s=input('Enter the string:')
print(f'First non-repeating character is {non_repeat_chr(s)}')