n = int(input("Entrez un nombre : "))

diviseurs = []

for i in range(1, n + 1):
    if n % i == 0:
        diviseurs.append(i)

print("Les diviseurs positifs de", n, "sont :", diviseurs)
