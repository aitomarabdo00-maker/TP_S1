import data


def existe(installation_id):
    for i in range(len(data.installations)):
        if data.installations[i]["installation_id"] == installation_id:
            return i
    return -1


def add_installation(installation):
    if existe(installation["installation_id"]) >= 0:
        print("Impossible, l'installation existe déjà")
    else:
        data.installations.append(installation)
        print("Installation ajoutée")


def delete_installation(installation_id):
    p = existe(installation_id)
    if p >= 0:
        data.installations.pop(p)
        print("Installation supprimée")
    else:
        print("L'installation n'existe pas")


def update_installation_status(installation_id, status):
    p = existe(installation_id)
    if p >= 0:
        data.installations[p]["status"] = status
        print("Statut de l'installation mis à jour")
    else:
        print("L'installation n'existe pas")
