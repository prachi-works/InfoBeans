# 35. Expand a compressed string.
# Example: "a3b2c4" → "aaabbcccc"

def expand(s):
    res = ""

    for i in range(0, len(s), 2):
        ch = s[i]
        count = int(s[i+1])
        res += ch * count

    return res


s = "a3b2c4"
print(expand(s))

