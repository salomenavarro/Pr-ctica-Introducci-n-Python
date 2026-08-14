from subprocess import run
run("cls", shell=True) 

import math_u

from my_package import mensajes

print(mensajes.saludo("Salome"))
print("-----------------------------------")

res_suma = math_u.suma(15, 20)
res_resta = math_u.restar(50, 15)
res_mult = math_u.multiplicar(4, 5)
res_div = math_u.division(20, 4)

print(f"Resultado suma: {res_suma}")
print(f"Resultado resta: {res_resta}")
print(f"Resultado multiplicacion: {res_mult}")
print(f"Resultado division: {res_div}")

print("-----------------------------------")
print(mensajes.despedida("Salome"))