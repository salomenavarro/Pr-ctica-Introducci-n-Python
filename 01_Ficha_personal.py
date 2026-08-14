from subprocess import run
run ("cls", shell=True) # Nueva version para limpiar la consola

nombre = "Salome"
edad = 19
estatura = 1.63
es_estudiante = True

print(f"{nombre} -> {type(nombre)}")
print(f"{edad} -> {type(edad)}")
print(f"{estatura} -> {type(estatura)}")
print(f"{es_estudiante} -> {type(es_estudiante)}")