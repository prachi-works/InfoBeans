# 20. Remove duplicate characters while preserving their original order.
# Example: "programming" → "progamin"
def remove_duplicate(s):
    d={}
    for ch in s:
        d[ch]=d.get(ch,0)+1

    l=d.keys()
    return "".join(l)
s=input('enter the string:')
print(f' removing duplicate characters :{remove_duplicate(s)}')
