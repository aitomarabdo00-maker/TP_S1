chaine = input("Entrer une chaîne : ")

propre = ""
for c in chaine:
    if c != " ":
        propre += c.lower()

est_palindrome = True
for i in range(len(propre) // 2):
    if propre[i] != propre[len(propre) - 1 - i]:
        est_palindrome = False
        break

if est_palindrome:
    print(f"« {chaine} » est un palindrome.")
else:
    print(f"« {chaine} » n'est pas un palindrome.")
