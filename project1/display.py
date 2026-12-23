from data import *


def search_book(isbn):
    for b in books:
        if b.get("isbn") == isbn:
            print("ISBN :", b.get("isbn", "Non renseigné"))
            print("Title :", b.get("title", "Non renseigné"))
            print("Author :", b.get("author", "Non renseigné"))
            print("Copies :", b.get("copies", 0))
            return

    print("Livre introuvable.")


def display_max_copies():
    if len(books) == 0:
        print("La liste est vide.")
        return

    livre_max = books[0]
    for b in books:
        if b.get("copies", 0) > livre_max.get("copies", 0):
            livre_max = b

    print("Titre :", livre_max.get("title", "Non renseigné"))
    print("Auteur :", livre_max.get("author", "Non renseigné"))
    print("Exemplaires :", livre_max.get("copies", 0))


def display_books():
    if len(books) == 0:
        print("Aucun livre disponible.")
        return

    for b in books:
        print("------------------")
        print("ISBN :", b.get("isbn", "Non renseigné"))
        print("Title :", b.get("title", "Non renseigné"))
        print("Author :", b.get("author", "Non renseigné"))
        print("Number of copies :", b.get("copies", 0))
display_books()        


def display_top_author():
    if len(books) == 0:
        print("La liste est vide.")
        return

    compteur = {}
    for b in books:
        auteur = b.get("author", "Non renseigné")
        if auteur in compteur:
            compteur[auteur] = compteur[auteur] + 1
        else:
            compteur[auteur] = 1

    maximum = 0
    for auteur in compteur:
        if compteur[auteur] > maximum:
            maximum = compteur[auteur]

    print("Nombre de livres :", maximum)
    for auteur in compteur:
        if compteur[auteur] == maximum:
            print("Auteur :", auteur)