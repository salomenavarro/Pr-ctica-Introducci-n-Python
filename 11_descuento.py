from subprocess import run
run("cls", shell=True)

def calculadora(operacion, *numeros, **opciones):
    decimales = opciones.get("decimales", 2)
    
    if operacion == "sumar":
        resultado = sum(numeros) 
        
    elif operacion == "multiplicar":
        resultado = 1
        for n in numeros:
            resultado = resultado * n

    return round(resultado, decimales)



print("Suma:", calculadora("sumar", 5.123, 2.456))

print("Suma con 1 decimal:", calculadora("sumar", 5.123, 2.456, decimales=1))

print("Multiplicación:", calculadora("multiplicar", 2, 3, 4))