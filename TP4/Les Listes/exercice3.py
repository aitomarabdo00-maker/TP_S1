E= ["ECG", "IRM", "Scanner", "Échographe", "Moniteur multiparamétrique"]
print("1. les équipements sont:",E)
print("2.",E.insert(2, "Défibrillateur"))
print("3.",E.remove("Scanner"))
i=E.count("ECG")
if i>=1:
    print("4. oui ,ECG existe dans la liste.")
else:
    print("4. non, ECG n'existe pas dans la liste.")
l=[i for i in E if len(i) > 8]
print("5. Équipements dont le nom dépasse 8 caractères :",l)
print("6.",len(E))
E2=E.copy()
print("8.",E)
print(E2)