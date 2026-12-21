print("1ère partie :")
n = int(input("Entrez un entier positif : "))
somme = 0
for d in range(1, n):
    if n % d == 0:
        somme += d
if somme == n:
    print(n,"est un nombre parfait")
else:
    print(n,"n'est pas un nombre parfait")
print("2ème partie :")
N = int(input("Entrez N : "))
for nombre in range(1, N + 1):
    somme = 0
    for d in range(1, nombre):
        if nombre % d == 0:
            somme += d
    if somme == nombre:
        print("les nombres parfaits compris entre 1 et", N, "sont :", nombre)