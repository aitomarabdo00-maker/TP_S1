import math

a = float(input("Entrez a : "))
b = float(input("Entrez b : "))
c = float(input("Entrez c : "))

if a == 0:
    if b == 0:
        if c == 0:
            print("Tout réel est solution (0 = 0)")
        else:
            print("Aucune solution (c = 0 est impossible)")
    else:
        print("Équation du premier degré, x =", -c / b)
else:
    delta = b**2 - 4 * a * c
    if delta > 0:
        x1 = (-b - math.sqrt(delta)) / (2 * a)
        x2 = (-b + math.sqrt(delta)) / (2 * a)
        print("Deux solutions réelles : x1 =", x1, "et x2 =", x2)
    elif delta == 0:
        x = -b / (2 * a)
        print("Une solution double : x =", x)
    else:
        print("Aucune solution réelle (discriminant négatif)")
