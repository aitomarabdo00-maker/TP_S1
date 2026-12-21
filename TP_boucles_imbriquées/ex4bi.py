chaine = "PYTHONIQUE".lower()
motif = "thon"
trouve = False
for i in range(len(chaine) - len(motif) + 1):
    j = 0
    while j < len(motif) and chaine[i + j] == motif[j]:
        j += 1
    if j == len(motif):
        print("Motif trouvé à l'indice", i)
        trouve = True
        break
if not trouve:
    print("Motif non trouvé")