from data import books


def add_book(book):
    # Vérifier que l'ISBN n'existe pas 
    for b in books:
        if b["isbn"] == book["isbn"]:
            print("Erreur : un livre avec cet ISBN existe déjà.")
            return

    # Vérifier entier positif
    if not isinstance(book["copies"], int) or isinstance(book["copies"], bool) or book["copies"] <= 0:
        print("Erreur : le nombre d'exemplaires doit être un entier positif.")
        return

    books.append(book)
    print(f"Le livre '{book['title']}' a bien été ajouté.")


def delete_book(isbn):
    for i, b in enumerate(books):
        if b["isbn"] == isbn:
            removed = books.pop(i)
            print(f"Le livre '{removed['title']}' a bien été supprimé.")
            return

    print("Erreur : aucun livre trouvé avec cet ISBN.")


def update_copies(isbn, quantity):
    # Vérifier que quantity est un entier (et pas 0 ou un booléen)
    if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity == 0:
        print("Erreur : la quantité doit être un entier non nul.")
        return

    for b in books:
        if b["isbn"] == isbn:
            new_copies = b["copies"] + quantity
            if new_copies < 0:
                print("Erreur : le nombre d'exemplaires ne peut pas être négatif.")
                return

            b["copies"] = new_copies
            print(f"Mise à jour réussie : '{b['title']}' a maintenant {b['copies']} exemplaire(s).")
            return

    print("Erreur : aucun livre trouvé avec cet ISBN.")