from subprocess import run
run("cls", shell=True) 

def descuento_10(precio):
    return precio - (precio * 0.10) 

def descuento_20(precio):
    return precio - (precio * 0.20) 

def aplicar_descuento(func, precio):
    return func(precio) 

precio_producto = 100000

precio_con_10 = aplicar_descuento(descuento_10, precio_producto)
print(f"Precio original: ${precio_producto}")
print(f"Precio con 10% de descuento: ${precio_con_10}")

print("-----------------------------------")

precio_con_20 = aplicar_descuento(descuento_20, precio_producto)
print(f"Precio original: ${precio_producto}")
print(f"Precio con 20% de descuento: ${precio_con_20}")