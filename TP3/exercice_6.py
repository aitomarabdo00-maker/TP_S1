chaine = input("Entrer une chaîne : ")

inverse = ""
for c in chaine:
    inverse = c + inverse

print(f"Chaîne inversée : {inverse}")