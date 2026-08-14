from subprocess import run
run("cls", shell=True) 

class Producto:
    contador_productos = 0

    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio
        Producto.contador_productos += 1

    @classmethod
    def total_productos(cls):
        return f"Total de productos creados: {cls.contador_productos}"

    @staticmethod
    def es_precio_valido(precio):
        return precio > 0


print("prueba de metodo estatico")
print(f"¿El precio 5000 es valido?: {Producto.es_precio_valido(5000)}")
print(f"¿El precio -100 es valido?: {Producto.es_precio_valido(-100)}")


print(Producto.total_productos())

print("Creando productos...")
prod1 = Producto("Teclado Gamer", 150000)
prod2 = Producto("Mouse", 80000)
prod3 = Producto("Monitor 24 pulgadas", 600000)

print(Producto.total_productos())