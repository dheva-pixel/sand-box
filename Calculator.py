def main():
    ch=input("Enter choice(+,-,*,/): ")#u know what happens here right?
    n1=int(input("Enter first number: "))# if not then go and study u dimwit
    n2=int(input("Enter second number: "))
    if ch=='+':
        print(n1+n2)
    elif ch=='-':
        print(n1-n2)
    elif ch=='*':
        print(n1*n2)
    elif ch=='/':
        if n2!=0:
            print(n1/n2)
        else:
            print("Error! Division by zero.")
    else:
        print("Invalid operation!")
    main()
main()