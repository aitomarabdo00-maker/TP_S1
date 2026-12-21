chaine = "aaabbcdddde"
resultat = ""
i = 0
while i < len(chaine):
    caractere = chaine[i]
    compteur = 0
    while i < len(chaine) and chaine[i] == caractere:
        compteur += 1
        i += 1
    resultat += caractere + str(compteur)
print(resultat)