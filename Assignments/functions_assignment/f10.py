# 10. Replace every space with a hyphen (-).\
def replace_space():
    s='I am Brand Ambassador'
    l=list(s)
    for i in range (len(l)):
        if l[i]==" ":
            l[i]='-'
    s=''.join(l)
    print(s)
replace_space()