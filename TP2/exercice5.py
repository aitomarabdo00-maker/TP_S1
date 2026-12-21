note = float(input("Entrez une note : "))

if 0 <= note <= 20:
    print("La note est valide (elle appartient à [0, 20])")
else:
    print("La note est invalide (elle n'appartient pas à [0, 20])")
