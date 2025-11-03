N=int(input("Enter an integer to check : "))
if N==1:
    print("1 is neither prime nor composite")
if N==2:
    print("2 is a prime number")
else:    
    for i in range(3,int(N**0.5)+1,2):
        if N%i==0:
            print(f"{N} is a composite number")
            break
    else:
        print(f"{N} is a prime number")