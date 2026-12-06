# Datos de configuración de la promoción
categoria_objetivo = "Postres"
umbral_precio = 8000
descuento = 0.15  # 15 %


def calcular_precio_final(nombre, categoria, precio_base):
    # Se aplica el 15 % solo si pertenece a la categoría objetivo
    # y su precio base es mayor al umbral
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        precio_final = precio_base - (precio_base * descuento)
    else:
        precio_final = precio_base

    return precio_final


# Matriz de 6 productos: [Nombre del producto, Categoría, Precio base]
menu = [
    ["Bandeja Paisa", "Platos Fuertes", 32000],
    ["Ajiaco Santafereño", "Platos Fuertes", 28000],
    ["Sopa de Lentejas", "Platos Fuertes", 18000],
    ["Jugo de Mora", "Bebidas", 9000],
    ["Limonada de Coco", "Bebidas", 27000],
    ["Tiramisú", "Postres", 16000]
]

# Recorrer la matriz y mostrar los resultados
for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(nombre, categoria, precio_base)

    print("Producto:", nombre)
    print("Precio base:", precio_base)
    print("Precio final:", precio_final)
    print("----------------------------")