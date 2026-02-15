L = [ 1 , 8 , 9 , 7 , 6 , 3 , 4 , 10 , 2 , 5 ]
grand = 0 
petit = 0
s = 0
for i in range (0,10):
    s = s + L[i]
    if i==0:
        grand = L[0]
        petit = L[0]
    if grand < L[i]:
        grand = L[i]
    if petit > L[i]:
        petit = L[i]
moy = s/len(L)
print("le plus grand est:" , grand)
print("le plus petit est:" , petit)
print("la somme est:" , s)
print("la moy est:" , moy)