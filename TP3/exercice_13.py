N = int(input("Entrer un entier N : "))

if N < 2:
    print("Il n'y a aucun nombre premier inférieur à 2.")
else:
    print(f"Nombres premiers entre 2 et {N} :")
    for nombre in range(2, N + 1):
        premier = True
        for d in range(2, nombre):
            if nombre % d == 0:
                premier = False
                break
        if premier:
            print(nombre, end=" ")
    print()
