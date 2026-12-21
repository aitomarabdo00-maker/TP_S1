F=[72, 75, 80, 78, 85, 90, 76, 82] 
print("1.",F)
print("2.",F.append(82))
print("3.",F.sort())
print("4.",F.sort(reverse=True))
F2=[i for i in F if i==80 ]
print("5. le nombre de mesures égales à 80",F2)
i=F.count[90]
if i>=1:
    print("6. oui, la fréquence 90 existe dans la liste")
else:
    print("6. non, la fréquence 90 n'existe pas dans la liste")
F2=[t for t in F if t>80]
print("7.",F2)
S1=sum(F)
S2=len(F)
M=S1/S2
print("8.",M)