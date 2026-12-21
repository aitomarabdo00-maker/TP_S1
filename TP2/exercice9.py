# Exercice 9 : Majuscule, minuscule ou autre caractère

c = input("Entrez un caractère : ")

if 'A' <= c <= 'Z':
    print("Lettre majuscule")
elif 'a' <= c <= 'z':
    print("Lettre minuscule")
else:
    print("Autre caractère")
