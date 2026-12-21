chaine = input("Entrer une chaîne : ")
car = input("Entrer un caractère : ")

while len(car) != 1:
    print("Veuillez entrer un seul caractère.")
    car = input("Entrer un caractère : ")

compteur = 0
for c in chaine:
    if c == car:
        compteur += 1

print(f"Le caractère '{car}' apparaît {compteur} fois.")
