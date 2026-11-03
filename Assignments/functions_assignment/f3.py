# 3. Count the number of vowels and consonants in a string.
def no_of_vowel_consonant():
    s='Aadarsh'
    l=list(s)
    vowel='aeiouAEIOU'
    v_count=0
    con_count=0
    for i in range(len(l)):
        if l[i] in vowel:
            v_count+=1
        else:
            con_count+=1
    print(f"no of Vowels are{v_count} and no of consonat are {con_count}")
    
no_of_vowel_consonant()
