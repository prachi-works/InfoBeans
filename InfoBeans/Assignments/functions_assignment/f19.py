# 19. Count the frequency of every character using a dictionary.
# Example: "hello" → {'h': 1, 'e': 1, 'l': 2, 'o': 1}

def count_freq(s):
    d={}
    for ch in s:
        d[ch]=d.get(ch,0)+1
    return d
s=input('Enter the string:')
print(f'frequency of every character is :{count_freq(s)}')