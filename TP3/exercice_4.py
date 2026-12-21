n = int(input("Entrer un entier positif : "))

if n <= 0:
    print("Le nombre doit être strictement positif.")
else:
    somme = 0
    for d in range(1, n):
        if n % d == 0:
            somme += d

    if somme == n:
        print(f"{n} est un nombre parfait.")
    else:
        print(f"{n} n'est pas un nombre parfait.")
