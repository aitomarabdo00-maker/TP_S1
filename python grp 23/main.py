from data import charger_installations, save_installations
from management import add_installation, delete_installation, update_installation_status
from display import search_installation, display_highest_capacity, display_installations, display_top_technology

def display_menu():
    print("========== MENU DES INSTALLATIONS ==========")
    print("1. Ajouter une installation")
    print("2. Supprimer une installation")
    print("3. Rechercher une installation")
    print("4. Afficher la puissance maximale")
    print("5. Afficher toutes les installations")
    print("6. Modifier le statut")
    print("7. Afficher la technologie la plus utilisée")
    print("0. Quitter")
    print("=============================================")

def main():
    charger_installations()
    while True:
        display_menu()
        c = input("Entrer votre choix : ")

        match c:
            case "1":
                code = input("Code : ")
                site = input("Site : ")
                tech = input("Technologie (solaire/eolienne) : ").lower()
                capacity = input("Puissance (kW) : ")
                energy = input("Production annuelle (kWh) : ")
                status = input("Statut (operationnelle/maintenance) : ").lower()
                try:
                    capacity = float(capacity)
                    energy = float(energy)
                except ValueError:
                    print("Erreur : nombre invalide.")
                    continue
                installation = {"installation_id": code, "site": site, "technology": tech,
                                "capacity_kw": capacity, "annual_energy": energy, "status": status}
                add_installation(installation)
            case "2":
                code = input("Code : ")
                delete_installation(code)
            case "3":
                code = input("Code de l'installation à rechercher : ")
                search_installation(code)
            case "4":
                display_highest_capacity()
            case "5":
                display_installations()
            case "6":
                code = input("Code : ")
                status = input("Nouveau statut (operationnelle/maintenance) : ").lower()
                update_installation_status(code, status)
            case "7":
                display_top_technology()
            case "0":
                save_installations()
                print("Au revoir !")
                break
            case _:
                print("Choix invalide, réessayez.")

main()