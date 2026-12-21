a = int(input("Entrez A (entier strictement positif) : "))
b = int(input("Entrez B (entier strictement positif) : "))

if a <= 0 or b <= 0:
    print("Erreur : A et B doivent être strictement positifs")
elif a % b == 0:
    print(a, "est divisible par", b)
else:
    print(a, "n'est pas divisible par", b)
