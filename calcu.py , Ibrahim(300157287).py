# ==============================
# CALCULATRICE PYTHON SANS LIBRAIRIE
# ==============================

print("=== CALCULATRICE PYTHON SANS LIBRAIRIE ===")

choix = ""  # variable pour stocker le choix de l'utilisateur

while choix != "0":
    print("\nMenu des opérations :")
    print("a - Addition")
    print("b - Soustraction")
    print("c - Multiplication")
    print("d - Division")
    print("e - Division euclidienne")
    print("f - Cosinus (approximation)")
    print("g - Sinus (approximation)")
    print("h - Tangente (approximation)")
    print("i - Exponentielle (approximation)")
    print("0 - Quitter")

    choix = input("\nEntrez votre choix : ")

    # === Addition ===
    if choix == "a":
        a = float(input("Entrez le premier nombre : "))
        b = float(input("Entrez le deuxième nombre : "))
        print("Résultat =", a + b)

    # === Soustraction ===
    elif choix == "b":
        a = float(input("Entrez le premier nombre : "))
        b = float(input("Entrez le deuxième nombre : "))
        print("Résultat =", a - b)

    # === Multiplication ===
    elif choix == "c":
        a = float(input("Entrez le premier nombre : "))
        b = float(input("Entrez le deuxième nombre : "))
        print("Résultat =", a * b)

    # === Division ===
    elif choix == "d":
        a = float(input("Entrez le premier nombre : "))
        b = float(input("Entrez le deuxième nombre : "))
        if b == 0:
            print("Erreur : division par zéro interdite.")
        else:
            print("Résultat =", a / b)

    # === Division euclidienne ===
    elif choix == "e":
        a = int(input("Entrez le premier nombre (entier) : "))
        b = int(input("Entrez le deuxième nombre (entier) : "))
        if b == 0:
            print("Erreur : division par zéro interdite.")
        else:
            print("Résultat =", a // b, "reste", a % b)

    # === Cosinus (approximation avec série de Taylor) ===
    elif choix == "f":
        x = float(input("Entrez l'angle en radians : "))
        # cos(x) ≈ 1 - x²/2! + x⁴/4! - x⁶/6! + ...
        cos = 0
        signe = 1
        for i in range(0, 10):
            p = 1
            for j in range(1, 2*i + 1):
                p = p * j
            cos = cos + signe * (x ** (2 * i)) / p
            signe = -signe
        print("Résultat ≈", cos)

    # === Sinus (approximation avec série de Taylor) ===
    elif choix == "g":
        x = float(input("Entrez l'angle en radians : "))
        # sin(x) ≈ x - x³/3! + x⁵/5! - ...
        sin = 0
        signe = 1
        for i in range(0, 10):
            p = 1
            for j in range(1, 2*i + 2):
                p = p * j
            sin = sin + signe * (x ** (2*i + 1)) / p
            signe = -signe
        print("Résultat ≈", sin)

    # === Tangente ===
    elif choix == "h":
        x = float(input("Entrez l'angle en radians : "))
        # tan(x) = sin(x)/cos(x)
        sin = 0
        cos = 0
        signe = 1
        for i in range(0, 10):
            p = 1
            for j in range(1, 2*i + 2):
                p = p * j
            sin = sin + signe * (x ** (2*i + 1)) / p
            signe = -signe

        signe = 1
        for i in range(0, 10):
            p = 1
            for j in range(1, 2*i + 1):
                p = p * j
            cos = cos + signe * (x ** (2*i)) / p
            signe = -signe

        if cos == 0:
            print("Erreur : tangente indéfinie (cos(x) = 0).")
        else:
            print("Résultat ≈", sin / cos)

    # === Exponentielle (série de Taylor) ===
    elif choix == "i":
        x = float(input("Entrez le nombre : "))
        # exp(x) ≈ 1 + x + x²/2! + x³/3! + ...
        exp = 0
        for i in range(0, 20):
            p = 1
            for j in range(1, i + 1):
                p = p * j
            exp = exp + (x ** i) / p
        print("Résultat ≈", exp)

    # === Quitter ===
    elif choix == "0":
        print("Fin du programme. Merci d’avoir utilisé la calculatrice !")

    # === Choix invalide ===
    else:
        print("Erreur : choix invalide, veuillez réessayer.")
