T = int(input("veuillez saisir la duree en seconde :"))
H = T // 3600
R = T % 3600
M = R // 60
S = R % 60
print( H , "H:", M,"M:", S, "S:")