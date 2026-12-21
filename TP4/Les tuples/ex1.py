P= ("P001", "Ahmed", 25, 1.75, 70.5)
print("1.",P)
print("2.",P[0])
print("3.",P[1])
print("4.",P[2])
print("5. la taille du patient est:",P[3],"le poids du patient est:",P[4])
print("6. le nombre d'éléments du tuple est", len(P))
i=P.count("Ahmed")
if i>=1:
    print("7. oui ,Ahmed existe dans la liste.")
else:
    print("7. non, Ahmed n'existe pas dans la liste.")
print("c'est impossible de changer des valeurs dans les tuples")

