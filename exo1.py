# Programme : permutation des valeurs de A, B et C

# Saisie des valeurs par l'utilisateur
A = input("Entrez la valeur de A : ")
B = input("Entrez la valeur de B : ")
C = input("Entrez la valeur de C : ")

print("\nAvant permutation :")
print("A =", A, " | B =", B, " | C =", C)

# Transfert des valeurs
A, B, C = C, A, B

print("\nAprès permutation :")
print("A =", A, " | B =", B, " | C =", C)
