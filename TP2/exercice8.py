a = int(input("Entrez l'entier 1 : "))

for i in range(2, 5):
    b = int(input("Entrez l'entier " + str(i) + " : "))
    if b > a:
        a = b

print("Le plus grand entier est :", a)
