from subprocess import run
run("cls", shell=True)  

tiene_usuario = True
tiene_clave_correcta = True
cuenta_bloqueada = False


if tiene_usuario and tiene_clave_correcta and not cuenta_bloqueada:
    print("Acceso permitido")
else:
    print("Acceso denegado")


# Ejemplo de Corto-Circuito:

print("-------------------------")


name = "salome"
print(name and name.upper())  


usuario_anonimo = None
print(usuario_anonimo and usuario_anonimo.upper())  