rapport = """Patient : Ahmed  ,  Examen : ECG  , Frequence cardiaque : 78  , Resultat : Normal""" 
print(rapport)
print(len(rapport))
print(rapport.count("ECG"))
print("Normal" in rapport)
nouveau_rapport = rapport.replace("Normal", "À vérifier")
print(nouveau_rapport)
print(rapport.splitlines())
