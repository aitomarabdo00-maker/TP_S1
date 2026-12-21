SA = {"P001", "P002", "P003", "P004", "P005"} 
SB = {"P003", "P004", "P006", "P007"}
print("1.",SA)
print("2.",SB)
print("3. Dans les deux services :", sorted(SA.intersection(SB)))
print("4. Uniquement service A :", sorted(SA.difference(SB)))
print("5. Uniquement service B :", sorted(SB.difference(SA)))
T= SA.union(SB)
print("6. Au moins un service :", sorted(T))
print("7. Nombre de patients distincts :", len(T))