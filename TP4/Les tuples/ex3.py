A1 = (72, 75, 78, 80)
A2 = (74, 76, 79, 82)
print("1. appareil_1 == appareil_2 :", A1 == A2)
print("   appareil_1 <  appareil_2 :", A1 < A2)
print("   appareil_1 >  appareil_2 :", A1 > A2)
A3=A1+A2
print("2. Toutes les mesures :", A3)
print("3. Appareil 1 :", A1)
print("   Appareil 2 :", A2)
S1=sum(A1)
S12=len(A1)
M1=S1/S12
print("4.",M1)
S2=sum(A2)
S22=len(A2)
M2=S2/S22
print(M2)
if M1<M2:
    print("L'appareil possède la moyenne la plus élevée est: M2")
else:
    print("L'appareil possède la moyenne la plus élevée est: M1")
