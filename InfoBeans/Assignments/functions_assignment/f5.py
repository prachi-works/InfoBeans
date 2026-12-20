# 5. Count the number of words in a sentence.
# def word_count():
#     s='Hello I am Prachi'
#     words=s.split()
#     print(len(words))
# word_count()

#without split
def word_count():
    s='Hello I am Prachi'
    count=0
    in_word=False
    for ch in s:
        if ch!=" "and not in_word:
            count+=1
            in_word=True
        elif ch==' ':
            in_word=False
    print(count)
word_count()
