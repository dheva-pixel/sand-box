amt=eval(input("Enter the total amount: "))
def discount(a):
    if a>1000 and a<1500:
        dis=a*10/100
        a-=dis
        return a
    elif a>1500 and a< 2000:
        dis=a*15/100
        a-=dis
        return a
    elif a>2000 and a<5000:
        dis=a*20/100
        a-=dis
        return a
    elif a>5000:
        dis=a*30/100
        a-=dis
        return a
print("Amount payable:",discount(amt))
    