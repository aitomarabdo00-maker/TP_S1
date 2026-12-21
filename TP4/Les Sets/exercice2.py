D = ["EQ001","EQ002", "EQ003","EQ002","EQ004","EQ001","EQ005", "EQ003"]
E= set(D)
print("1.",E)
print("2. Identifiants uniques :", sorted(E))
S=len(sorted(E))
print("3. Nombre d'identifiants uniques:",S)
print("4. Éléments dans la liste :", len(D), " dans l'ensemble :", len(E))
print("   Doublons supprimés :", len(D) - len(E))
d = []
for i in E:                  
    if D.count(i) > 1:
        d.append(i)          

print("5. Identifiants en double :", sorted(d))
for x in sorted(d):          
    print(x, "apparaît", D.count(x), "fois")


