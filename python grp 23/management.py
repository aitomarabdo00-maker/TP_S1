from data import installations

def existe(installation_id):
    for L in range(len(installations)):
        if installations[L]["installation_id"] == installation_id:
            return L
    return -1

# enregistrer une installation avec un code unique.
def add_installation(installation):
    p = existe(installation["installation_id"])
    if p >= 0:
        print("Impossible l'installation existe déjà")
    else:
        installations.append(installation)
        print("Installation ajoutée")

# Retirer une installation du registre.
def delete_installation(installation_id):
    p = existe(installation_id)
    if p >= 0:
        installations.pop(p)
        print("Installation supprimée")
    else:
        print("L'installation n'existe pas")

# Modifier le statut en opérationnelle ou en maintenance.
def update_installation_status(installation_id, status):
    p = existe(installation_id)
    if p >= 0:
        installations[p]["status"] = status
        print("Statut de l'installation mis à jour")
    else:
        print("L'installation n'existe pas")