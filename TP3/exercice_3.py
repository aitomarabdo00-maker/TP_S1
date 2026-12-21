n = int(input("Entrer un entier : "))
n = abs(n)          # on ignore le signe

if n == 0:
    nb_chiffres = 1
else:
    nb_chiffres = 0
    while n > 0:
        n //= 10
        nb_chiffres += 1

print(f"Nombre de chiffres : {nb_chiffres}")
