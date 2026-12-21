a = {"Python", "C", "SQL", "Git"}
b = {"Python", "Java", "SQL", "Linux"}
print("Communes :", a.intersection(b))
print("Propres A :", a.difference(b))
print("Propres B :", b.difference(a))
print("Toutes :", a.union(b))
print("A contient B ?", b.issubset(a))