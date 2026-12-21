X = int(input("Entrer X (entier naturel) : "))
N = int(input("Entrer N (entier naturel) : "))

if X < 0 or N < 0:
    print("X et N doivent être des entiers naturels.")
else:
    resultat = 1
    for _ in range(N):
        resultat *= X
    print(f"{X}^{N} = {resultat}")   # cas particulier : X^0 = 1
