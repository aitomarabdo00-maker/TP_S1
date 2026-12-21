H = int(input("Entrer la hauteur H (entier positif) : "))

if H <= 0:
    print("H doit être strictement positif.")
else:
    for i in range(1, H + 1):
        print("*" * i)
