import json
import datetime
import random

# Datos de ejemplo (simulando estadísticas)
data = {
    "fecha": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "visitas": random.randint(100, 500),
    "usuarios_activos": random.randint(10, 100),
    "mensaje": "Generado automáticamente"
}

# Guardar en archivo JSON
with open("stats.json", "w") as file:
    json.dump(data, file, indent=4)

print("JSON generado correctamente")
