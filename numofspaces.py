string=input("Enter a string: ")
a=0
for i in string:
    if i in " ":
        a=a+1
print("Number of spaces:",a)