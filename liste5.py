L = [10,20,30,40,50]
L1 = []
L1.append(L[-1])
for i in range(len(L)-1) :
    L1.append(L[i])
print(L1)