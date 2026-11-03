# 22. Find the second most frequent character.

def second_m_freq_chr(s):
    d = {}

    # Step 1: Count each character
    for ch in s:
        d[ch] = d.get(ch, 0) + 1

    # Step 2: Find the highest frequency
    max_count = 0

    for ch in d:
        if d[ch] > max_count:
            max_count = d[ch]

    # Step 3: Find the second-highest frequency
    second_max = 0
    second_char = ''

    for ch in d:
        if d[ch] < max_count and d[ch] > second_max:
            second_max = d[ch]
            second_char = ch

    return second_char

s = input('Enter the string: ')
print('Second most frequent character:', second_m_freq_chr(s))