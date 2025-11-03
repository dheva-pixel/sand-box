string=input("Enter a string: ")
a=0
for i in string:
    if i.isdigit():
        a=a+1
print("Number of digits:",a)