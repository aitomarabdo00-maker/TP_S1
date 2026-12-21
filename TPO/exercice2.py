nb_a = int(input("Nombre de bases A : "))
nb_t = int(input("Nombre de bases T : "))
nb_g = int(input("Nombre de bases G : "))
nb_c = int(input("Nombre de bases C : "))

masse = (nb_a * 313) + (nb_t * 304) + (nb_g * 329) + (nb_c * 289)

print("Masse molaire totale :", masse, "g/mol")
