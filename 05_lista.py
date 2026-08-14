from subprocess import run
run("cls", shell=True) 

tareas = []

tareas.append("Tender la cama")
tareas.append("Estudiar")
tareas.append("Hacer ejercicio")
tareas.append("Leer un libro")
tareas.append("Estudiar")  
tareas.append("Limpiar el cuarto")
tareas.append("Lavar los platos")
tareas.append("Peinar los gatos")
tareas.append("Cocinar la comida")
tareas.append("Ir a la cita medica")

print("Lista original")
print(tareas)
print("-----------------------------------")

tareas.remove("Ir a la cita medica")
print("Lista después de quitar 'Ir a la cita medica':")
print(tareas)
print("-----------------------------------")

tarea_repetida = "Estudiar"
conteo = tareas.count(tarea_repetida)
print(f"La tarea {tarea_repetida} aparece {conteo} veces en la lista.")
print("-----------------------------------")

tareas_ordenadas = sorted(tareas)

print("lista ordenada (con sorted)")
print(tareas_ordenadas)

