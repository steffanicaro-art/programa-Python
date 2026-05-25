# Matriz del menú
menu = [
    ["Hamburguesa", "Comida Rapida", 25000],
    ["Pizza", "Comida Rapida", 30000],
    ["Ensalada", "Saludable", 18000],
    ["Pasta", "Italiana", 28000],
    ["Sushi", "Japonesa", 40000],
    ["Taco", "Mexicana", 22000]
]

# Variables de promoción
categoria_objetivo = "Comida Rapida"
umbral = 24000

# Función para calcular precio final
def calcular_precio_final(categoria, precio):
    if categoria == categoria_objetivo and precio > umbral:
        descuento = precio * 0.15
        return precio - descuento
    else:
        return precio

# Mostrar resultados
print("MENÚ DEL RESTAURANTE\n")

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print(f"Producto: {nombre}")
    print(f"Categoría: {categoria}")
    print(f"Precio Base: ${precio_base}")
    print(f"Precio Final: ${precio_final}\n")