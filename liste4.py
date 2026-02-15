L = [1,2,4,8,3,9,8,10,12,5,7,11,]
Li = []
Lp = []
for i in range(0, len(L)) :
    if L[i]%2==0 :
        Lp.append(L[i])
    else :
        Li.append(L[i])
print("liste depart:", L)
print("liste pair:", Lp)
print("liste impair:", Li)

