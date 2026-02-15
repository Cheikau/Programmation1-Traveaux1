X = float(input("entrez le nomrbe de(X):"))
Y = float(input("entrez le nomrbe de(Y):"))
if X == 0 or Y == 0:
    print("le produit est nul.")
elif (X > 0 and Y > 0) or (X < 0 and Y < 0):
    print("le produit est positif.")
else:
    print("le produit est negatif.")