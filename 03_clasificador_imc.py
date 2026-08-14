from subprocess import run 

run("cls", shell=True)

peso = float (input("Ingrese su peso "))
estatura = float(input("Ingrese su estatura "))
masa_corporal = peso / estatura ** 2

if masa_corporal < 18.5:
    print("está en bajo peso")
elif masa_corporal >= 18.5 and masa_corporal <= 24.9:
    print("está en peso normal")
else:
    print ("está en sobrepeso")