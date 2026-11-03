# 26. Find the longest word in a sentence.

def longest_word(s):
    l=s.split()
    max=0
    longest_word=None
    for i in l:
        if len(i)>max:
            max=len(i)
            longest_word=i
    return longest_word
s=input('enter the string :')
print(f'longest word is : {longest_word(s)}')


