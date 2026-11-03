# 7. Convert lowercase characters to uppercase without using upper().
#   s = "inDor434e"  => "INDOR434E"
def lower_to_Upper():
    s="inDor434e"
    res=''
    for i in s:
        ascii=ord(i)
        if ascii>=97 and ascii<=120:
            res += chr(ascii-32)
        else:
            res += i
    print('lower_case to upper_case are',res)
lower_to_Upper() 