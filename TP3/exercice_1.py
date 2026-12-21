N = int(input("Entrer un entier N (> 0) : "))

while N <= 0:
    print("N doit être strictement positif.")
    N = int(input("Entrer un entier N (> 0) : "))

S = 0
for i in range(1, N + 1):
    S += 1 / i

print(f"S = {S}")
