from subprocess import run
from datetime import datetime  
run("cls", shell=True) 

while True:
    print("Menu principal")
    print("1. Saludar")
    print("2. Ver hora")
    print("3. Salir")
    
    opcion = input("Elige una opcion: ")

    if opcion == "1":
        print("Holi, Espero que te este yendo bienn ")
    
    elif opcion == "2":
        hora_actual = datetime.now()
        print(f"La hora actual es: {hora_actual}")
    
    elif opcion == "3":
        print("Byeee")
        break  
    
    else:
        print("Opción invalida")
        continue  