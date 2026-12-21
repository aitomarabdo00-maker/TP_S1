import data
import management
import display


def display_menu():
    print("\n1. Ajouter une installation")
    print("2. Supprimer une installation")
    print("3. Rechercher une installation")
    print("4. Afficher la puissance maximale")
    print("5. Afficher toutes les installations")
    print("6. Modifier le statut")
    print("7. Afficher la technologie la plus utilisée")
    print("0. Quitter")


def saisir_statut():
    choix = input("1. Opérationnelle ou 2. En maintenance : ")
    while choix != "1" and choix != "2":
        choix = input("Choix incorrect. Tapez 1 ou 2 : ")
    if choix == "1":
        return "operational"
    return "maintenance"


def saisir_nombre(message, minimum_strict):
    while True:
        valeur = input(message).replace(",", ".")
        if valeur.replace(".", "", 1).isdecimal():
            n = float(valeur)
            if n > 0 or (n == 0 and not minimum_strict):
                return n
        print("Valeur incorrecte")


def main():
    data.charger()

    choix = ""
    while choix != "0":
        display_menu()
        choix = input("Votre choix : ")
        match choix:
            case "1":
                code = input("ID : ").strip().upper()
                if code == "":
                    print("ID obligatoire")
                elif management.existe(code) != -1:
                    print("Cette installation existe déjà")
                else:
                    site = input("Site : ").strip()
                    while site == "":
                        site = input("Site obligatoire : ").strip()
                    t = input("1. Solaire ou 2. Éolienne : ")
                    while t != "1" and t != "2":
                        t = input("Tapez 1 ou 2 : ")
                    technologie = "solar" if t == "1" else "wind"
                    puissance = saisir_nombre("Puissance en kW (> 0) : ", True)
                    production = saisir_nombre("Production en kWh (>= 0) : ", False)
                    statut = saisir_statut()
                    inst = {
                        "installation_id": code,
                        "site": site,
                        "technology": technologie,
                        "capacity_kw": puissance,
                        "annual_energy": production,
                        "status": statut
                    }
                    management.add_installation(inst)
            case "2":
                code = input("ID : ").strip().upper()
                management.delete_installation(code)
            case "3":
                code = input("ID : ").strip().upper()
                display.search_installation(code)
            case "4":
                display.display_highest_capacity()
            case "5":
                display.display_installations()
            case "6":
                code = input("ID : ").strip().upper()
                if management.existe(code) == -1:
                    print("L'installation n'existe pas")
                else:
                    management.update_installation_status(code, saisir_statut())
            case "7":
                display.display_top_technology()
            case "0":
                data.sauvegarder()
                print("Données sauvegardées")
            case _:
                print("Choix incorrect")


main()
