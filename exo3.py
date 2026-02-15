ht = float(input("Entrez le prix HT d’un article ($) : "))
quantite = int(input("Entrez le nombre d’articles:"))
tvh = float(input("Entrez le taux de TVH (%) : "))

# Calcul du montant total HT
ht = ht * quantite

# Calcul du montant de la TVH
tvh = ht * (tvh / 100)

# Calcul du total TTC
ttc = ht + tvh

# Affichage clair des résultats
print("\n----- FACTURE -----")
print(f"Prix unitaire HT : {ht:.2f} $")
print(f"Quantité : {quantite}")
print(f"Taux de TVH : {tvh:.2f} %")
print(f"Montant total HT : {ht:.2f} $")
print(f"Montant de la TVH : {tvh:.2f} $")
print(f"Prix total TTC : {ttc:.2f} $")
print("-------------------")
