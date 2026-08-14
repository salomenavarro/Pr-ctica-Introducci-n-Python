from subprocess import run
run("cls", shell=True) 
class Empleado:
    def __init__(self, nombre, horas_trabajadas, salario):
        self.nombre = nombre                      
        self._horas_trabajadas = horas_trabajadas
        self.__salario = salario                  

    def _registrar_horas(self, cantidad):
        self._horas_trabajadas += cantidad
        return self._horas_trabajadas

    def __calcular_bono(self):
        return self.__salario * 0.10  


empleado1 = Empleado("Salome", 40, 2500000)

print("Accesso a atributos y metodos")

print(f"Nombre: {empleado1.nombre}")

print(f"Horas trabajadas iniciales: {empleado1._horas_trabajadas}")
print(f"Horas después de registrar mas: {empleado1._registrar_horas(10)}")

print("-----------------------------------")


print(f"Salario: ${empleado1._Empleado__salario}")

print(f"Bono: ${empleado1._Empleado__calcular_bono()}")