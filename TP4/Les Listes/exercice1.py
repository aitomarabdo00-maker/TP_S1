L=[36.8, 37.1, 37.5, 38.2, 37.9, 37.4]
print(L)
print(L[0])
print(L[-1])
print("la température enregistrée à la troisième heure est",L[2])
L.insert(2,37.2)
L[1]= 37.0
L.remove(38.2)
len(L)
S1=sum(L)
print(S1)
S2=len(L)
M=S1/S2
print(M)
print("la température maximale est:",max(L))
print("la température mainimale est:",min(L))

L2= [i for i in L if i > 37.5]
print("Températures > 37.5 °C :", L2)