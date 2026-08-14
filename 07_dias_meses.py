from subprocess import run
run("cls", shell=True) 

meses = (
    "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
    "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"
)

mes_usuario = input("Ingresa un mes del año: ").title()

if mes_usuario in meses:
    posicion = meses.index(mes_usuario)
    print(f"El mes '{mes_usuario}' se encuentra en la posicion o indice: {posicion}")
else:
    print("Ese mes no existe en la tupla.")

print("-----------------------------------")

mes_contar = "Enero"
contar = meses.count(mes_contar)
print(f"El mes '{mes_contar}' aparece {contar} vez/veces en la tupla.")

print("-----------------------------------")

#Error
#meses[0] = "Enero Modificado"

"""
Explicacion del error a la hora de modificar en una tupla:

Si descomento la linea 26 aparecera este error:

Traceback (most recent call last):
  File "c:\FastApi\01_Actividad\07_dias_meses.py", line 26, in <module>
    meses[0] = "Enero Modificado"
    ~~~~~^^^
TypeError: 'tuple' object does not support item assignment

¿Por que pasa eso?

Es porque las tuplas estan hechas de datos inmutables, una vez creada no se puede cambiar, ni agregar, 
ni reemplazar ninguno de sus elementos.

"""