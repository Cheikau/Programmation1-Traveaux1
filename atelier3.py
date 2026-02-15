prenom =["aboubakar", "ali", "oussmn", "ali", "ibrahim","moussa"]
a = input("entrez le nom a chercher :")
compteur = 0 
for p in prenom :
    if p.lower() == a.lower():
        compteur +=1 
if compteur > 0:
    print("le prenom est trouvez :", a)
    print("le nobres de fois ou le prenom : ",a," est trouvez est:",compteur)
else:
    print("le prenom n'est pas trouvez:")
