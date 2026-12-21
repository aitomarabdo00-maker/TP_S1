n = int(input("Entrer un entier positif : "))

if n <= 0:
    print("Le nombre doit être strictement positif.")
else:
    somme = 0
    temp = n
    while temp > 0:
        chiffre = temp % 10
        fact = 1
        for k in range(2, chiffre + 1):
            fact *= k

        somme += fact
        temp //= 10

    if somme == n:
        print(f"{n} est un nombre fort.")
    else:
        print(f"{n} n'est pas un nombre fort.")
