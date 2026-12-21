constantes = {"temperature": 37.2, "frequence_cardiaque": 78,
              "frequence_respiratoire": 16, "saturation_oxygene": 98}
print("1. Constantes :", constantes)
print("2. Température :", constantes["temperature"])
constantes["frequence_cardiaque"] = 82
print("3. Fréquence cardiaque modifiée :", constantes["frequence_cardiaque"])
constantes["pression_arterielle"] = "120/80"
print("4. Après ajout :", constantes)
print("5. Clés et valeurs :")
numeriques = [v for v in constantes.values() if isinstance(v, (int, float))]
moyenne = sum(numeriques) / len(numeriques)
print(f"6. Moyenne des valeurs numériques : {moyenne:.2f}")
n= list(constantes.keys())
print("7. Noms des constantes :",n)

