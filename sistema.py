import json
import pandas as pd

   
datos = pd.read_json("estudiantes.json")
print(datos)

archivo="datos.json"


estudiantes=[
    {"documendo": 11, "nombre":"maria", "edad":23},
    {"documendo": 12, "nombre":"pedro", "edad":21},
    {"documendo": 13, "nombre":"juan", "edad":18},
]

with open("datos.json","w",encoding="utf-8") as archivo:
    json.dump(estudiantes,archivo,indent=4)

def agregar_registro(lista_datos,nuevo_item):
    lista_datos.append(nuevo_item)
    return lista_datos



