PA=[36.8, 37.2, 37.0, 36.9]
PB=[37.1, 38.0, 37.5, 37.3]
F=PA+PB
print("1. Liste fusionnée :",F)
S1=sum(F)
S2=len(F)
M=S1/S2
print("2,",M)
MAX=max(F)
print("3.",MAX)
MIN=min(F)
print("4.",MIN)
P= [i for i in F if i > 37.5]
print("5. les mesures supérieures à 37.5",P)
N=sorted(F)
print("6.",N)
