import json

# Ejemplo de estructura del JSON
ventas_data = [
    {"vendedor": "Ana", "mes": "Enero", "ventas": 5000},
    {"vendedor": "Luis", "mes": "Enero", "ventas": 3000},
    {"vendedor": "Ana", "mes": "Febrero", "ventas": 4500},
    {"vendedor": "Luis", "mes": "Febrero", "ventas": 6000}
]

# 1. Agrupar ventas por vendedor
totales = {}

for registro in ventas_data:
    vendedor = registro["vendedor"]
    monto = registro["ventas"]
    
    totales[vendedor] = totales.get(vendedor, 0) + monto


print(f"{'Vendedor':<10} | {'Total Ventas':<12}")
print("-" * 25)
for vendedor, total in totales.items():
    print(f"{vendedor:<10} | ${total:>10,}")

#2
total_ventas = sum(v["ventas"] for v in ventas_data)
meses_unicos = len(set(v["mes"] for v in ventas_data))
promedio_general = total_ventas / meses_unicos

print(f"Promedio de ventas mensual global: ${promedio_general:,.2f}")

# 2. Promedio Mensual por Vendedor
# (Usando el diccionario de totales calculado anteriormente)
totales_vendedor = {}
for v in ventas_data:
    vendedor = v["vendedor"]
    totales_vendedor[vendedor] = totales_vendedor.get(vendedor, 0) + v["ventas"]

print("\n--- Promedio Mensual por Vendedor ---")
for vendedor, total in totales_vendedor.items():
    promedio_v = total / meses_unicos
    print(f"{vendedor}: ${promedio_v:,.2f}")


# 3. Identificar al mejor vendedor
mejor_vendedor = max(totales, key=totales.get)
print(f"\nEl vendedor estrella es: {mejor_vendedor}")

#4
ranking = [
    {"vendedor": v, "total_ventas": t} 
    for v, t in totales_vendedor.items()
]
ranking_ordenado = sorted(ranking, key=lambda x: x["total_ventas"], reverse=True)

# 3. Exportar a JSON
with open("ranking_ventas.json", "w", encoding="utf-8") as f:
    json.dump(ranking_ordenado, f, ensure_ascii=False, indent=4)

print("Archivo 'ranking_ventas.json' creado con éxito.")
