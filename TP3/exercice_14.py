chaine = input("Entrer une chaîne : ")

resultat = ""
for c in chaine:
    if c not in resultat:
        resultat += c

print(f"Caractères distincts : {resultat}")
