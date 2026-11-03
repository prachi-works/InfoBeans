# 24. Reverse every word without changing the word order.
# Example: "Python is easy" → "nohtyP si ysae"
def reverse_words(s):
    result=[]

    for word in s.split():
        result.append(word[::-1])
    return ' '.join(result)
s=input('enter a string:')
print(reverse_words(s))