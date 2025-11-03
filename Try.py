amt=eval(input("Enter the total amount: "))
def discount(a):
    if a>1000:
        dis=a*10/100
        a-=dis
    if a>1500:
        dis=a*15/100
        a-=dis
    if a>2000:
        dis=a*20/100
        a-=dis
    if a>5000:
        dis=a*30/100
        a-=dis
    print("Amount payable:",a)
discount(amt)
    