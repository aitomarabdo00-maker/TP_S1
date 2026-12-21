equipements = {"ECG001": "Fonctionnel","IRM001": "En maintenance","SCN001": 
"Fonctionnel","ECH001": "Hors service"} 
print("1.",equipements)
print("2.",equipements["IRM001"])
equipements["DEF001"]="Fonctionnel"
equipements["ECH001"]="En maintenance"
del(equipements["SCN001"])
f= {i: e for i, e in equipements.items() if e == "Fonctionnel"}
print("6. Équipements fonctionnels :", f)
print("7.le nombre total d'équipements",len(equipements))
print(" le nombre d'équipements fonctionnels. ",len(f))

