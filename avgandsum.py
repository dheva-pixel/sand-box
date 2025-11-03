s1=input("Enter a string: ")
a=0
c=0
for i in s1:
    if i.isdigit():
        b=int(i)
        a+=b
        c+=1
print("The sum of digits in the string is:",a)
print("Average of numbers in string:",a/c)