from subprocess import run
run("cls", shell=True) 

numero = int(input("Ingresa un numero para ver su tabla: "))

print(f"Tabla del {numero}")


for fila, multiplicador in enumerate(range(1, 11), start=1):
    resultado = numero * multiplicador
    print(f"Fila {fila}: {numero} x {multiplicador} = {resultado}")