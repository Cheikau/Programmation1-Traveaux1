# Calculatrice complète sans librairie, sans fonction définie

print("=== CALCULATRICE PYTHON SANS LIBRAIRIE ===")

choix = ""
while choix != "0":
    print("\nMenu des opérations :")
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
    
    choix = input("\nEntrez votre choix : ")

    if choix == "a":
        a = float(input("Entrez le premier nombre : "))
        b = float(input("Entrez le deuxième nombre : "))
        print("Résultat =", a + b)

    elif choix == "b":
        a = float(input("Entrez le premier nombre : "))
        b = float(input("Entrez le deuxième nombre : "))
        print("Résultat =", a - b)

    elif choix == "c":
        a = float(input("Entrez le premier nombre : "))
        b = float(input("Entrez le deuxième nombre : "))
        print("Résultat =", a * b)

    elif choix == "d":
        a = float(input("Entrez le premier nombre : "))
        b = float(input("Entrez le deuxième nombre : "))
        if b == 0:
            print("Erreur : division par zéro interdite !")
        else:
            print("Résultat =", a / b)

    elif choix == "e":
        a = int(input("Entrez le premier nombre entier : "))
        b = int(input("Entrez le deuxième nombre entier : "))
        if b == 0:
            print("Erreur : division par zéro interdite !")
        else:
            print("Résultat =", a // b, "reste =", a % b)

    # --- Fonctions trigonométriques et exponentielle sans librairie ---
    elif choix == "f" or choix == "g" or choix == "h" or choix == "i":
        x = float(input("Entrez la valeur (en radians) : "))
        pi=3.14
        nbre = x * pi /180

        # calcul de cos, sin, tan, exp avec séries de Taylor
        # uniquement avec des boucles et opérations de base

        n = 20  # nombre de termes pour la précision
        res = 0
        if choix == "f":  # cos(x)
            signe = 1
            for k in range(n):
                # calcul de x^(2k) / (2k)!
                p = 1
                for i in range(2 * k):
                    p *= nbre
                fact = 1
                for i in range(1, 2 * k + 1):
                    fact *= i
                res += signe * p / fact
                signe *= -1
            print("Résultat (cos) =", res)

        elif choix == "g":  # sin(x)
            signe = 1
            for k in range(n):
                p = 1
                for i in range(2 * k + 1):
                    p *= x
                fact = 1
                for i in range(1, 2 * k + 2):
                    fact *= i
                res += signe * p / fact
                signe *= -1
            print("Résultat (sin) =", res)

        elif choix == "h":  # tan(x) = sin(x)/cos(x)
            # on calcule sin et cos séparément
            sinx = 0
            cosx = 0
            signe = 1
            for k in range(n):
                p = 1
                for i in range(2 * k + 1):
                    p *= x
                fact = 1
                for i in range(1, 2 * k + 2):
                    fact *= i
                sinx += signe * p / fact
                signe *= -1

            signe = 1
            for k in range(n):
                p = 1
                for i in range(2 * k):
                    p *= x
                fact = 1
                for i in range(1, 2 * k + 1):
                    fact *= i
                cosx += signe * p / fact
                signe *= -1

            if cosx == 0:
                print("Erreur : tangente non définie (cos = 0).")
            else:
                print("Résultat (tan) =", sinx / cosx)

        elif choix == "i":  # exp(x)
            res = 0
            for k in range(n):
                p = 1
                for i in range(k):
                    p *= x
                fact = 1
                for i in range(1, k + 1):
                    fact *= i
                res += p / fact
            print("Résultat (exp) =", res)

    elif choix == "0":
        print("Fin du programme. Merci d'avoir utilisé la calculatrice !")

    else:
        print("Erreur : choix invalide. Veuillez réessayer.")
