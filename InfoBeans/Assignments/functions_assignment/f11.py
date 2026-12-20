# 11. Count how many times a particular character occurs.
def character_occur():
    s='aaazadi'
    target='a'
    count=0
    for i in s:
        if i==target:
            count+=1
    print(f'particular character {target} occur at this time {count}')
character_occur()