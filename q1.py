s=input("Enter a string: ")
s=s.upper()
vowels="AEIOU"
numbers="43108"
decoded=""
count=0
for i in s:
    if i in vowels:
        for j in vowels:
            if i==j:
                ind=vowels.index(j)
                decoded+=numbers[ind]
                count+=1
                break
    else:
        decoded+=i
print("Decoded string:",decoded)