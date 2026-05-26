menu = []
    ["Hamburguesa", "comida rapida", 25000],
    ["Pizza", "comida rapida", 30000],
    ["Ensalada", "comida saludable", 18000],
    ["jugo natural", "bebida", 12000],
    ["cafe", "bebida" , 8000],
    ["pasta", "comida Italiana", 28000]
    if calcular_precio (categoria, precio):
categoria_objetivo = "comida rapida", umbral = 20000
    if categoria == categoria_objetivo and precio > umbral:
    descuento = precio * 0.15
    precio_final = precio - descuento
    else:
    precio_final = precio
    return precio_final
    print("menu del restaurante")
    print("--------------------")
    for producto in menu:
        nombre = producto [0]
        categoria = producto [1]
        precio_base = producto [2]
        precio_final = calcular_precio(categoria, precio_base))
    print("producto:", nombre)
print("categoria:", categoria)
print("precio_base:", precio_base)
print("precio_final:", precio_final)
print("---------------------")