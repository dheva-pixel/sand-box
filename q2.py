m=input()
c=''
for i in m:
    if i in "AEIOU":
        if i=="A":
            c=c+"4"
        elif i =="E":
            c=c+"3"
        elif i=="I":
            c=c+"1"
        elif i=="O":
            c=c+'0'
        else:
            c=c+'8'
    else:
        c=c+i
print(c)