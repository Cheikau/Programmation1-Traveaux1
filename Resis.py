R1 = float(input("veuillez saisir la valeur de R1 :"))
R2 = float(input("veuillez saisir la valeur de R2 :"))
R3 = float(input("veuillez saisir la valeur de R3 :"))
Rs = R1 + R2 + R3 / 3
Rp = (R1*R2*R3)/(R1*R2+R2*R3+R3*R1) 
print("la valeur de la residence en serie est :", Rs )
print("la valeur de la residence en paralelle est :", Rp)
