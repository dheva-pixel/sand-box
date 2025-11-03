string=input("Enter a string: ")
a=0
b=0
for i in string:
    if i.isdigit():
        c=int(i)
        a=a+c
        b=b+1
        avg=a/b
print("The sum of digits is:",a)
print("The average of digits is:",avg)