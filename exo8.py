# Demander l'heure et les minutes à l'utilisateur
heure = int(input("Entrez l'heure (0-23) : "))
minute = int(input("Entrez les minutes (0-59) : "))

minute += 1

if minute == 60:
    minute = 0
    heure += 1

if heure == 24:
    heure = 0

print(f"Dans une minute, il sera {heure} heure(s) {minute}.")


