import json

FICHIER = "ma_biblio.json"
bibliotheque = list(json.load(open(FICHIER, "r")))

livre = {
        "titre": "1984",
        "auteur": "George Orwell",
        "annee": 1949,
        "genre": "Science-fiction"
    }
while True:
    print("\n*** MENU ***")
    print("1. Ajouter un livre")
    print("2. Voir les livres")
    print("3. Chercher un titre")
    print("4. Statistiques")
    print("5. Sauvegarder et Quitter")
    
    choix = input("Votre choix : ")
    
    if choix == "1":
        t = input("Titre : ")
        a = input("Auteur : ")
        an = input("Année : ")
        g = input("Genre : ")
        
        bibliotheque.append({"titre": t, "auteur": a, "annee": an, "genre": g})
        print("Livre ajouté !")
    elif choix == "2":
        for l in bibliotheque:
            print(f"- {l['titre']} ({l['annee']}) par {l['auteur']} [{l['genre']}]")

    elif choix == "3":
        mot = input("Titre à chercher : ").lower()
        for l in bibliotheque:
            if mot in l["titre"].lower():
                print(f"Trouvé : {l['titre']} - {l['auteur']}")

    
    elif choix == "4":
        print(f"Total de livres : {len(bibliotheque)}")
        genres = {}
        for l in bibliotheque:
            
            genres[l['genre']] = genres.get(l['genre'], 0) + 1
        print("Genres :", genres)

    
    elif choix == "5":
        with open(FICHIER, "w") as f:
            json.dump(bibliotheque, f, indent=4)
        print("Sauvegardé. Au revoir !")
        break
    
    else:
        print("Choix inconnu.")
