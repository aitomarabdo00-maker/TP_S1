import os

installations = []

def charger_installations():
    if not os.path.exists("energy.txt"):
        return
    with open("energy.txt", "r") as f:
        for line in f:
            if line.strip() == "":
                continue
            data = line.strip().split(",")
            installation = {
                "installation_id": data[0],
                "site": data[1],
                "technology": data[2],
                "capacity_kw": float(data[3]),
                "annual_energy": float(data[4]),
                "status": data[5]
            }
            installations.append(installation)

def save_installations():
    with open("energy.txt", "w") as f:
        for i in installations:
            line = f"{i['installation_id']},{i['site']},{i['technology']},{i['capacity_kw']},{i['annual_energy']},{i['status']}\n"
            f.write(line)