from data import *
from management import *
from display import *


def display_menu():
    print("\n=== LIBRARY MANAGEMENT MENU ===")
    print("1. Add a new book")
    print("2. Delete a book")
    print("3. Search and display a book")
    print("4. Display the book with maximum copies")
    print("5. Display all books")
    print("6. Display the author with the highest number of books")
    print("0. Exit")


def main():
    continuer = True
    while continuer:
        display_menu()
        choice = input("Enter your choice: ")

        match choice:
            case "1":
                isbn = input("ISBN: ")
                title = input("Title: ")
                author = input("Author: ")
                saisie_copies = input("Copies: ")
                try:
                    copies = int(saisie_copies)
                except ValueError:
                    print("Erreur : veuillez entrer un nombre entier.")
                    continue

                nouveau_livre = {
                    "isbn": isbn,
                    "title": title,
                    "author": author,
                    "copies": copies
                }
                add_book(nouveau_livre)
            case "2":
                isbn = input("ISBN à supprimer: ")
                delete_book(isbn)
            case "3":
                isbn = input("ISBN à rechercher: ")
                search_book(isbn)
            case "4":
                display_max_copies()
            case "5":
                display_books()
            case "6":
                display_top_author()
            case "0":
                continuer = False
                print("Fin du programme.")
            case _:
                print("Choix invalide.")
main()