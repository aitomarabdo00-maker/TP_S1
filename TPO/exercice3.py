nb_a = int(input("Nombre de bases A : "))
nb_t = int(input("Nombre de bases T : "))
nb_g = int(input("Nombre de bases G : "))
nb_c = int(input("Nombre de bases C : "))

gc = (nb_g + nb_c) / (nb_a + nb_t + nb_g + nb_c) * 100

print("GC% =", round(gc, 2), "%")
