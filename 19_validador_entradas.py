from subprocess import run
run("cls", shell=True) 

def division_segura():
    try:
        num1 = int(input("Ingrese el primer numero: "))
        num2 = int(input("Ingrese el segundo numero: "))
        resultado = num1 / num2

    except ZeroDivisionError:
        print("Error: No es posible dividir entre cero")

    except ValueError:
        print("Error: Debe ingresar unicamente numeros enteros")

    except Exception as error:
        print(f"error inesperado: {error}")

    else:
        print(f"El resultado de la división es: {resultado}")

    finally:
        print("Gracias por usar el programa <3")


division_segura()