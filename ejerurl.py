import json
import pandas as pd

aprendices = pd.read_json("https://raw.githubusercontent.com/CesarMCuellarCha/archivosCSV/refs/heads/main/SENA.matriculados.json")
print(aprendices)
print(aprendices.info)

#filtrar datos
datos_adso=[
    {"nombre":[],"ficha":"3312932","centro":"CTPI"}   
]

#archivo solicitado
nombre_archivo="ADSO-CTPI.Json"

with open(nombre_archivo,"w",encoding="utf-8") as f:
    json.dump(datos_adso,f, force_ascii="false", indent=4)
print(f"archivo{nombre_archivo} creado exitosamente.")

#solo los aprendices
aprendices_filtrados=[a for a in datos_adso if a ["ficha"] == "3312932"]

#CODIGO 
aprendices_transito=[
    a for a in datos_adso
    if str(a.get("codigo_programa")) == "228118"
    and a.get("estado") == "en transito"
]
#resultados
print(f"cantidad de aprendices encontrados:[len(aprendices_transito)]")
 
for aprendiz in aprendices_transito[:3]:
    print(f"-{aprendiz.get("nombre_aprendiz")}| ficha:{aprendiz.get("ficha")}")
     
cantidad=len("transito_filtro")
print(f"La cantidad de aprendices con código 228118 y estado 'En transito' es: {cantidad}")
