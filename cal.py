while True:
    print("\nMenu d'opérations :")
    print("a - Addition")
    print("b - Soustraction")
    print("c - Multiplication")
    print("d - Division")
    print("e - Division euclidienne")
    print("f - Cosinus")
    print("g - Sinus")
    print("h - Tangente")
    print("i - Exponentielle")
    print("0 - Quitter")
    op = input("Choisissez une opération : ")
    
    if op == "0":
        print("Arrêt du programme.")
        break
    
    # Opérations à deux nombres
    if op in ["a", "b", "c", "d", "e"]:
        a = input("Entrez a : ")
        b = input("Entrez b : ")
        # Conversion en float
        try:
            a = float(a)
            b = float(b)
        except:
            print("Erreur : veuillez entrer des nombres valides.")
            continue
        
        if op == "a":
            print("Résultat :", a + b)
        elif op == "b":
            print("Résultat :", a - b)
        elif op == "c":
            print("Résultat :", a * b)
        elif op == "d":
            if b == 0:
                print("Erreur : division par zéro.")
            else:
                print("Résultat :", a / b)
        elif op == "e":
            if b == 0:
                print("Erreur : division par zéro.")
            else:
                print("Quotient :", int(a // b))
                print("Reste :", int(a % b))
    
    # Fonctions à un seul nombre : cos, sin, tan, exp
    elif op in ["f", "g", "h", "i"]:
        x = input("Entrez x (en radians) : ")
        try:
            x = float(x)
        except:
            print("Erreur : veuillez entrer un nombre valide.")
            continue
        
        # Exp(x) approximation (10 termes du développement)
        if op == "i":
            res = 1.0
            terme = 1.0
            for n in range(1, 20):
                terme = terme * x / n
                res = res + terme
            print("exp(", x, ") ≈ ", res)
        
        # Cos(x) et Sin(x) approximation via Taylor
        elif op in ["f", "g"]:
            res = 0.0
            terme = 1.0
            if op == "f":  # Cosinus
                res = 1.0
                signe = -1
                for n in range(2, 20, 2):
                    terme = terme * x * x / (n * (n-1))
                    res = res + signe * terme
                    signe = -signe
                print("cos(", x, ") ≈ ", res)
            else:          # Sinus
                res = x
                terme = x
                signe = -1
                for n in range(3, 20, 2):
                    terme = terme * x * x / (n * (n-1))
                    res = res + signe * terme
                    signe = -signe
                print("sin(", x, ") ≈ ", res)
        
        # Tangente : tan(x) = sin(x)/cos(x) avec protection
        elif op == "h":
            # Calcul sin(x)
            sinx = x
            terme = x
            signe = -1
            for n in range(3, 20, 2):
                terme = terme * x * x / (n * (n-1))
                sinx = sinx + signe * terme
                signe = -signe
            # Calcul cos(x)
            cosx = 1.0
            terme = 1.0
            signe = -1
            for n in range(2, 20, 2):
                terme = terme * x * x / (n * (n-1))
                cosx = cosx + signe * terme
                signe = -signe
            if cosx == 0:
                print("Erreur : tangente indéfinie pour cet angle.")
            else:
                print("tan(", x, ") ≈ ", sinx / cosx)
    else:
        print("Erreur : choix invalide.")
