minutes_totales = int(input("Durée de l'expérience (en minutes) : "))

heures = minutes_totales // 60
minutes = minutes_totales % 60

print(minutes_totales, "minutes =", heures, "heures et", minutes, "minutes")
