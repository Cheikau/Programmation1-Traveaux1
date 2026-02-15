L = []
n = int(input("entrez n"))
for i in range (1,n+1) :
    if n%i==0 :
        L.append(i)
print("la liste de diviseur est:", L)