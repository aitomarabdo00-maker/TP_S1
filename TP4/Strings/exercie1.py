identifiant = "p001-2026 "
print(identifiant)
identifiant = identifiant.strip()
identifiant = identifiant.upper()
identifiant = identifiant.replace("-", "_")
print(identifiant.startswith("P001"))
print("2026" in identifiant)
print(identifiant)


