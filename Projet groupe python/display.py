import data

def search_installation(installation_id):
    if len(data.installations) == 0:
        print("La liste des installations est vide")
        return
    for inst in data.installations:
        if inst["installation_id"] == installation_id:
            print("ID :", inst["installation_id"])
            print("Site :", inst["site"])
            print("Technologie :", inst["technology"])
            print("Puissance :", inst["capacity_kw"], "kW")
            print("Production :", inst["annual_energy"], "kWh")
            print("Statut :", inst["status"])
            return
    print("L'installation n'existe pas")


def display_highest_capacity():
    if len(data.installations) == 0:
        print("La liste des installations est vide")
        return
    M = data.installations[0]
    for inst in data.installations:
        if inst["capacity_kw"] > M["capacity_kw"]:
            M = inst
    print("L'installation ayant la puissance maximale")
    print("ID :", M["installation_id"])
    print("Site :", M["site"])
    print("Technologie :", M["technology"])
    print("Puissance :", M["capacity_kw"], "kW")
    print("Production :", M["annual_energy"], "kWh")
    print("Statut :", M["status"])


def display_installations():
    if len(data.installations) == 0:
        print("La liste des installations est vide")
        return
    for inst in data.installations:
        print("ID :", inst["installation_id"])
        print("Site :", inst["site"])
        print("Technologie :", inst["technology"])
        print("Puissance :", inst["capacity_kw"], "kW")
        print("Production :", inst["annual_energy"], "kWh")
        print("Statut :", inst["status"])
        print("_" * 30)


def display_top_technology():
    if len(data.installations) == 0:
        print("La liste des installations est vide")
        return
    c = {}
    for inst in data.installations:
        t = inst["technology"]
        if t in c:
            c[t] = c[t] + 1
        else:
            c[t] = 1
    maxim = max(c.values())
    for t, nb in c.items():
        if nb == maxim:
            print(t, ":", nb, "installation(s)")
#display.py : recherche, affichage et statistiques