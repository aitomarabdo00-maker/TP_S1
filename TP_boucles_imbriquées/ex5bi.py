print("1ère partie :")
n = int(input("Entrez un entier positif : "))
nb_chiffres = len(str(n))
somme = 0
for c in str(n):
    somme += int(c) ** nb_chiffres
if somme == n:
    print(n, "est un nombre d'Armstrong")
else:
    print(n, "n'est pas un nombre d'Armstrong")
print("2ème partie :")
N = int(input("Entrez N : "))
for nombre in range(1, N + 1):
    nb_chiffres = len(str(nombre))
    somme = 0
    for c in str(nombre):
        somme += int(c) ** nb_chiffres
    if somme == nombre:
        print("les nombres d'Armstrong compris entre 1 et", N, "sont :", nombre)
