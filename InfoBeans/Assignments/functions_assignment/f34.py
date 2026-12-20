
# 34. Compress a string by counting consecutive repeated characters.
# Example: "aaabbccccd" → "a3b2c4d1"

def compress(s):
    res=''
    count=1
    for i in range(1,len(s)):
        if s[i] == s[i-1]:
            count+=1
        else:
            res += s[i-1]+str(count)
            count=1
    res += s[-1]+str(count) #for last charactr
    return res
s='aaabbccccd'
print(compress(s))
