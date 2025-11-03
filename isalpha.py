string=input("Enter a string: ")
a=0
b=True
for i in string:
    if i.isdigit():
        b=False
        break
if b==True:
    print("No digits")
else:
    print("Has digits")