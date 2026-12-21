Patient = {"id": "P001", "nom": "Ahmed", "age": 25, "taille": 1.75,
           "poids": 70.5, "groupe_sanguin": "O+"}
print("1.",Patient)
print("2.",Patient["nom"])
print("3.",Patient["age"])
print("4.",Patient["groupe_sanguin"])
Patient["poids"]=72.0
Patient["sexe"]="M"
del Patient["taille"]
print("8. Clés :", list(Patient.keys()))
print("9. Valeurs :", list(Patient.values()))
print("10. Parcours du dictionnaire :")
for key, value in Patient.items():
    print(f"    {key} : {value}")


