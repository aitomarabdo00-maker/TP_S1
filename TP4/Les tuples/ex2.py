R= ("ECG001", "Patient A", 78, "Normal")
R='ECG001','Patient A',78,'Normal'
print("1.",R)
print("2. identifiant :", R[0])
print("   patient     :", R[1])
print("   frequence   :", R[2])
print("   diagnostic  :", R[3])
print("3. Avant échange : identifiant =", R[0], "| patient =", R[1])
identifiant=R[0]
patient=R[1]
frequence=R[2]
diagnostic=R[3]
identifiant,diagnostic=diagnostic,identifiant
print("   Après échange : identifiant =",identifiant, "diagnostic=",diagnostic)
identifiant,diagnostic=identifiant,diagnostic
R1=("ECG001", 78, "Normal")
print("4. Nouveau tuple :",R1)
Date = ("26/11/2026",)
C = Date + R1
print("5. Tuple concaténé :", C)