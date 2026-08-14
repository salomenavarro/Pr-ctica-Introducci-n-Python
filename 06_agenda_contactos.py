from subprocess import run
run("cls", shell=True) 

contactos = {
    "melissa": {
        "telefono": "65645",
        "correo": "meli@gmail.com"
    },
    "Salome": {
        "telefono": "2321",
        "correo": "salome@gmail.com"
    }
}

print("Diccionario original")
print(contactos)

contactos["nikoll"] = {
    "telefono": "432432",
    "correo": "nikoll@gmail.com"
}

contactos["melissa"]["telefono"] = "123"


print("------------------------------------------")

print("Diccionario de contactos despues del cambio")
for nombre, info in contactos.items():
    print(f"Nombre: {nombre}")
    print(f"  Teléfono: {info['telefono']}")
    print(f"  Correo:   {info['correo']}")
