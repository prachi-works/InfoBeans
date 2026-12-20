# 27. Find all duplicate characters and their frequencies.
def duplicate_chr_wFreq():
    s='aabbbccdddd'
    res={}
    for ch in s:
        res[ch]=res.get(ch,0)+1
    for ch in res:
        if res[ch]>1:
            print(ch,res[ch])
duplicate_chr_wFreq()