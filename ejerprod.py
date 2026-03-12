import json

# 1. Leer el archivo existente
with open('productos.json', 'r', encoding='utf-8') as archivo:
    productos = json.load(archivo)

total_general = 0

print(f"{'Producto':<15} | {'Valor Total':<12}")
print("-" * 30)

# 2. Procesar datos
for p in productos:
    # Ajusta los nombres de las llaves si son diferentes en tu JSON
    nombre = p.get('producto', 'N/A')
    precio = p.get('precio', 0)
    cantidad = p.get('cantidad', 0)
    
    valor_producto = precio * cantidad
    total_general += valor_producto
    
    print(f"{nombre:<15} | ${valor_producto:>10,}")

# 3. Mostrar el gran total del inventario
print("-" * 30)
print(f"TOTAL INVENTARIO: ${total_general:,.2f}")

#
bajo_stock = [p for p in productos if p.get('cantidad', 0) < 5]


with open('bajo_stock.json', 'w', encoding='utf-8') as f:
    json.dump(bajo_stock, f, ensure_ascii=False, indent=4)

print(f"Proceso completado. Se exportaron {len(bajo_stock)} productos con stock crítico.")
