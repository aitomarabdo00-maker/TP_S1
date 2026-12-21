import os

FICHIER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "energy.txt")

installations = []


def charger():
    """Remplit la liste installations à partir de energy.txt."""
    installations.clear()
    if not os.path.exists(FICHIER):
        print("Fichier introuvable :", FICHIER)
        return
    with open(FICHIER, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line == "":
                continue
            d = line.split(",")
            installations.append({
                "installation_id": d[0],
                "site": d[1],
                "technology": d[2],
                "capacity_kw": float(d[3]),
                "annual_energy": float(d[4]),
                "status": d[5]
            })


def sauvegarder():
    """Écrit la liste installations dans energy.txt."""
    with open(FICHIER, "w", encoding="utf-8") as f:
        for inst in installations:
            f.write(inst["installation_id"] + "," +
                    inst["site"] + "," +
                    inst["technology"] + "," +
                    str(inst["capacity_kw"]) + "," +
                    str(inst["annual_energy"]) + "," +
                    inst["status"] + "\n")