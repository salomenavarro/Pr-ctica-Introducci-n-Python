from subprocess import run
run ("cls", shell=True) # Nueva version para limpiar la consola

num1_texto = input("Ingresa el primer número: ")
num2_texto = input("Ingresa el segundo número: ")

num1 = float(num1_texto)
num2 = float(num2_texto)

suma = num1 + num2
resta = num1 - num2
multiplicacion = num1 * num2

print("--- RESULTADOS ---")
print(f"Suma: {suma}")
print(f"Resta: {resta}")
print(f"Multiplicación: {multiplicacion}")